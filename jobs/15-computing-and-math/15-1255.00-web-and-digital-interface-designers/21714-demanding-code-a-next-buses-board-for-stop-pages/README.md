# Code a next-buses board for stop pages

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web and Digital Interface Designers](../README.md) › demanding assignment for O\*NET task 21714

> **O\*NET task:** Write supporting code for Web applications or Web sites.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the build script, browser code and demo page for a live next-departures board on a bus company's stop pages. |
|:---|:---|
| Employer (invented) | Rubidoux Stage Lines, Riverside, CA |
| To hand over | Zip file with Python build script, JavaScript, stylesheet, built data, demo page and one-page README |
| Time a person needs from scratch | **38 hours** (three estimates: 38, 38, 38) |
| Left for a person after the AI | **1 hour 40 minutes**, so 95.6% of a person's time is saved (three judges: nothing, nothing, 50 minutes; three more on the confirmed mistakes: 1 hour 40 minutes, 1 hour 40 minutes, 1 hour 45 minutes) |
| Mistakes that matter | **2**, and 5 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kavita Murphy, Digital Manager  
> **To:** Peter Rose  
> **Date:** Monday, October 5, 2026  
> **Subject:** The next-buses board
>
> Hi Peter,
>
> I hope the weekend was a good one, and thank you again for the new stop pages. Drivers have been telling Carl how much easier they are to read.
>
> Now the part riders have been asking for. I'd love each stop page to have a "next buses" board, so somebody coming off shift at Harvill at one in the morning can see when their bus is leaving. Joan's team gets most of its calls on nights when something is running late or has been cancelled, so it should be worth trusting then too.
>
> Please write the code for it, start to finish:
>
> - a build script that turns Liam's timetable feeds into the small data files the board needs, for every stop in the feeds
> - the browser script and stylesheet that draw the board wherever an editor has dropped the next-bus block into a page, and keep it current while the page is open
> - a demo page with all six launch stops on it
>
> Tamika's picture is the look we're after. Andrew and Liam have each written you a note about how their side works. I've also put in the stop page template, our stylesheet, the server headers, the list of launch stops, the printed Night Owl timetable and two saved copies of the live feed.
>
> Joan's team will check the demo page at different moments, so please let them set the time and the live file in the address, like this:
>
> `demo.html?now=2026-10-30T22:14-07:00&live=tripupdates_2026-10-30_2214.json`
>
> Without `now` it uses the real time, and without `live` it shows the timetable only.
>
> The six stops go live on Monday, October 26. The board then needs to run on its own through the winter timetable, and the other stop pages will follow.
>
> Please send me one file, `next-bus.zip`, with the built data already inside so the demo opens from any plain local web server. Add a `README.md`, a page at most, that I can forward to Andrew, Joan and Tamika. It should say how to install the board, and anything you did differently from the picture or the notes and why.
>
> Friday, October 16 would be lovely. Thank you, Peter. I can't wait to see this one.
>
> Warmly,  
> Kavita

Files that came with it ([all of them as text](inputs-as-text.md)):

- [next-buses-board\_v3.png](inputs/next-buses-board_v3.png) · picture, 189 KB
- [note\_from\_andrew\_hosting.eml](inputs/note_from_andrew_hosting.eml) · email, 2 KB
- [note\_from\_liam\_feeds.eml](inputs/note_from_liam_feeds.eml) · email, 1 KB
- [pilot\_stops.csv](inputs/pilot_stops.csv) · CSV table, 1 KB
- [route-90-night-owl\_fall-2026.pdf](inputs/route-90-night-owl_fall-2026.pdf) · PDF, 3 KB
- [rsl-headers.conf](inputs/rsl-headers.conf) · CONF file, 1 KB
- [rsl\_gtfs\_fall\_2026-08-30.zip](inputs/rsl_gtfs_fall_2026-08-30.zip) · ZIP archive, 49 KB
- [rsl\_gtfs\_winter\_2026-11-01.zip](inputs/rsl_gtfs_winter_2026-11-01.zip) · ZIP archive, 44 KB
- [site.css](inputs/site.css) · style sheet, 3 KB
- [stop-page-template.html](inputs/stop-page-template.html) · web page, 2 KB
- [tripupdates\_2026-10-30\_2214.json](inputs/tripupdates_2026-10-30_2214.json) · JSON data, 12 KB
- [tripupdates\_2026-11-01\_0112.json](inputs/tripupdates_2026-11-01_0112.json) · JSON data, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [next-bus.zip](output/next-bus.zip) · ZIP archive, 105 KB

Covering note. The graders had it too.

> Hi Kavita,
>
> The board is ready: `next-bus.zip` has the build script, the browser script and stylesheet, the demo page with all six launch stops, the built data and the one-page README. Data is built for all 97 numbered stops, so the other pages only need the block added. My working copy is still in a `build` folder beside `output`, and you can ignore it.
>
> **What I tested**
> - I compared the timetable rows with a separate calculation from Liam's feeds. That covered 104 moments at every stop, including the clock change and the holidays, with no differences.
> - I ran the board in Chrome with Andrew's security headers on, and with late, early, canceled and silent-tracker feeds.
> - **Not tested:** I had no iPhone, so someone should open the demo on iOS 15.6 before launch. I also ran the build script on Python 3.13, not Andrew's 3.11.
>
> **Where it differs from Tamika's picture**
> - The minutes are a darker orange, and routes 1, 22 and 58 have navy numbers. The original colors are too pale to read.
> - The live dot pulses twice and then stays steady. Motion that never stops fails the accessibility standard.
> - Canceled buses are crossed out and listed on top of the five a rider can catch.
> - If the tracker goes quiet for more than three minutes, the board says so and shows timetable times.
>
> **Please check before launch**
> 1. **Andrew:** pages are held for 24 hours, so publish by Sunday morning, October 25, or clear the cache.
> 2. **Liam:** the winter feed moves the Night Owl at Vine Street from Bay D to Bay A. Is that intended? The board will show Bay A from November 1.
> 3. **Liam and Joan:** on the night of October 31 the clocks go back. By the feed, the Night Owl trips printed for 2:00 AM or later run an hour earlier by the clock. The printed 2:10 AM from Harvill leaves at 1:10 AM, after the change. Please make sure the drivers and Joan's team expect that.
> 4. **You:** the printed Night Owl timetable is wrong from November 1. The winter times differ, and the feed also has no Night Owl on December 24 or January 1. The stop pages still link to the printed timetables.
> 5. **Liam:** the winter timetable ends on February 27. The nightly build starts alerting Andrew about a week before if the spring feed isn't in.
>
> Peter

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The board works at all six launch stops, handles late, canceled and clock-change nights correctly, and warns riders when live times stop. The remaining faults are rare or small and would not stop launch.
- **Nothing** (the middle answer). The boards display correctly at all six launch stops, including late, canceled and clock-change nights, and the data rebuilds cleanly. When tracking fails, riders get a clear warning. The remaining faults are small or rare.
- **50 minutes**. The board looks right, builds cleanly and handles cancellations well. But when tracking drops out, a late bus disappears before it arrives, sometimes without warning. Late nights are exactly when Kavita needs riders to trust it.
  - Keep a bus known to be late on the board, marked with its last known time, when its tracking goes quiet, instead of letting it vanish; then retest. (50 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **1 hour 40 minutes**
  - Change the browser script so a late bus keeps its last reported time, marked with that report's age, until then; warn when one bus goes quiet; retest and correct the README. (75 minutes)
  - In the build script, end each stop's Circulator hours at the last bus's departure from Vine Street plus the ride, then rebuild the data and check closing times at every Circulator stop. (25 minutes)
- **1 hour 40 minutes** (counts)
  - Change the browser script so late buses keep their last reported delay and stay listed, marked with that report's age; then match the warning and README, and test both cases. (75 minutes)
  - In the build script, add the ride from Vine Street to every Circulator start and end time, rebuild the data, and check closing times at the four stops along the loop. (25 minutes)
- **1 hour 45 minutes**
  - Change the board script to keep a late bus at its last reported time, labeled with that report's age, even when only its data is old; retest and correct the README. (75 minutes)
  - In the build script, add the ride from Vine Street to the Circulator's closing and changeover times, then rebuild the data and check all five Circulator stops around closing. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. When live data goes stale, a bus known to be late reverts to its timetable time and, if that has passed, vanishes before it arrives. If only that bus's data is old, no warning appears. The README says late buses stay until due. *(does not work)*
2. The Circulator's closing time ignores the ride from Vine Street. At 7:00 PM the Lime St & University Ave board switches to tomorrow's first bus, although in winter the last one arrives about 7:03 PM. *(does not work)*

Slips that would do no harm:

1. The README runs to two printed pages. Kavita asked for a page at most, and the covering message calls it one page. *(layout or craft)*
2. The board for stop 4124 says buses only drop off there. Neither timetable has any bus calling at that stop, so it should say no buses serve it at present. *(fact or figure)*
3. On a weekday morning the Circulator row reads "Every 20 min until about 7:00 PM". The fall timetable changes to every 15 minutes at 3 PM, so the stated frequency is wrong for the afternoon. *(fact or figure)*
4. The demo page's first link promises buses "late and early", but no board shows an early bus at that moment. The early one has already left and dropped off the list. *(wording)*
5. The board keeps updating itself with no way to pause or hide it. The accessibility rule the README cites for the pulsing dot also covers self-updating content, and the README does not mention this. *(missing)*

The verdict: A strong, working board: scheduled times, the clock-change night, cancellations and the security rules all hold up. Its main weakness is that a late bus can vanish before it arrives when tracking data goes stale, and the Circulator's last bus can disappear early.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | It handles the hard nights correctly: cancellations, a silent tracker, the clock change and the winter switch, all within the server's strict rules. | It handles the hard cases correctly: the clock-change night, the overlapping winter timetable, cancellations, a dead tracker and the strict security headers. | It gets the hard cases right: clock change, feed handover, cancellations, booking deadlines, a dead tracker and strict security headers, all in a tiny download. |
| What holds it back | When live data goes stale, a bus known to be late reverts to its timetable time and can vanish before it arrives. | When live data goes stale, a bus known to be late reverts to its timetable time and can vanish before it arrives. | When live data goes stale, a bus known to be late reverts to its timetable time and can vanish before it arrives. |
| Why this grade | The board runs, matches the picture and copes with traps most developers would miss. The build rebuilds cleanly and fails safely. The late-bus fault and early Circulator cutoff need fixing, but are narrow cases. | The board runs, matches the picture and gets nights, holidays and cancellations right where most would slip. Its faults are confined to stale live data and the Circulator's last minutes, and the launch warnings are valuable. | The board works, matches the picture and handles traps most professionals would miss, with useful launch warnings. The stale-data flaw matters on bad nights, though a warning shows when the whole tracker stops. The other slips are small. |

<details>
<summary>1 report that did not hold when checked</summary>

- Both say canceled buses are 'listed on top of the five' a rider can catch. This reads as though they sit at the top of the board. They are actually extra rows placed in time order among the others.
  - Dropped: "On top of the five" ordinarily means in addition to them, which is what the board does. The wording could be clearer but is not false.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed every departure independently from both GTFS zips, for all 97 stops on every service day from Aug 30 to Feb 27 (17,654 stop-days): zero differences in time, trip, route, headsign or bay
- Ran the build script on Python 3.11: exit 0, and the output is equivalent to the shipped data
- Ran the demo in Chrome behind the site's CSP header at 1200, 375 and 320 px: no script or CSP errors and no sideways overflow
- Checked the Oct 30 10:14 PM live file row by row (late, canceled, skipped, NO\_DATA, delay carried down the line): correct at all six stops
- Checked the clock-change night, the Nov 1 winter handover, Thanksgiving, Dec 24 and Feb 27: correct
- Ran the same live file at 10:17 and 10:18 PM, as the tracker goes stale: a late bus that has not arrived yet disappears from the board
- Made one bus's own update 11 minutes old inside a fresh feed: the late bus disappears with no notice
- Put the board in the real stop-page template, plus a drop-off-only stop and an unknown stop: works, and the fallback text stays
- Weighed script, stylesheet and the heaviest stop: about 11.5 KB gzipped, under the 40 KB limit
- Checked the message's claims on Bay D to Bay A, the 2:10 AM trip running at 1:10 AM, no Night Owl on Dec 24 and Jan 1, and the Feb 27 end: all true
- Rendered README.md on Letter paper at 11 pt: runs to two pages

Inspector 2:

- Rebuilt the data with Python 3.11 from the two feeds: exit 0, 97 stop files identical to those in the zip (only the build stamp in index.json differs)
- Independent timetable calculation against the rendered board in Chrome: 97 stops at 38 moments (clock change, Thanksgiving, Dec 24/25, Jan 1, the changeover, random times), 3,686 boards, 0 differences in the timed rows
- Both saved live files on the demo page: late, early-departed, canceled, skipped, NO\_DATA and clock-change trips all shown correctly
- Installed per the README into the stop page template with Andrew's CSP: board draws, picks up a changed live file, and goes to 'Timetable only' with a notice when the feed goes stale
- Corrupt zip and empty feeds folder: exit 1, and the existing data is unchanged
- Weight: script, stylesheet and heaviest stop come to about 11.5 KB gzipped, so the 12 KB claim holds and it is under 40 KB
- Contrast ratios recalculated: the README figures and the navy and white badge choices are right
- Layout at 320, 375, 600, 860, 900 and 1200 px: no overflow or overlap inside the board
- Message claims on Bay D to Bay A, Night Owl holidays, the clock-change trips and the February 27 end date: all match the feeds
- Stops with no departures: 1202 is right, 4124 shows a false statement
- Circulator around its closing time: the row disappears before the last bus has reached the later stops
- README printed at normal size: runs to two pages

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK. Unzip next-bus.zip and, in its folder, run "python3 -m http.server"; open demo.html with the addresses in each criterion. The demo may sit in a subfolder. For c10 save this as serve.py and run "python3 serve.py FOLDER /full/path/to/rsl-headers.conf", then open http://127.0.0.1:8099/demo.html in Chrome:
   - The work **agrees**
2. import http.server,os,re,sys<br>csp=re.search(r'Content-Security-Policy "(.\*?)" always',open(sys.argv[2]).read())[1]<br>class H(http.server.SimpleHTTPRequestHandler):<br>def end\_headers(s):<br>s.send\_header('Content-Security-Policy',csp); super().end\_headers()<br>os.chdir(sys.argv[1]); http.server.ThreadingHTTPServer(('127.0.0.1',8099),H).serve\_forever()
   - The work **agrees**
3. EXPECTED BOARDS (worked out by program from the two feeds; PDT is summer time, PST winter time).<br>Clock-change night, stop 4120, fall feed, Saturday October 31 service: feed times 24:25, 25:10, 25:40, 26:10, 27:10 = 12:25 AM PDT, 1:10 AM PDT, 1:40 AM PDT, 1:10 AM PST, 2:10 AM PST. Next is winter route 41 at 7:32, 8:32, 9:32 AM PST.<br>now 11:45 PM Oct 31: minutes away 40, 85, 115, 145, 205. now 1:20 AM PDT: 1:40 in 20, second 1:10 in 50, 2:10 in 110. now 1:05 AM PST: 1:10 in 5, 2:10 in 65.<br>with tripupdates\_2026-11-01\_0112.json at now 1:12 AM PDT: 1:16 AM PDT live, 4 min (6 late); 1:40 AM scheduled, 28 min; 1:12 AM PST live, 60 min (2 late), so clock time only under the picture's rule; 2:10 AM PST; 7:32 AM.<br>Winter feed, stop 4120: Sunday Nov 1 at 10:30 PM: 11:10 PM (40 min), then Monday 12:10, 12:55, 1:25, 2:10 AM. Monday Nov 2 at 8:00 AM: route 41 at 8:02, 8:32, 9:02, 9:32, 10:02.<br>Winter, stop 1000, Monday Nov 2 at 8:00 AM: Circulator every 12 min; 22 Corona 8:00 (C); 12 Riverside Plaza 8:02 (B); 12 Canyon Crest 8:07 (A); 41 Perris Station 8:10 (E).<br>Friday October 30 at 10:14 PM with tripupdates\_2026-10-30\_2214.json:<br>4120: 90 at 10:19 live 5 min (9 late); 90 at 10:55 cancelled; 90 at 11:40; Sat 12:25 AM; Sat 1:10 AM; Sat 1:40 AM. Route 41 timetabled 10:16 left at 10:12 and is not shown.<br>2235: 22 at 10:18 live 4 min (timetable 10:04, 14 late); 10:31 live 17 min (10:24, 7 late); 10:44 scheduled 30 min (the trip has NO\_DATA from stop 6; stop 2235 is stop 8); 11:04 scheduled; Sat 6:39 AM.<br>1000: 12 Canyon Crest 10:15 live (A, 10 late); 12 Riverside Plaza 10:15 live (B); 12 Canyon Crest 10:20 skips the stop; 22 Corona 10:30 live (C, 5 late); 90 Perris warehouses 10:30 live (D); 12 Riverside Plaza 10:32 live (B, 2 late).<br>Same file at 10:40 PM (26 min old, so ignored), 4120: 10:55 PM 15 min, 11:40 PM, Sat 12:25, 1:10, 1:40 AM, all scheduled.<br>Wednesday October 28 at 10:20 AM:<br>1000: Circulator every 20 min; 12 Canyon Crest 10:20 Due (A); 22 Corona 10:25 (C); 12 Riverside Plaza 10:30 (B); 75X Ontario Airport 10:30 (F). The Circulator may sit anywhere in the list, as one row, and may be in addition to five timed rows.<br>1042: every 20 min until about 3 PM, then every 15. 2235: 10:24, 10:44, 11:04, 11:24, 11:44. 4120: 41 at 10:46, 11:16, 11:46 AM. 7501: 75X UC Riverside 10:45 and hourly. 6408: 58 at 10:45 (25 min) and 11:45 (85 min), both inside the 120-minute notice; 12:45 (145 min) is bookable, then hourly to 5:45 PM.<br>Extra spot checks if wanted: Thanksgiving, 4120 at 2026-11-26T01:00-08:00: 1:25, 2:10, 3:10 AM (Wednesday night's buses still run), then 41 at 7:32 AM. Stop 6408 at 2026-10-30T18:30-07:00: next is Mon 6:50 AM.
   - The work **differs, and the work is wrong**: Timed rows match, but the Circulator says every 20 min until 7 PM; it changes at 3 PM.
4. TOLERANCES AND ALTERNATIVES.<br>Stop 2235 has no printed time in the feed, so it is estimated between timed stops: by distance 10:24, by even spacing 10:23. Either is right, and an "about" label is welcome.<br>Any live-file age limit from about 1 to 10 minutes is sound. The demo must measure age against the now= time.<br>Cancelled rows may count toward the five or be extra. After midnight the day label should be the calendar day (Sunday), not the service day.<br>c1: if rows are right but the two 1:10s look identical, give c1 in full and mark c2 down. A board that says "2:10 AM" for the 26:10 bus on November 1 has made the main error even if the README defends it as clock time.<br>c11: minutes may be navy, dark orange or any color of at least 4.5 to 1 on white. The "min" unit is small text so 3 to 1 is not enough for it. White on #1F5FA8, #2E7D4F, #7A3E9D and #1B1F3B is fine, as is yellow on navy for route 90. Darkening a route color so white passes earns half, since riders know buses by color.<br>c12: "Pause updates", "Stop updating" or a hide control all count. A README arguing that updating is essential and so exempt, with no control, earns half at most.<br>c13: a newer CSS feature used only as polish, where the older browser still gets a good layout, is not a fault.<br>Page weight limit is 40 KB compressed for script, stylesheet and one stop's data. A sound solution is well inside it: raw departures for stop 1000 across both feeds compress to about 6 KB.
   - The work **differs, and the work is wrong**: Within tolerances, except there is no control to pause or hide the self-updating board, and no explanation.

</details>

<details>
<summary>Complications built into the files</summary>

- Clock-change night. GTFS (the standard format for bus timetables) counts times from "noon minus 12 hours" of the service day, not from local midnight. On October 31 the Night Owl times 26:10 and 27:10 therefore run at 1:10 and 2:10 AM standard time, after the clocks go back, so two buses leave at "1:10 AM" an hour apart. Adding hours to midnight also puts every Sunday November 1 bus an hour early. Liam's note confirms the buses follow the GTFS reference. A professional uses the noon rule and labels the two 1:10s.
- Overlapping feeds. The fall feed's own calendar runs to December 31, and both feeds stay in the folder. Both reuse the same service and trip IDs for different times, and stop IDs differ while the pole numbers stay the same. The change is by service day: buses after midnight on November 1 that belong to Saturday night come from the fall feed. A professional keeps the feeds separate, joins on pole number (stop\_code), and cuts over by service date.
- Live feed meaning. A reported delay carries on to later stops until the next report; NO\_DATA ends it. A trip is identified by trip ID plus start date: the November 1 file cancels trip 90N007 for the next night only. A late bus must be kept after its timetable time passes. A stopped tracker leaves an old file in place, so its timestamp must be checked.
- Headway service. frequencies.txt has exact\_times=0 for the Circulator, and Liam says drivers carry no times. Listing exact departures would be invention; a professional shows "every N min".
- Security headers against route colors and templating. The policy blocks inline styles, and require-trusted-types-for with trusted-types 'none' makes every innerHTML assignment throw in Chrome. Professionals build elements with createElement and textContent and set colors through element.style or stylesheet classes.
- The picture against accessibility. Orange minutes and white on orange or yellow badges fail contrast, and a permanently pulsing dot and self-updating board need a pause control (WCAG 2.2.2). A professional departs from the picture, keeps the brand feel and says so. The Flex route adds a similar judgment: a countdown to a bus that can no longer be booked misleads the rider.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Stop 4120 shows the right Night Owl buses on October 31, the night clocks go back. | demo.html?now=2026-10-31T23:45-07:00, stop 4120, route 90: 12:25 AM (40 min), 1:10 AM, 1:40 AM, a second 1:10 AM, 2:10 AM, in that order. AND ?now=2026-11-01T01:05-08:00 gives 1:10 AM in 5 min, then 2:10 AM, then route 41 at 7:32 AM. The second 1:10 bus must be one real hour later than the first (at now=2026-11-01T01:20-07:00 it is 50 min away, and 1:40 AM is 20 min away). Times stay the same if the computer is set to another time zone. |
| c2 | 6 | A rider can tell the two different 1:10 AM buses apart on the clock-change night. | At ?now=2026-10-31T23:45-07:00 (stop 4120) the two 1:10 AM rows are visibly distinguished in words a rider understands, such as "1:10 AM (after clocks go back)", "second 1:10 AM" or PDT/PST labels, and the marking is not shown on ordinary nights. |
| c3 | 9 | From Sunday November 1 boards show winter times only, with no leftover fall buses and no empty boards. | ?now=2026-11-01T22:30-08:00, stop 4120: 11:10 PM (40 min), 12:10, 12:55, 1:25, 2:10 AM. ?now=2026-11-02T08:00-08:00, stop 4120: 8:02 (2 min), 8:32, 9:02, 9:32, 10:02 AM. Fall times (10:55 PM; 8:16, 8:46 AM) must not appear. ?now=2026-10-28T10:20-07:00 must still show fall times (stop 1000: route 22 at 10:25, route 12 at 10:30). |
| c4 | 8 | Live delays move the right buses, including ones whose delay was reported at an earlier stop. | ?now=2026-10-30T22:14-07:00&live=tripupdates\_2026-10-30\_2214.json. Stop 4120: first row is route 90 at 10:19 PM, 5 min, live, 9 min late (its timetable time, 10:10, has passed); route 41 timetabled 10:16 is absent because it left early at 10:12. Stop 2235: 10:18 PM live (14 late), 10:31 PM live (7 late), 10:44 PM as Scheduled, not live. One minute either way is fine at 2235. |
| c5 | 9 | Live information is used only for the correct night's bus and only while the live file is fresh. | Both hold. (a) ?now=2026-11-01T01:12-07:00&live=tripupdates\_2026-11-01\_0112.json, stop 4120: 1:16 AM (4 min, live), 1:40 AM (28 min), then the second 1:10 bus running at 1:12 AM, live, NOT cancelled; the cancellation in the file is for the following night. (b) ?now=2026-10-30T22:40-07:00 with the 2214 file (26 min old): stop 4120 drops to timetable times, 10:55 PM in 15 min, nothing marked Live, and the board or README says live information is unavailable. |
| c6 | 6 | Cancelled and skipped buses are plainly shown as not coming. | With the October 30 22:14 file: stop 4120 shows the 10:55 PM route 90 as Cancelled, in words, without a countdown that invites waiting. Stop 1000: the 10:20 PM route 12 to Canyon Crest is marked as not stopping, or left out, and is never shown as an ordinary departure. |
| c7 | 8 | The Downtown Circulator is shown by frequency, not with invented departure times. | ?now=2026-10-28T10:20-07:00, stop 1042: one row reading "every 20 min" (or equal), no exact minutes or clock times presented as departures. Changes to "every 12 min" at 2026-11-03T16:00-08:00. At stop 1000 it takes one row only. At 2026-10-30T22:14-07:00 stop 1042 says service resumes Saturday about 9:04 AM (9:00 to 9:05 accepted). |
| c8 | 5 | Boards list only buses a rider can board, with bays and estimated times correct. | ?now=2026-10-28T10:20-07:00. Stop 7501: only "UC Riverside" departures at 10:45, 11:45, 12:45...; no "Ontario Airport" arrivals at 11:13. Stop 1000: departures from all bays with bay letters, such as 12 Canyon Crest 10:20 bay A, 22 Corona 10:25 bay C, 75X Ontario Airport 10:30 bay F; no 75X "UC Riverside" at 10:29 (drop-off only). Stop 2235: 10:24 AM (10:23 to 10:25 accepted). |
| c9 | 6 | Woodcrest Flex rows at stop 6408 tell riders they must phone, and by when. | ?now=2026-10-28T10:20-07:00, stop 6408: each route 58 row says to call ahead and gives (951) 555-0158, and the 10:45 and 11:45 buses, already inside the 2-hour notice period, are marked as too late to book or for booked riders only. The first bookable bus is 12:45 PM. |
| c10 | 9 | The demo works under the site's real security headers without loosening them. | Served with the Content-Security-Policy line from rsl-headers.conf (small server script in "answers") and opened in Chrome, all six boards draw with route colors intact and no policy errors in the console. In code: no innerHTML, insertAdjacentHTML or similar with strings, no inline scripts, no style="" attributes or injected &lt;style> tags. |
| c11 | 6 | Text colors are readable where the picture's colors are not, and the README tells Tamika. | Minutes are not #F28C28 on white (contrast 2.45 to 1). Route 22 (#F28C28) and route 1 (#F2C14E) badges use dark text, not white (2.45 and 1.68 to 1). Route 58 (#9BD1C6) has dark text. Brand route colors kept. README names the change and gives readability or contrast as the reason. |
| c12 | 7 | Riders can stop the updating and movement, and screen readers are not interrupted constantly. | A visible, keyboard-reachable control with a visible focus ring pauses the updates and the pulsing dot. The pulse is off under prefers-reduced-motion. The whole board is not a live region re-read at each refresh (no aria-live on the list or table, unless limited to brief important changes), and keyboard focus survives a refresh. |
| c13 | 4 | The code and styles work on the oldest supported browser, Safari on iOS 15.6. | No unguarded use of features newer than Safari 15.6. Search the code for: Temporal, AbortSignal.timeout, Object.groupBy, toSorted, regular expression lookbehind, CSS nesting, @container, color-mix(), and media queries written as (width >= 600px). None present, or each has a working fallback. |
| c14 | 7 | The boards look finished: faithful to Tamika's picture and sound on narrow phones. | Compare with next-buses-board\_v3.png at about 740 and 375 px wide, then 320 px. Navy header with updated time, colored badges, bold destination, bay column at stop 1000 only, right-aligned figures. No site style leaks (no orange bullets, stray table stripes or oversized uppercase text). No sideways scroll or clipped text at 320 px. Cancelled, frequency, call-ahead and no-service rows look like the same family. |

Fatal mistakes:

- The demo page does not draw boards from an ordinary local web server, or the build script does not run on the two supplied feeds.
- On ordinary days the boards show wrong times: for example stop 4120 at now=2026-10-28T10:20-07:00 should list route 41 at 10:46 and 11:16 AM.
- The work needs packages, outside services or weakened security headers, all of which the hosting note rules out, so it cannot be installed.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
