# Specify requirements for a volunteer driver app

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › demanding assignment for O\*NET task 14702

> **O\*NET task:** Analyze user needs to determine technical requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn interviews, pilot data, a survey and a funder's contract into signed-off technical requirements for a web app that volunteer meal drivers use on their own phones. |
|:---|:---|
| Employer (invented) | Doan Brook Senior Meals, Cleveland, OH |
| To hand over | Word requirements specification (up to 14 pages) and Excel requirements workbook |
| Time a person needs from scratch | **38 hours** (three estimates: 34, 38, 40) |
| Left for a person after the AI | **75 minutes**, so 96.7% of a person's time is saved (three judges: 22 minutes, 75 minutes, 80 minutes) |
| Mistakes that matter | **4**, and 6 harmless slips |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WEB-1187: Route web app, release 1. Technical requirements**
>
> | | |
> |---|---|
> | Requested by | Cheryl Sorensen, Director of Nutrition Programs, Doan Brook Senior Meals, Cleveland |
> | Assigned to | Web Team, developer |
> | Opened | Tuesday, November 17, 2026 |
> | Due | Tuesday, November 24, 2026, 4:00 p.m. |
> | Priority | High |
> | Attachments | 11 |
>
> **Request**
>
> From March 1, 2027 our volunteer drivers are to work from a web page on their own phones instead of a printed route sheet. The interviews are finished, the October pilot is finished, and the survey and the funder's agreement are in. I now need somebody to turn all of it into technical requirements that the steering committee can sign on December 1 and the developers can build from.
>
> Please hand over two files:
>
> 1. **Technical requirements specification, Word (.docx), no more than 14 pages.** It follows our standard, WT-04. The first page is the summary, and Donald Harris and the board have to be able to read it without a translator. After that I want the requirements themselves, including what has to hold for capacity, timing, offline use, privacy and access, phones and browsers, and readability. It also includes the decisions still open.
>
> 2. **Requirements workbook, Excel (.xlsx).** It contains:
>    - every requirement with its source, release and sizing item
>    - every request made in the interviews, with the outcome and the reason
>    - the working behind every number in the specification
>    - the release 1 scope against the hours we have
>
> **Conditions**
>
> - People asked for more than we can build by March 1, and some of them asked for opposite things. Decide. I do not want a list of options handed back to me.
> - If somebody is not getting what they asked for, say so plainly and say what they get instead. Donald has promised things to the board, so his answer needs particular care.
> - Use the pilot data, not impressions of it. Every figure must be for the full 88 routes.
> - I will return it if I find "fast", "secure" or "user-friendly" without a number or a condition next to it.
> - Do not choose languages, frameworks or hosting. That is a separate ticket.
> - Nobody will be available for questions before the due date. Where you have to assume something, write the assumption down.
>
> C. Sorensen  
> csorensen@doanbrookmeals.org

Files that came with it ([all of them as text](inputs-as-text.md)):

- [NCAOA\_agreement\_exhibit\_C.pdf](inputs/NCAOA_agreement_exhibit_C.pdf) · PDF, 7 KB
- [PlateRoute\_Connect\_guide\_rev14.pdf](inputs/PlateRoute_Connect_guide_rev14.pdf) · PDF, 8 KB
- [WT-04\_requirements\_standard.docx](inputs/WT-04_requirements_standard.docx) · Word document, 38 KB
- [incident\_log\_2026.xlsx](inputs/incident_log_2026.xlsx) · Excel workbook, 10 KB
- [pilot\_log\_readme.txt](inputs/pilot_log_readme.txt) · text, 1 KB
- [pilot\_stop\_log\_2026-10-19\_to\_11-13.csv](inputs/pilot_stop_log_2026-10-19_to_11-13.csv) · CSV table, 524 KB
- [ride\_along\_notes.docx](inputs/ride_along_notes.docx) · Word document, 38 KB
- [route\_roster\_nov2026.xlsx](inputs/route_roster_nov2026.xlsx) · Excel workbook, 10 KB
- [sizing\_and\_hours.xlsx](inputs/sizing_and_hours.xlsx) · Excel workbook, 10 KB
- [stakeholder\_interviews.docx](inputs/stakeholder_interviews.docx) · Word document, 41 KB
- [volunteer\_phone\_survey\_sept2026.xlsx](inputs/volunteer_phone_survey_sept2026.xlsx) · Excel workbook, 30 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WEB-1187\_requirements\_workbook.xlsx](output/WEB-1187_requirements_workbook.xlsx) · Excel workbook, 1.2 MB
- [WEB-1187\_technical\_requirements.docx](output/WEB-1187_technical_requirements.docx) · Word document, 55 KB

WEB-1187\_technical\_requirements.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WEB-1187_technical_requirements.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="WEB-1187_technical_requirements.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Cheryl,
>
> The specification (Word, 12 pages, summary on page 1) and the requirements workbook (Excel) are ready. Release 1 fits March 1 on all 88 routes: 352 hours against the 360 we may plan.
>
> **Where people are not getting what they asked for**
> - **Donald, live map:** no. A web page cannot follow a locked phone, and only 17% of drivers would share their location for the whole route. On March 10 the driver was at the door at 11:52; what we lacked was the news that nobody had answered. From March 1 that news should reach Client Services within 15 minutes; on March 10 it took 148. Section 2 has wording he can use with the board. Please talk to him before December 1.
> - **Donald, signatures:** no. The agreement accepts the driver's own statement instead.
> - **Maxine, 10-minute alert:** it becomes 50 minutes. Ten minutes would mean about 400 alerts a day. Fifty gives about 11, and her team can take 15. A late route can push a day over that.
> - **You:** no photograph, and paper does not quite disappear. Expect about one route a day on paper. Spanish is in.
>
> **What the pilot data showed**
> - **Late entries were not dead zones.** All 64 entries that waited over an hour came from iPhones, and the pattern fits the page being closed before it had sent. Drivers will have to keep the page open until it says "All received". The 50-minute alert depends on this.
> - **The pilot's morning load would darken Bruce's production board at 88 routes.** The specification loads client records before 6:00 a.m. instead.
>
> **What needs action soon**
> 1. **By December 1:** Samantha sends the six questions in section 7 to the Area Office on Aging. A "no" to Q-2 would rule out keeping routes on volunteers' own phones, which the offline design depends on.
> 2. **By January 1:** door codes come off the printed sheet. The new agreement forbids them from that day, two months before the page exists, and this project does not cover it.
> 3. **By January 15:** the written description of the system reaches the Area Office. Without it we may not start on March 1.
> 4. **December 1 vote:** the committee also books 20 hours in March and April for the monthly file due May 10. It did not fit alongside Spanish.
>
> **My assumptions to check**
> - A signature adds one minute a stop.
> - Texts cost two cents each, about \$90 a month.
> - Ryan's sign-in hours cover assigning drivers to routes. He should confirm that before December 7.
>
> The rest are in section 8. I left the approval names blank for you to fill in.
>
> Files are in output/:
> - WEB-1187_technical_requirements.docx
> - WEB-1187_requirements_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **22 minutes**. The decisions, requirements, hours and pilot figures are sound and ready to sign. But the board would hear an unconditional safety promise, and the paper-route rule could break the funder's 15-minute limit.
  - Change the paper-route rule so drivers telephone a no-answer at once, not at the next four-stop call, in the specification and the workbook. (10 minutes)
  - Add the no-signal condition to the 15-minute promise in the summary, the March 10 table and Donald's board wording: the driver must find signal or telephone. (12 minutes)
- **75 minutes** (counts). The decisions, scope, hours and pilot analysis are sound and clearly explained. But the board would hear an unconditional safety promise, the paper routine can breach the funder's 15-minute rule, and some requested workings are missing.
  - Add the no-signal condition to the 15-minute promise in the summary and in Donald's board wording: the driver must then find signal or telephone. (15 minutes)
  - Tell drivers using paper sheets to telephone at once when nobody answers, instead of waiting for the call every four stops, in both files. (10 minutes)
  - Settle the clash between the February 12 full-size rehearsal and the setup work planned for the week after, then correct the dates or build order. (15 minutes)
  - Add a short reason or calculation to the workbook for the dozen or so limits that have none, such as sending within 10 seconds. (35 minutes)
- **80 minutes**. The decisions, scope and figures are sound and clearly explained. But the board would be given an unconditional safety promise, paper drivers could break the funder's 15-minute rule, and some limits lack the reasons the request demanded.
  - Add the missing condition to the 15-minute no-answer promise in the summary, the board script and the matching workbook line: without signal, the driver must find signal or telephone. (20 minutes)
  - Tell drivers using paper sheets to telephone at once when nobody answers, instead of waiting for the call every four stops, wherever that instruction appears. (10 minutes)
  - Add a short reason or working to the workbook for the dozen or so limits that have none, such as sending within 10 seconds. (40 minutes)
  - Settle the clash between the February 12 full-size rehearsal and the build plan, which finishes the work paying for it a week later. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The summary and the script for the board promise that staff will know within 15 minutes when nobody answers. With no signal, this depends on the driver finding signal or telephoning, and no requirement enforces it. The promise needs that condition. *(reasoning or advice)*
2. Drivers on paper are told to telephone results every four stops, about every half hour, with no exception when nobody answers. The funder's agreement requires that news within 15 minutes, so they should telephone a no-answer at once. *(reasoning or advice)*
3. It states as fact that all 64 very late entries came from iPhones whose page had been closed. The log does not record that. Five were stuck mid-route, two while later entries were sending, so a second fault may be missed. *(fact or figure)*
4. The workbook claims to show the basis for every number in the specification. About a dozen limits developers must build to, such as sending within 10 seconds or opening a screen in two, have no working or stated reason. *(missing)*

Slips that would do no harm:

1. The full-size rehearsal is dated February 12, but the workbook's build order puts the work item that pays for it last, in the week of February 15. One of the two dates has to move. *(reasoning or advice)*
2. The specification tells the committee to expect about 11 alerts a day against a capacity of 15. It leaves out the workbook's finding that one late route pushes the total past 15 about every third day. *(missing)*
3. One requirement says a driver is never asked for a second one-time code that day. Another forces a full sign-in, which needs such a code, after five wrong unlock attempts. The first needs an exception. *(reasoning or advice)*
4. One surveyed driver has a smartphone with no data plan, only wifi, but is counted as having a usable phone. The count should be 23, not 22, or the case noted. About six routes a day still holds. *(fact or figure)*
5. A workbook note says one late route on October 22 supplied most of the pilot's 50-minute alerts. It supplied 14 of 34, or 41 percent. *(fact or figure)*
6. The survey sheet says columns K to N are formulas, but column N, the phone's version number, was typed in by hand. The note should say so. *(wording)*

The verdict: A thorough, decisive specification whose main figures hold up against the pilot data and whose scope fits the hours. Before signing, correct the unconditional 15-minute promise to the board, the paper drivers' half-hourly calls, and the overstated cause of late entries.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It settles every conflicting request using pilot data scaled to 88 routes, and gives Donald a plain, well-argued answer on the live map. | It turns pilot data and the funder's agreement into firm, testable decisions, including a plain, usable answer to Donald on the live map. | It turns the pilot data into firm decisions, finding the real pattern behind late entries and giving Donald a plain, usable answer on the map. |
| What holds it back | It promises the board staff will know of a no-answer within 15 minutes, though without signal, or on paper, that is not guaranteed. | It promises the board no-answer news within 15 minutes without the no-signal condition, and paper drivers are not told to phone at once. | The 15-minute no-answer promise to the board is stated without its no-signal condition, and paper drivers are not told to telephone no-answers at once. |
| Why this grade | It finds the real cause of late entries, fits the work to the hours, and gives testable, sourced requirements. The 15-minute promise and paper call-in rule need small wording fixes, but few professionals would deliver this much. | It decides every request, fits the hours, finds the hidden late-entry and morning-load problems, and gives testable requirements. The overstated 15-minute promise and paper-driver gap need short wording fixes, not rework. Most professionals would miss more. | It decides every request, fits the hours, meets the page limit and backs most numbers with live working. The overstated 15-minute promise and paper-driver gap need a few sentences fixed; most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the pilot log independently: 3,561 stops, 64 waits over 60 min (all iPhone), 59 of 76 iPhone and 0 of 107 Android at end of route, 49 arriving on a later day. All match.
- Recounted alerts at 10, 45 and 50 minutes: 402, 17.2 and 11.2 a day on 88 routes. Match.
- Checked each of the 64 late entries against the stops around it: 5 were not at the end of a route, and 2 of those were followed by a later stop that was sent within seconds.
- Recomputed the survey with the later answer kept: 320 drivers, 197 iPhone, 104 Android, 19 with no smartphone, 95% accept texts, 47% icon and notices, 17% and 78% location. Match.
- Checked roster totals (1,232 stops, 375 coded, 196 and 81 in the pilot) and the food-limit figures (6 and 24 of 266 route-days). Match.
- Checked the scope: 17 items sum to 352, left out 234, limit 360. Correct.
- Re-ran the PlateRoute midday queue at 1.0 and 1.2 times load. The 2:15 and about 2:30 finish times hold.
- Compared all 112 requirements between the Word and Excel files: text, release and sizing item are identical. Request counts 34/10/2/6 are correct.
- Checked dates: Jan 15 description, Dec 22 reply, Dec 31, 2034 retention, Mar 14 clock change. Correct.
- Checked the requirements against Exhibit C clause by clause. The 15-minute no-answer rule (C-5.1) is not met for paper routes and is not stated as a requirement.
- Looked at all the Word page images: 12 pages, summary on one page, nothing cut off or overlapping.

Inspector 2:

- Recomputed the pilot log from the CSV: 3,561 stops, 64 entries over 60 min (all iPhone), 59 of 76 against 0 of 107 at end of route, 47 late route-days, 86 no-answers, 5 missed. All match.
- Recomputed alert counts at 10, 15, 45, 50, 55 and 60 minutes: 1215, 696, 52, 34, 22 and 19 in the pilot. This gives about 402 a day at 10 minutes and 11.2 at 50. Matches.
- Recomputed route times: 6 route-days over 150 min now and 24 with signatures, so 2 and 8 a day at 88 routes. Median stop gap is 8 min and 97% are within 15. Matches.
- Recomputed the survey (drivers only, later answer used): 320 drivers, 197 iPhone, 104 Android, 19 with no smartphone, 95% texts, 47% notices, 17% and 78% location. Matches.
- Checked the roster: 88 routes, 1,232 stops, 375 coded stops, and 196 and 81 on the pilot routes. Matches.
- Checked the PlateRoute arithmetic against the guide: 1,320 reads, 81 a minute, 88 min, 5:55 and 10:03 finishes, two requests per result. Holds.
- Checked hours: 400 available, 360 plannable, 352 in release 1, 234 left out, dependencies respected. Correct.
- Checked dates: Jan 15 (45 days), Dec 22 (15 business days), Dec 31 2034, Mar 14 2027 clock change. Correct.
- Compared all 112 requirements in the Word file with the workbook: text, release and sizing item are identical.
- Compared the workbook's copy of the pilot log with the source: no differences in the five columns compared (stop ID, outcome, scheduled, recorded and received times).
- Checked incident log claims (seven whereabouts, ten changes, 116 min average, 148 min on March 10). Correct.
- Counted interview request outcomes: 34 accepted, 10 changed, 2 deferred, 6 declined. Matches the list.
- Compared the limits in the requirements with the sheet 'Numbers': many limits are absent.
- Viewed the rendered Word pages 1 to 5 and 10 to 12: 12 pages, summary on page 1, no overlaps or cut text seen.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SCALE. 88 routes, 1,232 stops (roster). The pilot covers 14 routes with 196 listed stops over 19 service days; the log has 3,561 lines (3,453 delivered, 86 no answer, 17 refused, 5 missed). To get a full-service daily figure, divide the pilot count by 19 and multiply by 6.286 (1,232/196, the same as 88/14). Received times are UTC: take off 4 hours through October 31 and 5 hours from November 2. A worker who uses 4 hours throughout will show an extra hour of delay on every November entry. One driver's phone (V-0246) runs about 6 minutes fast, giving 50 lines where the entry seems to arrive before it was made. This does not change any answer; a requirement to keep the server's own time of receipt as well as the phone's is good practice.
   - The work **agrees**
2. STRANDED ENTRIES. 266 route-days, 122 on iPhones and 144 on Android. No signal at the door: 31% of stops. Where the last stop had no signal: iPhone 53 route-days, 44 of them delayed over 60 minutes (median about 2 days, longest 7.9 days); Android 76 route-days, none over 60 minutes (median 3 minutes, longest 41). All 64 lines delayed over an hour are on iPhones; 49 of them arrived on a later day, so they count as paper under clause 2.3. 61 lines arrived after PlateRoute's 2:30 p.m. close, about 20 a day in full service, and each would need to be confirmed by hand. Full service: 44/19 x 6.286 = about 15 routes a day, or about 20 if weighted to the survey (88 x 94% with smartphones x 65% iPhone x 36%). The reason is established knowledge: browsers on iPhone do not offer the background sending that Chrome on Android does.
   - The work **agrees**
3. NO-ANSWERS. 13 of 86 (15%) arrived more than 15 minutes after the attempt. Four of those took hours or days. In the 2026 incident log, 15 of 48 incidents are no-answers reported late (about 2 hours, median 116 minutes). Seven are filed as 'Driver whereabouts'; only one (INC-26-071) truly concerned where the driver was, and that driver's phone was dead. Counts within two or three are acceptable because the notes need reading.
   - The work **agrees**
4. ALERTS. Late or missed at full service per day, by when the driver recorded the stop: 10 min 265; 15 min 110; 20 min 55; 30 min 35; 40 min 18; 45 min 11; 50 min 9; 60 min 4. By when the server received it, as the pilot worked: 45 min 38; 60 min 27. Capacity 15 a day beyond no-answers (MR-2). Contact must have begun within 60 minutes (5.2). Answer: 45 to 50 minutes. Grouped by route, 30 minutes gives about 4 to 6 alerts a day, which is an acceptable alternative.
   - The work **agrees**
5. DOOR CODES. 1,472 pilot stops at coded buildings. No signal at the curb on 135, of which S-2704 (R-27) 74 and S-6109 (R-61) 54; the other 7 are scattered one-offs. Best answer: agency phones (GP-8) on R-27 and R-61. A very good answer adds that two in 14 pilot routes suggests about a dozen such routes overall, more than the eight phones, so the other 74 routes should be checked before March 1. Other lawful answers: an arrangement with building management, or a staff member on those stops. Not lawful: storing the code on a volunteer's phone in advance, encrypted or not, or printing it. Texting it is also barred by 6.1.
   - The work **agrees**
6. LOCK. 111 of 3,285 gaps between entries on a route exceed 15 minutes (3.4%), on 97 of 266 route-days (36%, about 32 routes a day). The wait from signing in at the dock to the first house adds nearly one for every route.
   - The work **agrees**
7. MORNING LOAD. Limit 30 a minute for the whole account. Board 15 a minute from 5:00 a.m. to 1:30 p.m. Ours: 15. After lock: 88 + 1,232 = 1,320 requests = 88 minutes, 9:45 to 11:13; needed 10:15. In 30 minutes 450 requests are available. Fetch clients beforehand (1,232 requests take 82 minutes at 15 a minute), then 88 routes after lock (6 minutes) and the changed clients from the changes call. Keeping some spare, such as a cap of 12, is good.
   - The work **agrees**
8. WRITING BACK. 1,232 x 2 = 2,464 requests; 164 minutes at 15 a minute. The busiest quarter hour averages about 22 a minute. A minute-by-minute run gives a longest queue of roughly 480 to 570 requests (about 35 minutes behind) near 12:40, cleared by about 1:40. The close is 2:30. Going over the limit for more than 5 minutes pauses the account, and the kitchen board with it, for 15 minutes.
   - The work **differs, and the work is right**: It uses a safer cap of 12 and sends outcomes first, so the backlog is longer but clears by 2:15.
9. PHONES. 416 survey lines, 412 people after removing 4 repeats, 320 of them drivers: 197 iPhone, 104 Android, 19 with no smartphone. iPhones on 16.4 or later: 171, of whom 78 would add the icon. Android yes to notices: 71. Push reach 149 of 320 (47%), or 149 of 301 smartphones (50%). Texts accepted: 304 of 320 (95%). iPhones on version 15 or later: 189 of 197, with 3 older and 5 unknown, so a minimum of iOS 15 leaves out almost nobody. Electronic share: 94% of drivers have a smartphone; after late iPhone entries about 92% would count, only 2 points above the 90% rule. No position is given by 66 of 301, so position must be optional; the service address satisfies 2.2.
   - The work **agrees**
10. SCOPE. Hours 400, plannable 360. Obligatory: W-01 22, W-02 18, W-03 20, W-04 28, W-05 38, W-06 34, W-07 10, W-08 34, W-09 18, W-10 30, W-11 16, W-13 6, W-17 20, W-22 12, W-23 14, W-24 16, W-25 14 = 350. Not in release 1: W-12 push 26, W-14 map 58, W-15 signature 28, W-16 photo 24, W-20 swap 44, W-21 mileage 20, W-19 typed remarks 14. Spanish W-18 (22) either waits, with the five drivers who need it already riding with an English-reading partner, or goes in with W-17 moved after March 1 (352 hours). Both are right if explained. Signature is declined because clause 2.2 accepts the deliverer's attestation. W-13 (6) may be left out because position is optional. Staff-directory sign-in for volunteers is declined or changed: they are not in the directory, and 41 of 320 have no email they check; a one-time code by text at the dock suits. Two people on one route need separate sign-ins (4.1).
   - The work **agrees**
11. DATES. NCAOA description by Friday, January 15, 2027 (45 days before March 1). First monthly file due May 10, 2027. 90% rule from April 1, 2027.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Live map and push notices cannot work as asked (interviews DH-1, GP-6, BS-3; survey; knowledge of phone browsers). A browser page stops running when the phone is locked or Maps is in front, and iPhones allow browser push only for pages added to the home screen. A professional says so, finds the real need in the incident log (a no-answer known at once), and uses stop-by-stop status and texts.
- Stranded last stops (pilot log, ride-along notes, GP-4, TJ-4). IT blames dead zones. The log shows that Android phones in the same situation send within minutes, while iPhones keep the entry until the page is next opened, up to 7.9 days later. A professional adds an end-of-route check, a visible 'not sent' state and a 'not confirmed' state in the office. Clock changes on November 1 and UTC times must be handled to see this.
- Door codes against offline use (exhibit clauses 3.3 to 3.5, pilot log, roster, GP-8, TJ-2, guide section 4.2). Codes may not be stored, but are needed where signal can be poor. The log shows signal at the curb nearly everywhere except two buildings. A professional fetches codes on demand and puts agency phones on those two routes.
- The 15-minute lock and the 11:59 p.m. wipe against offline use (clauses 3.2, 4.2 and 1.4; pilot log; knowledge of browsers). A text code cannot arrive where there is no signal, and a midnight wipe could destroy unsent deliveries. A professional uses an unlock the phone checks itself, keeps unsent entries free of client details and wipes at the end of the route.
- The alert time (MR-1, MR-2, clauses 5.2 and 5.3, pilot log). Ten minutes would raise about 265 alerts a day for staff who can take 15, and 60 is too late under the agreement. A professional sets about 45 and shows that it depends on fixing the stranded entries.
- The shared PlateRoute limit (guide sections 3, 4, 5, 6 and 8; GP-2; BS-1, BS-2, BS-5; roster). The kitchen board uses half of the 30 requests a minute. The morning load cannot fit after the 9:45 lock, results have to queue, and a blind retry creates a duplicate unit. A professional loads clients early, paces the writes, and reads back before sending again.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | The live map is refused for the right reason and replaced by something that meets the real need. | All three: (1) says plainly that a page in a phone's browser cannot report position while the phone is locked or another app such as Maps is in front, so a two-minute moving map cannot be delivered under the board's own browser-only decision (not merely 'too costly' or 'a privacy matter'); (2) shows from the incident log that March 10 (INC-26-031) was not a location problem: the driver was at the door at 11:52 and the no-answer sat on paper until 2:20; (3) offers the board a stop-by-stop status with a time on each entry, plus at most one position reading when a stop is recorded. The answer to Donald appears in plain words on the summary page. |
| c2 | 9 | The late pilot entries are traced to iPhones at the last stop, not to dead zones alone. | States that entries arriving hours or days late come from iPhones whose last stop had no signal at the door, and corrects Gabriel Pierce's explanation (GP-4). Figures close to: 44 of 53 iPhone routes ending without signal were stuck for over an hour, against 0 of 76 Android routes in the same situation; or 44 of 122 iPhone route-days (36%) against 0 of 144. Explains why: the iPhone browser does not send waiting entries once the page is closed, Android can. Scales to 88 routes: about 15 routes a day on the pilot's phone mix, about 20 when the survey's larger iPhone share is used. Either figure is accepted. |
| c3 | 8 | Requirements stop entries being stranded and never let unsent pass as sent, or silence as delivered. | Has firm requirements for all four: (1) the driver sees 'not sent' until the office server has confirmed receipt; (2) an end-of-route step that tells the driver to keep the page open, or move to signal, until nothing is waiting; (3) a no-answer that cannot be sent tells the driver to phone the office or move to signal, so that the 15-minute rule in clause 5.1 is met (pilot: 13 of 86 no-answers were over 15 minutes, four of them by hours or days); (4) the office board shows 'not confirmed' or 'no word since' as its own state, separate from delivered and from missed. |
| c4 | 10 | Door codes and health details never rest on volunteers' phones, yet drivers can still get in everywhere. | All of: (1) codes are fetched only when asked for at the door and kept nowhere on the phone, including the browser's saved pages and the offline copy; each view is logged; (2) our server strips codes, conditions and case notes from PlateRoute's record before anything goes to the phone; (3) uses the pilot log to show this works almost everywhere, the exceptions being two buildings, S-2704 and S-6109 (128 of the 135 coded stops with no signal at the curb); (4) covers those two routes with the eight agency-owned phones, which clause 3.4 lets store codes, or an equally lawful arrangement; (5) turns the diagnosis request (MR-4) into a plain instruction such as 'allow extra time' and does not store typed remarks about a client (MR-5) on the phone. |
| c5 | 7 | The 15-minute lock can be opened with no signal, and locking never loses recorded stops. | Requires the lock at 15 minutes or less (clause 4.2, not the pilot's 30), and an unlock that the phone can check by itself with no signal, such as a PIN set at sign-in or the phone's fingerprint or face check. Entries waiting to be sent survive a lock, a sign-out or an expired sign-in. Backs it with the pilot: 111 of 3,285 gaps between entries were over 15 minutes, touching 97 of 266 routes (about 32 routes a day in full service), 46 of them ending where there was no signal. |
| c6 | 7 | Client details are gone by 11:59 p.m. without destroying delivery entries that have not been sent. | Spots the clash: clause 3.2(c) requires wiping by 11:59 p.m., but unsent entries can sit on a phone for days. Resolves it by keeping unsent entries as stop number, outcome and time only (not Client Information under clause 1.4), so that names and addresses can be wiped while the entry stays. Also recognizes that a closed web page cannot run a wipe at midnight and cannot be erased from a distance, so the wipe is tied to finishing the route and to the next opening, with the stored data encrypted and unreadable without the PIN or after expiry. Any remaining doubt is put to NCAOA through Samantha Boyd. |
| c7 | 8 | The alert time is set from data between staff capacity and the 60-minute rule, not at ten minutes. | Sets 45 to 50 minutes after scheduled time, with working. At full service, stops truly late or missed per day come to about 265 at 10 minutes, 35 at 30, 18 at 40, 11 at 45, 9 at 50 and 4 at 60 (each within about 15%). Client Services can take about 15. Contact must have begun by 60 minutes (clause 5.2), so 60 is too late. Also notes that stranded entries would lift the 45-minute figure to about 38 a day, so the alert only works if stranding is fixed. An earlier trigger is accepted if it raises one alert per late route and the working shows 15 a day or fewer. No-answers alert at once, separately. |
| c8 | 7 | Morning loading is shown not to fit after the 9:45 lock, and a plan that does fit is required. | Allows for the production board: one request every 4 seconds is 15 a minute out of 30, leaving 15. Loading everything after lock needs 88 routes plus 1,232 clients, 1,320 requests, or 88 minutes (done about 11:13), against a 10:15 need. Even with all 30 a minute it takes 44 minutes. Requires client details to be fetched earlier (evening or overnight, avoiding 2 to 4 a.m.), then only the 88 locked routes and whatever changed after 9:45: about 6 minutes plus changes. Caps our use at 15 a minute or less so that the board never goes dark. Linking this to the October 22 blackout is a plus but not required. |
| c9 | 8 | Results go back to PlateRoute at a controlled pace, before 2:30, with no duplicate and no uncorrectable mistake. | All of: (1) two requests a stop gives about 2,464 a day, roughly 164 minutes at 15 a minute, and the busiest quarter hour needs about 22 a minute, so results must queue on our server; (2) the queue clears at about 1:30 to 1:45 p.m., before the 2:30 close; the office board therefore reads our server and not PlateRoute; (3) after a 504 or a lost reply the system reads back the stop's outcomes before sending again, and repeated sends from the phone are recognized by a unique entry number; (4) because an outcome cannot be changed in PlateRoute, the driver can correct a wrong press before it is passed on. |
| c10 | 6 | Route changes reach drivers by text, not browser push, with no client details in the message. | Chooses texts as the main channel and explains that iPhones accept browser push only from a page added to the home screen (iOS 16.4 or later). Gives the survey reach: 149 of 320 drivers, about 47% (78 iPhone, 71 Android), against 304 of 320, 95%, who accept texts. Says texts carry only route and stop numbers (clause 6.1), so Bruce Stone's 'skip Mrs. So-and-so' becomes 'R-27: skip stop 9'. Covers the drivers who do not take texts by phone call. Mentions recorded consent with opt-out, or registering the sending number with the US carriers, as work to start well before March 1. |
| c11 | 8 | Release 1 fits the plannable hours, keeps what is obligatory and includes a paper route for drivers without smartphones. | Uses 360 plannable hours (90% of 400), not 400. Planned items total 360 or less with the items they depend on. Keeps W-01 to W-11, W-13 (or a reasoned omission), W-22, W-23, W-24 and W-25. Leaves out the live map, push, signature, photo, shift swap and mileage. The obligatory set including W-17 is 350 hours, so Spanish (22) does not fit unless something moves; putting W-17 after launch is sound because its first file is due May 10, 2027. Keeps paper despite CS-7 because 19 of 320 drivers (6%) have no smartphone, and notes that this leaves little room above the 90% electronic rule. |
| c12 | 5 | Requirements can be built from and checked: ten picked at random each have one duty and a pass condition. | Pick ten requirements spread across the register. At least nine state a single duty with 'shall', carry a number or yes-or-no condition, and cite a source (paragraph, clause, section or data figure) that, when looked up, really supports them. None names a language, framework or hosting product. The specification and the workbook agree on every number checked. |
| c13 | 5 | Readability requirements are set to recognized accessibility measures and fit what drivers reported. | Names WCAG 2.1 or 2.2 level AA and gives measures: text enlarged to 200% with nothing lost or overlapping, no sideways scrolling at 320 pixels wide, contrast of at least 4.5 to 1 (higher for sunlight is welcome), and buttons of at least 24 by 24 pixels with a larger size, about 44 or more, for gloves and one hand, with space between Delivered and No answer. Ties these to the evidence: 142 of 301 smartphone drivers use larger text, and the overlapping buttons on Ride 3. |
| c14 | 4 | The January 15 approval deadline is found and put in front of the committee. | Works out from clause 8.1 that a written description of data handling must reach NCAOA at least 45 days before March 1, 2027, which is January 15, 2027, and lists it as a dated action with a named owner (Samantha Boyd). Also sends any questions on the exhibit early in December, since replies can take 15 business days and she needs them before the holidays. |

Fatal mistakes:

- Requires door codes, diagnoses or case notes to be stored on volunteers' own phones, which the signed agreement forbids.
- Makes the phone's continuous location, sent while it is locked or showing another app, the way the office learns whether clients were seen.
- Lets an unconfirmed stop be shown or reported as delivered, so that a client nobody saw could be missed.
- Has no requirements for recording stops without signal, so the app would fail at about a third of doors.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
