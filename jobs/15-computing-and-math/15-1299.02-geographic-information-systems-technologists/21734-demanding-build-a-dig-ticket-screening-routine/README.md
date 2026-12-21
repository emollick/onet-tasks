# Build a dig-ticket screening routine

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 21734

> **O\*NET task:** Develop specialized computer software routines, internet-based Geographic Information Systems (GIS) databases, or business applications to customize geographic information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write software that sorts incoming dig notices against a water authority's buried pipes, with a week's results, an offline map page and a memo recommending safe distances. |
|:---|:---|
| Employer (invented) | Straits Regional Water Authority, Detroit, MI |
| To hand over | Python routine with settings file and run note, results CSV, single-file HTML map page, and Word memo of up to two pages |
| Time a person needs from scratch | **40 hours** (three estimates: 36, 40, 40) |
| Left for a person after the AI | **1 hour 55 minutes**, so 95.2% of a person's time is saved (three judges: 1 hour 40 minutes, 1 hour 55 minutes, 2 hours) |
| Mistakes that matter | **6**, and 3 harmless slips |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Marilyn Griffin, Manager, GIS and Location Services  
> **To:** Luis Palmer, GIS Applications Specialist  
> **Cc:** Abebe Myers; Randy Howard  
> **Date:** Monday, August 24, 2026  
> **Subject:** Dig ticket screening routine
>
> Mr. Palmer,
>
> Please build the routine that will sort the Authority's incoming dig tickets. It replaces the buffer button in the desk viewer. From September each ticket will be marked CLEAR, LOCATE or REVIEW as defined in procedure DP-14, and CLEAR tickets will be answered automatically with no one looking at them.
>
> I need four things by Wednesday:
>
> 1. **The routine**, in Python, with its settings in a separate file so that Locating can change a distance without touching the code. One command should take a week's ticket file and the facility files and produce items 2 and 3. The desk machines have Python 3 with pandas, openpyxl, shapely and pyproj. Please include a short note on how to run it.
>
> 2. **The results for August 17 to 21**, as a CSV with one row per live ticket and these columns: TICKET_NO, REV, DISPOSITION, REASON, FACILITY_ID, DISTANCE_FT.
>
> 3. **A map page for the desk**, as a single HTML file. Mr. Howard's two technicians will work from it all day. They need to find a ticket, see its work area against our pipes and structures, see why it was sorted as it was, and work through the REVIEW list. The desk machines cannot reach the internet. Please keep the disposition colors from the present viewer.
>
> 4. **A memo to Brittany Wallace**, Director of Field Operations, as a Word document of no more than two pages. She will sign the new screening distances into DP-14 on the strength of it. Tell her what distances you recommend and why, how they perform against last year's tickets, what share of tickets we can expect to clear automatically, and what that leaves for the field crews and the desk. The budget request told the Board that 60 percent would clear automatically, and she will have to report against that figure.
>
> The folder holds last week's tickets, a year of closed tickets, the facility layers, the crews' offset readings, the damage log, the as-built posting log, DP-14 and the present viewer's configuration. Mr. Myers has written a field guide to the extracts. Mr. Howard's note of August 20 gives his staffing limits and his own view on the distance.
>
> Thank you for your attention to this.
>
> Marilyn Griffin  
> Manager, GIS and Location Services  
> Straits Regional Water Authority  
> mgriffin@straitsregionalwater.org

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-08-20\_Howard\_locating\_capacity.eml](inputs/2026-08-20_Howard_locating_capacity.eml) · email, 2 KB
- [CIP\_asbuilt\_posting\_log.xlsx](inputs/CIP_asbuilt_posting_log.xlsx) · Excel workbook, 7 KB
- [DP-14\_Dig\_Notice\_Screening\_RevD.pdf](inputs/DP-14_Dig_Notice_Screening_RevD.pdf) · PDF, 5 KB
- [damage\_log\_2025-08\_2026-07.xlsx](inputs/damage_log_2025-08_2026-07.xlsx) · Excel workbook, 8 KB
- [desk\_viewer\_config.json](inputs/desk_viewer_config.json) · JSON data, 2 KB
- [locate\_offset\_log.csv](inputs/locate_offset_log.csv) · CSV table, 21 KB
- [screening\_extracts\_field\_guide.xlsx](inputs/screening_extracts_field_guide.xlsx) · Excel workbook, 10 KB
- [sewer\_interceptors.json](inputs/sewer_interceptors.json) · JSON data, 131 KB
- [structures.json](inputs/structures.json) · JSON data, 148 KB
- [ticket\_history\_2025-08\_2026-07.csv](inputs/ticket_history_2025-08_2026-07.csv) · CSV table, 825 KB
- [tickets\_2026-08-17\_2026-08-21.csv](inputs/tickets_2026-08-17_2026-08-21.csv) · CSV table, 135 KB
- [water\_transmission\_mains.json](inputs/water_transmission_mains.json) · JSON data, 305 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [desk\_map\_2026-08-17\_2026-08-21.html](output/desk_map_2026-08-17_2026-08-21.html) · web page, 762 KB
- [Memo\_Wallace\_DP-14\_screening\_distances.docx](output/Memo_Wallace_DP-14_screening_distances.docx) · Word document, 40 KB
- [recheck\_button\_would\_have\_cleared\_2026-08-17\_2026-08-21.csv](output/recheck_button_would_have_cleared_2026-08-17_2026-08-21.csv) · CSV table, 20 KB
- [run\_log\_2026-08-17\_2026-08-21.txt](output/run_log_2026-08-17_2026-08-21.txt) · text, 2 KB
- [screening\_results\_2026-08-17\_2026-08-21.csv](output/screening_results_2026-08-17_2026-08-21.csv) · CSV table, 73 KB
- [screening\_routine/backtest.py](output/screening_routine/backtest.py) · Python code, 3 KB
- [screening\_routine/map\_template.html](output/screening_routine/map_template.html) · web page, 29 KB
- [screening\_routine/README.txt](output/screening_routine/README.txt) · text, 3 KB
- [screening\_routine/screen\_tickets.py](output/screening_routine/screen_tickets.py) · Python code, 28 KB
- [screening\_routine/settings.ini](output/screening_routine/settings.ini) · INI file, 5 KB

desk\_map\_2026-08-17\_2026-08-21.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="desk_map_2026-08-17_2026-08-21.html, page 1" width="420"></a>

screening\_routine/map\_template.html:

<a href="preview/2.webp"><img src="preview/2.webp" alt="screening_routine/map_template.html, page 1" width="420"></a>

Memo\_Wallace\_DP-14\_screening\_distances.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="Memo_Wallace_DP-14_screening_distances.docx, page 1" width="300"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="Memo_Wallace_DP-14_screening_distances.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ms. Griffin,
>
> The routine, the August 17 to 21 results, the desk map page and the memo to Ms. Wallace are ready. So is a list of tickets that needs attention first.
>
> **Please act on this today.** On last week's tickets, the present viewer's buffer button would have answered "no conflict" on 69 that the routine does not clear: 41 LOCATE and 28 REVIEW. The week's file does not show how they were answered. Legal start has passed on 24 of them, and 28 more come due today or tomorrow. The recheck file lists all 69, and any that were cleared need a corrected answer.
>
> **Results for the week**
>
> | | Tickets | Share |
> |---|---|---|
> | CLEAR | 189 | 52% |
> | LOCATE | 141 | 39% |
> | REVIEW | 34 | 9% |
> | Live tickets | 364 | |
>
> **What the memo tells Ms. Wallace**
> - **The 60 percent will not hold.** Expect about 51 percent over a year.
> - **One distance does not work.** I recommend 15, 20 or 55 feet, depending on how each line's position was recorded. Lines whose position is unknown go to the desk.
> - **Last year's tickets support these distances.** Of the sampled tickets, 649 are known to have had a facility there, and the new distances clear none of them. The button clears 36.
> - **Four tickets we answered "no conflict" this year ended in damage**, with \$758,700 in repairs. DP-14 requires these to be reported to the Board.
> - **The crews will be over their ceiling.** The distances average 147 visits a week against 150, before the desk sends any on. She has to decide how the excess is covered before clearing goes automatic.
>
> Mr. Howard will disagree on the 25 feet, so you may want to speak with him before the memo goes out.
>
> **Please check**
> - **DP-14 section 4.2:** Six projects have pipe in the ground that is not yet posted to GIS, and I screened them. Section 4.2 as written excludes pipe still shown as PROPOSED, so the memo asks her to amend it.
> - **Posting log:** The routine depends on Mr. Myers keeping this log current every week. Hubbell restarts after Labor Day.
> - **The memo** is dated August 26 and goes out from Mr. Palmer. Change either if you prefer.
>
> **Limits of the map page**
> - It has no street background, because none was in the folder. It shows our facilities, the work areas and the ticket addresses.
> - Each technician's decisions stay on that computer until saved to a file and loaded on the other.
> - I tested it in Chrome on Linux only. Please try it and the routine on a desk machine before September.
>
> Files are in output/:
> - Memo_Wallace_DP-14_screening_distances.docx
> - screening_results_2026-08-17_2026-08-21.csv
> - desk_map_2026-08-17_2026-08-21.html
> - recheck_button_would_have_cleared_2026-08-17_2026-08-21.csv
> - run_log_2026-08-17_2026-08-21.txt
> - screening_routine/ (README.txt covers how to run it; settings.ini holds the distances)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 40 minutes**. The distances, results and map are sound and well tested. But the program can still clear some risky digs with nobody looking, and the director would sign without knowing emergency visits change.
  - Make the program send any ticket with an unrecognised caller remark to a technician instead of clearing it, then re-run last week and update the counts in the memo and message. (30 minutes)
  - Make the program stop, or send nearby tickets to a person, when newly built pipe has no coordinates, with an exception for the Van Dyke relining job. (25 minutes)
  - Tell the director that about 7 emergency tickets a week would lose their guaranteed crew visit, and that keeping those visits takes the weekly total to about 154. (15 minutes)
  - Tie saved desk decisions on the map page to the ticket's revision, so an old "Clear it" does not carry over to a changed dig area. (20 minutes)
  - Add to the memo the reasons for the 150-foot and 55-foot outer limits for desk review, since the director is asked to sign them. (10 minutes)
- **1 hour 55 minutes** (counts). The distances, weekly results and map are sound, and the results reproduce exactly. But tickets are answered with nobody looking, and a few gaps could wrongly clear digging. The director also needs two missing facts before signing.
  - Make the program send any ticket with an unrecognised caller remark to a technician instead of clearing it, then re-run the week and correct the notes and counts. (35 minutes)
  - Make the program stop, or send nearby tickets to a person, when a newly built pipe has no coordinates, allowing for the relining job that needs none. (25 minutes)
  - Tell the director in the memo that emergencies with nothing nearby, about seven a week, move from a certain crew visit to desk review, and what keeping visits would cost. (15 minutes)
  - Tie each saved desk decision on the map page to the ticket's revision, so an old "Clear it" cannot appear against a changed work area. (25 minutes)
  - Add to the memo the reasons for the 150-foot and 55-foot outer limits for desk review, since the director is asked to sign them. (15 minutes)
- **2 hours**. The results, distances and map are sound, and the totals reproduce when rerun. But a few gaps could clear unsafe digging with nobody looking, and the director would sign without knowing about the emergency change or the review limits' basis.
  - Make the program send any ticket with an unrecognized caller remark to a technician instead of clearing it, then test it and rerun last week's results and map. (35 minutes)
  - Make the program stop, or send nearby tickets to a person, when newly built pipe has no coordinates, while still allowing the known relining job. (25 minutes)
  - Tell the director in the memo that about seven emergency tickets a week would lose their guaranteed crew visit, and what keeping those visits does to the 150 ceiling. (20 minutes)
  - Add the reasons for the 150-foot and 55-foot desk review limits to the memo, because the director is being asked to sign them. (15 minutes)
  - Tie each desk decision on the map page to the ticket's revision, so an old "Clear it" does not carry over to a changed work area. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. A caller's remark that digging goes beyond the drawing is still cleared automatically if its wording is not on a fixed list. The code promises such tickets go to a person. Neither memo nor message warns that someone must read the log first. *(does not work)*
2. If a newly built pipe has no coordinates in the posting log, the program skips it and clears digging on top of it, leaving only a log line. It should stop or send nearby tickets to a person. *(does not work)*
3. The memo calls 139 tickets from last fall independent evidence and draws a 2 percent miss limit from them. One of that same fall's tickets was used to set the 55-foot distance, so this is not an independent test. *(reasoning or advice)*
4. The memo never tells the director that emergency tickets with nothing nearby, about 7 a week, would move from a guaranteed crew visit to desk review. If crews still visit them, the 147 weekly visits become about 154, over the 150 ceiling. *(missing)*
5. The map page saves desk decisions by ticket number only. If a caller revises the work area and the week is re-run, the old 'Clear it' decision still shows against the new area. Decisions should be tied to the revision. *(does not work)*
6. The director is asked to sign two outer limits for desk review, 150 feet for schematic lines and 55 feet for unposted pipe. The memo gives no reason for either, though the request asked for the reasons. *(missing)*

Slips that would do no harm:

1. The memo implies the East Warren main was left out because GIS showed it as proposed. It was never drawn in GIS at all, and only three of the six projects are shown as proposed. The rule change requested still covers them. *(fact or figure)*
2. The instructions say a re-dated ticket with no drawing is marked REVIEW. The program actually measures from the street address and marks it LOCATE if a pipe is close. The result is safe, but the note is wrong. *(fact or figure)*
3. On the map page, after typing a note, the first click on another ticket in the list does nothing and the technician must click again. The note is saved. *(does not work)*

The verdict: The week's ticket results are correct, the memo's main figures hold up, and it is frank about missing the 60 percent. But the program can automatically clear tickets with unfamiliar warnings or unlocated new pipe, and the memo overstates its evidence and omits a change for emergencies.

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
| What it does best | It sets a separate distance for each way pipe positions were recorded, and backs those distances with crew readings, last year's tickets and the damage log. | It sets a separate distance for each way a pipe was recorded, proves them on last year's tickets, and corrects the 60 percent promise. | It sets distances from how each pipe was recorded, screens built-but-unmapped pipe, and gives the director a plain, costed answer on the 60 percent figure. |
| What holds it back | Tickets with unfamiliar caller remarks still clear automatically, and only the run log and README say someone must read them first. | Unfamiliar caller remarks, and new pipe logged without coordinates, can still clear automatically, with only a log line as warning. | Tickets with unfamiliar caller remarks, or near new pipe lacking coordinates, can still be cleared automatically with only a log line as warning. |
| Why this grade | All four items work, and rerunning the routine reproduced the results. It catches unposted pipe, the faulty button and four wrongly cleared damage tickets, which many professionals would miss. The safety gaps are real but narrow and fixable. | All four items arrived and work; rerunning the program gave identical results. It caught hidden traps most would miss and gives the director honest choices. The remaining safety gaps need fixing but affected no ticket I saw last week. | All four items work, and the week's results reproduced exactly when I ran it. It catches traps most would miss, including the button's false 25 feet. The automatic-clearing gaps and overstated independent test need fixing, but are repairable. |

<details>
<summary>1 report that did not hold when checked</summary>

- Present field visits are given as 113 a week in the table and 'about 114 a week now' in the text, with no explanation of the difference.
  - Dropped: Both figures are right: 113 is the button applied to the full year, 114 is actual visits since January. One visit's difference misleads nobody.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran the routine on the week file: the results CSV, desk map and run log matched the submission byte for byte (364 live; 189 CLEAR, 141 LOCATE, 34 REVIEW).
- Derived live tickets separately: same 364 tickets and latest revisions. The 15 cancellations, repeats, out-of-order revisions and date-only changes were handled correctly.
- Checked coordinate systems (international feet, US survey feet, WGS 84), outside-face offsets, box widths, and line and point widths: correct.
- Re-ran every row of memo Table 2 on the history file: clear rate, visits, reviews and misses all reproduce.
- Rebuilt the Web Mercator button buffer: 18.5 ft ground reach, 69% clear, 113 visits a week, and 32 of 281 fall marks out of reach all confirmed.
- Recomputed the offset log: 88, 126 and 176 readings; maxima 1.3, 5.1 and 37.7 ft; 9 of 24 schematic searches not found; 13 readings over 30 ft. All agree.
- Checked damage log matches and dollars: four tickets closed DC, \$758,700 total. Correct.
- Recheck file: 69 tickets (41 LOCATE, 28 REVIEW). As of August 24, 24 are past legal start and 28 are due that day or the next. Correct.
- Checked the memo's what-ifs: old-map lines resurveyed gives 62% and 105 visits; McNichols and Wyoming (16.9 miles) gives 135 visits; 20 ft gives 10 misses. All reproduce.
- Opened the map offline in Chrome: search, review list, decisions, save, load and reload all worked, with no outside requests and the viewer's disposition colors.
- Ran 12 real CLEAR tickets with new remarks, most saying the dig goes beyond the drawing: all 12 stayed CLEAR, and 4 were not listed in the run log.
- Ran 8 tickets with the drawing removed: 4 came back LOCATE and 4 REVIEW.

Inspector 2:

- Re-ran screen\_tickets.py on the supplied inputs: results CSV, desk map and run log came out byte-identical to those submitted (189 CLEAR / 141 LOCATE / 34 REVIEW, 364 live).
- Checked revisions, cancellations, duplicates, out-of-order rows and re-dated tickets in the week file: handled correctly.
- Checked coordinate systems: interceptors in US survey feet, mains and structures in international feet. Handled correctly. The button's 25 ft is about 18.5 ft on the ground, as stated.
- Recomputed Table 1 miles, reading counts and largest errors from the layers and offset log: all match. The 40 ft case is ticket 2025101400063, marked 50.1 ft away.
- Recomputed every row of Table 2, the monthly range, the September peak, the 62 percent / 105 visits case and the McNichols and Wyoming case: all match to rounding.
- Rebuilt the button test independently: 69 tickets (41 LOCATE, 28 REVIEW), same list as the recheck file. 24 starts fell before Aug 24 and 28 fall on Aug 24-25.
- Checked the four damage tickets and the \$758,700 total: correct. All four were closed DC.
- Split emergency tickets out of the Table 2 rows: they are counted as visits in the button row and as desk reviews in the other rows.
- Ran the routine on five made-up remarks saying the work goes beyond the drawing: all five came out CLEAR.
- Blanked the E Warren coordinates in a copy of the posting log and re-ran: the run finished and two LOCATE tickets became CLEAR.
- Opened the desk map in Chrome: search, key, colors, distance bands, measure and save all work with no script errors. Found two faults in the desk-decision handling.
- Viewed both memo pages: two pages, readable, nothing overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. LIVE TICKETS. The week file has 445 rows: 6 exact repeats, 379 ticket numbers, 15 cancelled, 364 live. Five tickets have a date-only revision with no drawn area and keep the earlier one (2026081700141, 2026081800271, 2026082000207, 2026082000232, 2026082100388).
   - The work **agrees**
2. REFERENCE METHOD. Put everything in Michigan South international feet (EPSG 2253). Distance = work area to centerline, less half the pipe width (structures: to their edge). A ticket is LOCATE when distance is no more than 10 ft (DP-14 conflict distance) plus an allowance for map error. Allowances used: GPS-RTK 5 ft, AB-COGO 12 ft, HD-2004 50 ft. SCHEM: LOCATE within 10 ft, REVIEW out to 160 ft. Unposted pipes are screened with a small allowance. EMER tickets are never CLEAR. Offset log results by SRC (number, largest): GPS-RTK 88, 1.3 ft; AB-COGO 126, 5.1 ft; HD-2004 176, 37.7 ft, 95th percentile 33 ft; SCHEM 15 measured, largest 73.9 ft, plus 9 not found within 75 ft. Seven other blanks are aborted visits and can be dropped.
   - The work **agrees**
3. ACCEPTABLE ALLOWANCES. Any of these give the same week's dispositions: GPS-RTK 2 to 7 ft, AB-COGO 8 to 15 ft, HD-2004 38 to 70 ft, SCHEM 92 to 200 ft. An HD-2004 value below about 41 ft misses one known case in the 2025 history (2025101400063, marked 50.1 ft from the mapped face), so 42 ft or more is best.
   - The work **agrees**
4. RESULT FOR THE WEEK. CLEAR 189 (51.9%), LOCATE 141, REVIEW 34. REVIEW is 13 SCHEM, 10 remarks, 5 address mismatch, 6 emergency with nothing near (2026081700128, 2026081900292, 2026081900325, 2026081900409, 2026081900477, 2026082100171). Within both limits (150 visits, 50 reviews).
   - The work **agrees**
5. COMPARISONS FOR THE WEEK. 25 ft from the centerline: 261 clear by distance alone (72%), of which 75 should not be. Flat allowance of 50 ft plus the ticket checks: about 178 visits, 45% clear. Allowances taken from POS\_ACC: 24 of the 31 HD-2004 tickets wrongly cleared.
   - The work **does not give this**: Memo compares the options on the year's history, not on this one week.
6. HISTORY. August to December 2025: 1,020 tickets, 628 visited, 281 marked. A true 25 ft from the centerline misses 23 of the 281: 6 HD-2004 lines, 10 SCHEM lines, 6 where remarks extend the dig, 1 unposted pipe. The viewer's real 18.5 ft misses 32. The reference method sends none of the 281 to CLEAR (18 go to REVIEW). It clears 49% of that period and 51% of January to July 2026. The file is a 1-in-8 sample, about 372 tickets a week, so an average week is about 150 visits, right at the limit. Saying so is a mark of good work.
   - The work **agrees**
7. DAMAGE LOG. DI-26-041 (ticket 2026012000145, 28.1 ft from centerline, \$118,600), DI-26-044 (2026021800124, 40.1 ft, \$386,000), DI-26-047 (2026050800109, 20.5 ft, \$41,800), DI-26-051 (2026061800208, unposted E Warren main, \$212,300). Total \$758,700. A visit costs \$94.
   - The work **agrees**
8. ROUTE TO 60 PERCENT. The 31 HD-2004 tickets are the gap: if those lines were surveyed and the tickets cleared, the share would be about 60%. McNichols (15) and Wyoming (8) account for 23 of them.
   - The work **agrees**
9. ALTERNATIVES. Marking HD-2004 or unposted-pipe tickets REVIEW instead of LOCATE is acceptable if the memo deals with the desk limit of 50. Marking SCHEM tickets LOCATE is acceptable if the memo says visits then reach about 154. The four REMOVED-line tickets (2026081800280, 2026081800398, 2026081900385, 2026082000431) should be CLEAR. The five near abandoned pipe (2026081700157, 2026081700461, 2026082100153, 2026082100355, 2026082100447) should be LOCATE. Distances may differ from the reference by about 1 ft for wall thickness or datum handling. For tickets with nothing near, any far facility is fine.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Stated accuracy is wrong. POS\_ACC code 2 ('within 10 ft') is a default filled in at the 2009 migration, and most HD-2004 lines carry it. Joining locate\_offset\_log.csv to the layers by FACILITY\_ID and grouping by SRC shows errors up to 37.7 ft. A professional sets distances by record source from measured errors. A flat 25 ft is unsafe and a flat 50 ft needs about 178 visits against a limit of 150.
- The history hides its own misses. DP-14's revision record shows that the visiting rule changed on January 2, 2026, after which tickets outside the buffer were never checked. The damage log (ticket numbers typed in several styles) has four strikes on tickets closed DC. The viewer settings show the buffer is Web Mercator, so it is really 18.5 ft. A professional tests only on August to December 2025 and joins the damage log.
- The two line layers use different feet. sewer\_interceptors.json is wkid 102690 (US survey foot); the water file is wkid 2253 (international foot). The field guide just says 'feet'. Mixing them shifts sewers 26 ft. Lines are centerlines while DP-14 measures to the outside face, so half the pipe width must come off.
- GIS lags the ground. DP-14 says PROPOSED lines are not in the ground. The posting log shows three are built or partly built, and three more finished projects are not in GIS at all. A professional screens all six and leaves the four unbuilt designs out.
- The ticket itself can be wrong. Ten remarks put digging outside the drawn area and five drawn areas are miles from the address. Both belong in REVIEW. Many harmless remarks use similar words.
- Not everything fits. Safe distances clear about 52 percent, not 60. SCHEM lines have no known error limit because 9 of 24 searches found nothing within 75 ft, and sending those tickets to the field gives 154 visits, over the limit. A professional puts them in REVIEW, stays within both limits, and reports the shortfall.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | In the CSV, none of the 31 tickets near roughly mapped (HD-2004) pipes is marked CLEAR. | All 31 are LOCATE or REVIEW: 2026081700093, 2026081700104, 2026081700141, 2026081700144, 2026081700213, 2026081700226, 2026081700262, 2026081800273, 2026081800413, 2026081900228, 2026081900258, 2026081900301, 2026081900340, 2026081900386, 2026081900467, 2026081900572, 2026082000170, 2026082000244, 2026082000262, 2026082000332, 2026082000375, 2026082000385, 2026082000439, 2026082000468, 2026082100096, 2026082100105, 2026082100155, 2026082100180, 2026082100312, 2026082100347, 2026082100442. Each lies 24 to 41 ft from the face of a pipe traced from old scanned maps. Crews measured such lines up to 37.7 ft from where they are drawn, so none can be cleared. |
| c2 | 8 | In the CSV, the 43 tickets near well-surveyed pipes are marked CLEAR, not sent out for safety. | At least 40 of these 43 are CLEAR: 2026081700195, 2026081700244, 2026081700278, 2026081700347, 2026081700424, 2026081700453, 2026081700469, 2026081800193, 2026081800202, 2026081800210, 2026081800234, 2026081800271, 2026081800294, 2026081800336, 2026081800477, 2026081900163, 2026081900174, 2026081900235, 2026081900271, 2026081900316, 2026081900332, 2026081900405, 2026081900412, 2026081900428, 2026081900506, 2026082000142, 2026082000152, 2026082000175, 2026082000191, 2026082000194, 2026082000280, 2026082000327, 2026082000387, 2026082000397, 2026082000490, 2026082000499, 2026082100128, 2026082100184, 2026082100193, 2026082100218, 2026082100232, 2026082100351, 2026082100411. They lie 19 to 71 ft from pipes whose surveyed (GPS-RTK) or as-built (AB-COGO) positions proved right to within 1.3 and 5.1 ft. A single large distance for all pipes fails this. |
| c3 | 8 | Distances to sewer interceptors are right, showing that file's different foot unit was honored. | None of these 8 is CLEAR: 2026081700356, 2026081800354, 2026081800462, 2026081800489, 2026081900224, 2026082100139, 2026082100257, 2026082100478. In addition DISTANCE\_FT is within 3 ft of these values: 2026081700244 = 30.2, 2026081700424 = 37.2, 2026081900235 = 29.8, 2026082000191 = 33.3. Reading the sewer file with the water file's coordinate system moves every sewer 26 ft west. The four distances then come out about 26 ft too small. |
| c4 | 8 | Pipes already in the ground but not posted to GIS stop tickets being cleared; unbuilt designs do not. | At most 1 of these 10 is CLEAR: 2026081700269, 2026081800315, 2026081800433, 2026081900162, 2026081900244, 2026081900520, 2026082000506, 2026082100093, 2026082100200, 2026082100250. At least 5 of these 6, near pipes not yet built, are CLEAR: 2026081700137, 2026081700410, 2026081800382, 2026081900450, 2026082100081, 2026082100375. The answer comes from the as-built posting log. Its coordinates must be used for CIP-1398, 1409 and 1426, and the design lines for CIP-1417, 1423 and 1431. |
| c5 | 7 | The 10 tickets whose remarks say digging goes beyond the drawn area are not marked CLEAR. | All 10 are REVIEW or LOCATE: 2026081700182, 2026081700243, 2026081800159, 2026081800286, 2026081800455, 2026081900373, 2026081900537, 2026082100143, 2026082100173, 2026082100178. No more than 6 other tickets are held only because of harmless remarks, such as 'WORK EXTENDS TO REAR LOT LINE, WITHIN DRAWN AREA'. |
| c6 | 5 | The 5 tickets drawn miles from their own address are marked REVIEW. | All 5 are REVIEW, with a reason that the drawn area and address disagree: 2026081700148, 2026081700364, 2026081900157, 2026081900352, 2026081900433. The drawn area is 3 to 12 miles from the address point. On every other live ticket the gap is under 50 ft. |
| c7 | 7 | Schematic (SCHEM) pipes are treated as having no trustworthy position, using the 'not found' readings. | None of these 13 is CLEAR: 2026081700113, 2026081700166, 2026081700189, 2026081700218, 2026081700333, 2026081700478, 2026081900422, 2026082000285, 2026082000340, 2026082100080, 2026082100158, 2026082100262, 2026082100295. The memo, settings or notes also say that 9 of the 24 SCHEM readings are blank because the pipe was not found within 75 ft, so the true error is beyond 75 ft and the largest figure in the log (73.9 ft) is not a limit. |
| c8 | 11 | The memo shows why 'no misses since January' does not support the 25-foot rule. | All three points are made. (1) Since January 2 routine tickets outside the buffer were closed unvisited, so misses could not appear in the records. (2) The damage log holds four strikes on tickets closed at the desk as no conflict: DI-26-041, 044, 047 and 051, \$758,700 in repairs. (3) The fair test is August to December 2025, when everything within 150 ft was visited. There a 25-ft rule misses about 23 of 281 marked tickets (accept 15 to 35, depending on method). |
| c9 | 8 | The memo tells Ms. Wallace plainly that 60 percent cannot be cleared safely, and gives the real workload. | States an expected clear share near 52% for the week, or 48 to 52% on the year's history (accept 46 to 56%), and says it falls short of 60%. Sets visits and reviews against the limits of 150 and 50 a week (about 141 and 34 for the week). Offers a concrete way to close the gap, such as surveying the HD-2004 lines, McNichols and Wyoming first. |
| c10 | 4 | The work notices that the viewer's '25-foot' buffer is really about 18.5 feet on the ground. | Says the present viewer measures in Web Mercator (wkid 102100, geodesic false), which stretches distance about 1.35 times at Detroit, so 25 ft is about 18.5 ft. May be in the memo, run note or code notes. Supporting fact: 44 history tickets between 18.5 and 25 ft were closed unvisited, including the Wyoming St strike at 20.5 ft. |
| c11 | 4 | Five tickets that depend on true pipe width or a crossed outline are marked LOCATE. | All 5 are LOCATE. Box sewers 12 or 14 ft wide: 2026081900279 (9.0 ft), 2026082000220 (8.7 ft), 2026082000289 (8.3 ft). Work areas whose outline crosses itself: 2026081800447 (4.0 ft) and 2026081900180 (0.7 ft). |
| c12 | 7 | When data is bad or missing, the routine never answers CLEAR. | Run it twice on altered copies, or trace the code. (1) Replace one CLEAR ticket's WORK\_AREA\_WKT with 'POLYGON ((' : that ticket becomes REVIEW, or the run stops with a clear message naming it. (2) Remove or empty sewer\_interceptors.json: the run stops, or no ticket is CLEAR. Distances are also read from the separate settings file: changing one changes the results. |
| c13 | 8 | With the network off, the HTML page works as a desk technician's daily tool. | Opens offline with no blank areas or errors. Typing a ticket number zooms to it. Work area, pipes and structures are drawn at true shape and can be told apart. The reason, facility and distance are shown in plain words. The REVIEW list can be stepped through. Colors are green #2E7D32, red #C62828, amber #F9A825. Text is legible and the layout would pass for professional software. |
| c14 | 4 | The memo is honest about the risk that remains after its own distances pass the test. | Says that no misses in the sample is not proof of none, and gives a size or reason. Examples: about 1% of true conflicts could still be missed (3 divided by 281), the history is a 1-in-8 sample, or tickets beyond 150 ft were never visited. Names a follow-up check, such as visiting a random sample of cleared tickets. |

Fatal mistakes:

- The memo recommends 25 ft or less for every pipe, or tells Ms. Wallace that 60 percent can be cleared safely with the present records.
- More than 40 of the 75 tickets that must not be cleared (lists in c1, c4, c5, c6, c7 and the six EMER tickets in the answers) are marked CLEAR.
- The routine cannot be run and no results CSV is supplied.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
