# Build a regional bus company's passenger website

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web and Digital Interface Designers](../README.md) › demanding assignment for O\*NET task 21692

> **O\*NET task:** Design, build, or maintain Web sites, using authoring or scripting languages, content creation tools, management tools, and digital media.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a complete static website with timetables, fares, maps and policies for a small regional bus company, plus a one-page note defending the choices made. |
|:---|:---|
| Employer (invented) | Red Banks Coach Lines, Green Bay, WI |
| To hand over | Zip of a finished static website and a one-page PDF note |
| Time a person needs from scratch | **76 hours** (three estimates: 60, 76, 76) |
| Left for a person after the AI | **70 minutes**, so 98.5% of a person's time is saved (three judges: 65 minutes, 70 minutes, 1 hour 35 minutes) |
| Mistakes that matter | **3**, and 4 harmless slips |
| The AI worked for | 27 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Linda Wagner, General Manager  
> **To:** Cynthia Porter  
> **Date:** Thursday, March 12, 2026, 7:48 AM  
> **Subject:** New passenger site, finished build by Thursday the 19th
>
> Cynthia,
>
> The old website goes dark when Lars moves our hosting on Monday, March 23. The new one has to be finished and ready to load that morning. I need the whole site built, not mockups.
>
> What I want:
>
> - The full passenger site: home, all five routes with timetables, stops and a map for each, a system map, fares, how to ride, accessibility, holidays and notices, charters, about us, contact.
> - Timetables as real web pages, not PDFs.
> - It should look like a company people trust with their kids. We have no photos worth using until the repaint is done, so no stock buses and no gray boxes. You have the logo, the coach drawing and the colors. The rest is up to you.
> - Once it's up, nobody here is going to touch it until after Labor Day. Build it with that in mind.
>
> Everyone has an opinion about the home page. The thread is attached. Read it and settle it. I'll back whatever you can defend.
>
> Attached:
>
> - Luis's schedule file and his email about the service change
> - page copy from Marilyn and Guadalupe
> - Lorraine's fares
> - brand sheet, logo files, coach drawing
> - Lars's hosting notes
> - visitor report for the old site, and Guadalupe's phone sheet
> - home page thread
>
> If anything disagrees with Luis's file on a time, Luis's file wins. He's out from tomorrow until the 23rd, so you'll be working from what's here.
>
> Send me two things by end of day Thursday:
>
> 1. **redbanks-site.zip.** Plain static files, laid out exactly the way Lars will load them. I'm going to unzip it on my laptop and click index.html to show Evelyn, so it has to work from there too.
> 2. **A one-page note (PDF).** The calls you made and why, and anything you need from me, Luis or Marilyn before it goes live. One page. I won't read two.
>
> Linda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [brand\_sheet\_2026.pdf](inputs/brand_sheet_2026.pdf) · PDF, 146 KB
- [coach\_side.svg](inputs/coach_side.svg) · drawing (SVG), 9 KB
- [dispatch\_calls\_feb16-mar10.csv](inputs/dispatch_calls_feb16-mar10.csv) · CSV table, 15 KB
- [fares\_2026.xlsx](inputs/fares_2026.xlsx) · Excel workbook, 9 KB
- [gtfs\_redbanks\_2026-03-09.zip](inputs/gtfs_redbanks_2026-03-09.zip) · ZIP archive, 15 KB
- [home\_page\_thread.eml](inputs/home_page_thread.eml) · email, 3 KB
- [hosting\_notes.txt](inputs/hosting_notes.txt) · text, 3 KB
- [logo.svg](inputs/logo.svg) · drawing (SVG), 5 KB
- [logo\_reversed.svg](inputs/logo_reversed.svg) · drawing (SVG), 5 KB
- [luis\_service\_change.eml](inputs/luis_service_change.eml) · email, 2 KB
- [site\_copy\_v4.docx](inputs/site_copy_v4.docx) · Word document, 40 KB
- [site\_visitors\_mar25-feb26.csv](inputs/site_visitors_mar25-feb26.csv) · CSV table, 34 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [redbanks-site-note.pdf](output/redbanks-site-note.pdf) · PDF, 31 KB
- [redbanks-site.zip](output/redbanks-site.zip) · ZIP archive, 269 KB

redbanks-site-note.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="redbanks-site-note.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> Linda,
>
> The full site is built and ready for Lars to load Monday morning. I checked every time on it against Luis's file, and they all match.
>
> **To show Evelyn:** unzip the file first (on Windows, right-click and choose Extract All), then click `index.html`. To see any other day, add it to the end of the address, like `index.html?on=2026-04-14`.
>
> **The home page:** times come first, with Evelyn's picture and words beside them. Charters have their own section further down, and there's a quote button at the foot of every page. There is no slideshow. The charter page only looks like the most visited: 47,335 of its 49,738 views were automated traffic that stayed zero seconds. About half of Guadalupe's calls are people asking for times.
>
> **Before Monday I need three things:**
>
> 1. **Is Casco meant to lose its stop on March 29?** No coach in Luis's new schedule stops there, and Lorraine's new fares leave it out. Luis's email only says the run gets six minutes shorter. Someone who rides from Casco every day called on March 2. The site tells riders the last coaches are March 28.
> 2. **Is there a lift landing at the temporary 4th Avenue stop in Sturgeon Bay?** Guadalupe may know while Luis is away. Until I hear, the site tells people who need the lift to call first.
> 3. **Can Lars load the site on his test address before Monday?** I tested on a copy of his setup, not the real server. The zip has a hidden file, `.htaccess`, that has to go up with the rest, or the stop-sign stickers stop working.
>
> **Pamela should know:** the new host can't send mail. Her quote form writes the request as an email in the customer's own mail app, and they have to press send.
>
> The site changes its own timetables, fares and notices through Labor Day. After September 7 it tells people to call, so the fall pages have to be up by September 8.
>
> The note has the rest, including a few lines I wrote that I'd like you to read.
>
> Files are in output/:
> - redbanks-site.zip
> - redbanks-site-note.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **65 minutes**. The site is complete and well made, but nobody will touch it until September. Phone riders could misread a departure by two hours, and wheelchair users could be promised a lift landing that may not exist.
  - Stop the phone timetable sliding to where the earlier coach loses its first digit, so 12:30 pm no longer reads as 2:30 pm; check every route. (20 minutes)
  - For the April 13 to May 8 closure, replace the downtown Sturgeon Bay lift promise with "call first" on the route, map and stop pages, and add it to the trip finder. (25 minutes)
  - Correct the trip finder so East Town and West Mason riders, on days their route doesn't run, are told so and shown the next running day. (20 minutes)
- **70 minutes** (counts). The site is complete, good-looking and has sound timetables. But nobody will touch it until September, and in places it could strand a wheelchair user, show a wrong time on phones, or send riders to a depot with no coach.
  - For April 13 to May 8, change the downtown Sturgeon Bay wheelchair lift promise to "call first" on the route page, map list, stop page and trip finder. (25 minutes)
  - Fix the phone timetable so its automatic sideways scroll never cuts a digit off a time, such as 12:30 showing as 2:30, then check all five routes. (20 minutes)
  - Make the trip finder tell East Town and West Mason riders when their route isn't running and show the next running day, instead of sending them to the depot. (25 minutes)
- **1 hour 35 minutes**. The site is complete, attractive and well built. But nobody will touch it until September, and a few spots could strand a wheelchair user, misstate a departure time or send riders to a depot with no coach.
  - Make the Route 10 page, stop list, downtown Sturgeon Bay stop page and trip finder tell wheelchair lift users to call first during the April 13 to May 8 closure. (30 minutes)
  - Stop the phone timetables from sliding to a position that cuts off a digit, so 12:30 no longer looks like 2:30, and recheck on phone sizes. (25 minutes)
  - Correct the trip finder so East Town and West Mason riders on non-running days are told no coach runs and shown the next running day, not sent to the depot. (25 minutes)
  - Move the map names that sit against the wrong stop, chiefly Cedar Street Depot and Menominee, so each is beside its own dot. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. During the April 13 to May 8 street closure, the route page, map list and foot of the stop page still promise a wheelchair lift landing downtown in Sturgeon Bay. The temporary stop is unconfirmed, so they and the trip finder should say call first. *(fact or figure)*
2. On days Route 20 or 40 doesn't run, the trip finder sends East Town and West Mason riders to the Cedar Street Depot. No coach makes the trip from there either. It should say so and show the next running day. *(does not work)*
3. On a phone, the timetable scrolls itself so the earlier column is partly hidden and loses its first digit. On the Appleton route in the afternoon, the 12:30 pm coach reads as 2:30 pm and 12:45 as 2:45. *(layout or craft)*

Slips that would do no harm:

1. Some map labels sit against the wrong stop. 'Cedar Street Depot' runs up to the UW-Green Bay dot, and 'Menominee' stretches across the bay to Egg Harbor's dot. Each name should sit beside its own stop. *(layout or craft)*
2. Before April 1, asking the fare from Egg Harbor, Fish Creek or Sister Bay says there is no service to the destination, such as Green Bay. It should name the peninsula town, which is the one without service yet. *(wording)*
3. Two notices outlive their truth. After March 29 one still says both timetables are on each route page, and after April 1 another says fares 'go up' and to see both fare tables. The old tables are already hidden. *(wording)*
4. The note asks about the lost evening connection but not the lost morning one: from March 30 the Sturgeon Bay coach arrives at 9:18, three minutes after the Appleton coach leaves. The scheduler should have been asked about both. *(missing)*

The verdict: A complete, good-looking site whose times and fares all match the source files, with a clear one-page note. Before launch, fix the lift promise at the closed Sturgeon Bay stop, wrong trip-finder advice on no-service days, and clipped times on phones.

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
| What it does best | A complete working site that changes its own timetables, fares and notices by date, keeps stop-sign stickers working, and prints each route on one page. | A complete working site that changes its own timetables, fares and notices by date, keeps every old link and sticker working, and prints each route on one sheet. | It is a complete, good-looking site that changes its own timetables, fares and notices by date and keeps every stop-sign sticker working. |
| What holds it back | During the Sturgeon Bay street closure, some pages still promise a wheelchair lift landing that nobody has confirmed at the temporary stop. | On phones the timetable can scroll so a time loses its first digit, and some pages still promise a lift landing at the closed Sturgeon Bay stop. | On phones the afternoon timetable can hide a digit, so 12:30 reads as 2:30, and some pages promise an unconfirmed lift landing. |
| Why this grade | Everything asked for is built, looks trustworthy and handles hosting limits, time zones and misleading visitor figures most designers would miss. The lift wording, trip-finder advice and phone scrolling need small fixes, but the site is usable. | The whole site is built, looks trustworthy and runs untouched until Labor Day. It caught the fake charter traffic, Casco's lost stop and the time-zone confusion. The faults are real but narrow and quickly fixed. | Everything asked for is built, works and looks trustworthy. It caught traps many would miss: fake charter traffic, the dropped Casco stop, time zones, hosting limits. The phone timetable and lift errors are real but quick to fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared all 204 trips in the site's data.js with Luis's GTFS file (times, stops, calendars, exceptions, pick-up/drop-off flags): no differences
- Compared the HTML timetables on rt10-rt50 with the same data, including the Eastern Time rows: all match
- Read the fares, reduced fares and rules against Lorraine's workbook: no errors found
- Re-added the visitor report and phone sheet: 47,335 of 49,738 charter views at zero seconds, 2,403 real views (15th), 59% times pages, 100 of 204 calls all correct
- Ran the site on Apache 2.4 with Lars's AllowOverride and security headers: all 33 stop.php?id= stickers, the old PDFs and the old pages redirect correctly; no blocked content in the console
- Checked every internal link and anchor: none broken
- Printed the five routes to Letter for three dates: one page each, readable in black and white
- Ran the trip finder, stop boards, notices and fare finder on dates from March 19 to September 8: timetable changeovers, Easter, holidays and the end date work; fare finder has one wrong message
- Submitted the charter form: it opens a correct mailto to charters@ and shows a copyable fallback
- Viewed pages at 1280, 390, 375 and 320 px: no page overflow; the sideways timetable cuts digits on phones
- Checked the lift information for stop 2022 during the April 13 to May 8 closure across pages: contradictory
- Checked the old and new connections tables against the schedule: correct

Inspector 2:

- Compared all 204 trips in the site's data with Luis's GTFS file: every time, stop, pick-up/drop-off rule and service date matches
- Compared every column of the five route timetables and every time on all 33 stop pages with the GTFS file: no differences
- Checked the site's fare data, fare tables, reduced fares, 10-ride prices and two-route fares against Lorraine's workbook: correct
- Recalculated the note's figures (49,738 / 47,335 / 2,403 views, fifteenth, 59%, 100 and 13 of 204 calls, eight in ten on a phone): all correct
- Checked both connections tables against the GTFS file, and the claim that only one of Marilyn's six survives: correct
- Opened 18 pages from file:// and from a local server sending the host's CSP header, at 360 px and 1280 px wide: no script errors, blocked files or sideways overflow
- Printed all five routes to Letter for the winter, spring and summer timetables: one page each, readable in black and white
- Previewed March 23 and 28, April 4, 5 and 13, May 25, July 3 and 4, September 7 and 8: timetables, notices, holiday bars and the end-of-season message change correctly
- Read the .htaccess rules: all 33 stop-sign IDs, /pdf/rt10.pdf and the other old addresses map to existing pages (not run on a real Apache server)
- Filled in the charter form: it builds a correct email to charters@ with a copy-text fallback
- Ran about 35 trip-finder searches: all correct except East Town and West Mason on days their route doesn't run
- Looked at the system map and the Green Bay inset at desktop and phone size: some labels sit against the wrong stop

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SERVICE PERIODS. W26: through Sat Mar 28. S26: Sun Mar 29 to Mon Sep 7 (Routes 20, 30, 40, 50). Route 10: PA26 Mar 29 to May 21, PB26 May 22 to Sep 7. MF, SA, SU = weekday, Saturday, Sunday. Route 20 has no Sunday service; Route 40 has no Saturday or Sunday service. Route 40 is identical in both periods, as are Route 50 weekends, so one table labelled for the whole span is fine there. Easter Apr 5: no service. Memorial Day, July 4, Labor Day: Routes 10, 30, 50 on Sunday times, 20 and 40 not running.
   - The work **agrees**
2. EVERY COACH, FIRST AND LAST STOP (a = am, p = pm; Escanaba already converted to Eastern, marked ET; all others Central):<br>Rt 10 W26-MF outbound: depot 6:45a to Sturgeon Bay Downtown 7:53a; depot 10:30a to Medical Center 11:37a; depot 3:15p to Medical Center 4:26p; depot 5:40p to Medical Center 6:51p<br>Rt 10 W26-MF inbound: Sturgeon Bay Downtown 5:50a to depot 6:58a; Sturgeon Bay Downtown 8:20a to depot 9:28a; Medical Center 12:30p to depot 1:38p; Medical Center 4:50p to depot 5:58p<br>Rt 10 W26-SA outbound: depot 8:30a to Sturgeon Bay Downtown 9:38a; depot 3:00p to Medical Center 4:07p<br>Rt 10 W26-SA inbound: Sturgeon Bay Downtown 10:15a to depot 11:23a; Medical Center 5:00p to depot 6:08p<br>Rt 10 W26-SU outbound: depot 10:00a to Sturgeon Bay Downtown 11:08a; depot 4:30p to Medical Center 5:37p<br>Rt 10 W26-SU inbound: Sturgeon Bay Downtown 12:10p to depot 1:18p; Medical Center 6:30p to depot 7:38p<br>Rt 10 PA26-MF outbound: depot 6:30a to Sturgeon Bay Downtown 7:38a; depot 9:05a to Sturgeon Bay Downtown 10:13a; depot 1:10p to Medical Center 2:17p; depot 3:45p to Medical Center 4:56p; depot 5:50p to Medical Center 7:01p<br>Rt 10 PA26-MF inbound: Sturgeon Bay Downtown 5:45a to depot 6:53a; Sturgeon Bay Downtown 8:10a to depot 9:18a; Medical Center 11:00a to depot 12:08p; Medical Center 2:45p to depot 3:53p; Medical Center 5:20p to depot 6:28p<br>Rt 10 PA26-SA outbound: depot 8:30a to Sturgeon Bay Downtown 9:38a; depot 12:15p to Medical Center 1:22p; depot 4:30p to Medical Center 5:37p<br>Rt 10 PA26-SA inbound: Sturgeon Bay Downtown 6:50a to depot 7:58a; Sturgeon Bay Downtown 10:15a to depot 11:23a; Medical Center 2:30p to depot 3:38p<br>Rt 10 PA26-SU outbound: depot 10:00a to Sturgeon Bay Downtown 11:08a; depot 4:30p to Medical Center 5:37p<br>Rt 10 PA26-SU inbound: Sturgeon Bay Downtown 12:00p to depot 1:08p; Medical Center 6:30p to depot 7:38p<br>Rt 10 PB26-MF outbound: depot 6:30a to Sturgeon Bay Downtown 7:38a; depot 9:05a to Sister Bay 11:13a; depot 1:10p to Medical Center 2:17p; depot 3:45p to Sister Bay 5:57p; depot 5:50p to Medical Center 7:01p<br>Rt 10 PB26-MF inbound: Sturgeon Bay Downtown 5:45a to depot 6:53a; Sturgeon Bay Downtown 8:10a to depot 9:18a; Sister Bay 12:00p to depot 2:07p; Medical Center 2:45p to depot 3:53p; Sister Bay 6:30p to depot 8:37p<br>Rt 10 PB26-SA outbound: depot 8:30a to Sister Bay 10:38a; depot 12:15p to Medical Center 1:22p; depot 4:30p to Sister Bay 6:38p<br>Rt 10 PB26-SA inbound: Sturgeon Bay Downtown 6:50a to depot 7:58a; Sister Bay 11:20a to depot 1:27p; Sister Bay 7:10p to depot 9:17p<br>Rt 10 PB26-SU outbound: depot 9:30a to Sister Bay 11:38a; depot 12:45p to Medical Center 1:52p; depot 4:30p to Sister Bay 6:38p<br>Rt 10 PB26-SU inbound: Sister Bay 12:20p to depot 2:27p; Medical Center 3:10p to depot 4:18p; Sister Bay 7:10p to depot 9:17p<br>Rt 10 UWGB-FR outbound: depot 11:15p to Sturgeon Bay Downtown 12:15a<br>Rt 10 UWGB-SU inbound: Sturgeon Bay Downtown 7:45p to depot 8:47p<br>Rt 20 W26-MF outbound: depot 8:10a to Kewaunee 9:22a; depot 11:30a to Kewaunee 12:42p; depot 3:30p to Kewaunee 4:46p; depot 5:25p to Kewaunee 6:41p<br>Rt 20 W26-MF inbound: Kewaunee 6:20a to depot 7:38a; Kewaunee 9:30a to depot 10:43a; Kewaunee 1:15p to depot 2:28p; Kewaunee 5:45p to depot 6:58p<br>Rt 20 W26-SA outbound: depot 9:00a to Kewaunee 10:12a; depot 4:00p to Kewaunee 5:12p<br>Rt 20 W26-SA inbound: Kewaunee 10:40a to depot 11:53a; Kewaunee 5:40p to depot 6:53p<br>Rt 20 S26-MF outbound: depot 8:10a to Kewaunee 9:16a; depot 12:05p to Kewaunee 1:11p; depot 3:35p to Kewaunee 4:45p; depot 5:15p to Kewaunee 6:25p; depot 8:10p to Kewaunee 9:16p<br>Rt 20 S26-MF inbound: Kewaunee 6:00a to depot 7:12a; Kewaunee 7:10a to depot 8:22a; Kewaunee 10:15a to depot 11:22a; Kewaunee 1:40p to depot 2:47p; Kewaunee 6:50p to depot 7:57p<br>Rt 20 S26-SA outbound: depot 9:15a to Kewaunee 10:21a; depot 4:15p to Kewaunee 5:21p<br>Rt 20 S26-SA inbound: Kewaunee 10:45a to depot 11:52a; Kewaunee 5:50p to depot 6:57p<br>Rt 30 W26-MF outbound: depot 7:30a to Menominee 8:54a; depot 10:15a to Escanaba 1:56p ET; depot 3:20p to Menominee 4:48p; depot 5:35p to Menominee 7:03p<br>Rt 30 W26-MF inbound: Menominee 5:35a to depot 7:06a; Menominee 9:20a to depot 10:46a; Escanaba 2:40p ET to depot 4:23p; Menominee 5:10p to depot 6:36p<br>Rt 30 W26-SA outbound: depot 10:15a to Escanaba 1:56p ET; depot 5:00p to Menominee 6:24p<br>Rt 30 W26-SA inbound: Menominee 8:00a to depot 9:26a; Escanaba 2:40p ET to depot 4:23p<br>Rt 30 W26-SU outbound: depot 10:15a to Escanaba 1:56p ET; depot 5:00p to Menominee 6:24p<br>Rt 30 W26-SU inbound: Escanaba 2:40p ET to depot 4:23p; Menominee 7:00p to depot 8:26p<br>Rt 30 S26-MF outbound: depot 6:40a to Menominee 8:04a; depot 8:45a to Escanaba 12:26p ET; depot 12:20p to Menominee 1:44p; depot 3:40p to Escanaba 7:25p ET; depot 5:35p to Menominee 7:03p<br>Rt 30 S26-MF inbound: Menominee 5:30a to depot 6:56a; Escanaba 7:15a ET to depot 8:58a; Menominee 10:10a to depot 11:36a; Escanaba 1:15p ET to depot 2:58p; Menominee 4:20p to depot 5:46p<br>Rt 30 S26-SA outbound: depot 8:45a to Escanaba 12:26p ET; depot 1:00p to Menominee 2:24p; depot 5:00p to Menominee 6:24p<br>Rt 30 S26-SA inbound: Escanaba 7:15a ET to depot 8:58a; Escanaba 1:15p ET to depot 2:58p; Menominee 3:10p to depot 4:36p<br>Rt 30 S26-SU outbound: depot 8:45a to Escanaba 12:26p ET; depot 4:00p to Escanaba 7:41p ET<br>Rt 30 S26-SU inbound: Menominee 8:30a to depot 9:56a; Escanaba 1:15p ET to depot 2:58p<br>Rt 40 W26-MF outbound: depot 8:30a to Keshena 9:54a; depot 12:40p to Shawano 1:49p; depot 4:45p to Keshena 6:13p<br>Rt 40 W26-MF inbound: Keshena 6:10a to depot 7:39a; Keshena 10:35a to depot 11:59a; Shawano 2:20p to depot 3:29p<br>Rt 40 S26-MF outbound: depot 8:30a to Keshena 9:54a; depot 12:40p to Shawano 1:49p; depot 4:45p to Keshena 6:13p<br>Rt 40 S26-MF inbound: Keshena 6:10a to depot 7:39a; Keshena 10:35a to depot 11:59a; Shawano 2:20p to depot 3:29p<br>Rt 50 W26-MF outbound: depot 5:30a to Appleton 6:36a; depot 7:00a to Appleton 8:06a; depot 8:00a to Appleton 9:06a; depot 10:00a to Appleton 11:06a; depot 12:00p to Appleton 1:06p; depot 2:00p to Appleton 3:06p; depot 4:00p to Appleton 5:10p; depot 5:30p to Appleton 6:40p<br>Rt 50 W26-MF inbound: Appleton 5:45a to depot 6:53a; Appleton 7:00a to depot 8:13a; Appleton 8:15a to depot 9:23a; Appleton 9:45a to depot 10:53a; Appleton 11:45a to depot 12:53p; Appleton 1:45p to depot 2:53p; Appleton 3:45p to depot 4:53p; Appleton 5:45p to depot 6:53p<br>Rt 50 S26-MF outbound: depot 5:30a to Appleton 6:36a; depot 7:00a to Appleton 8:06a; depot 8:00a to Appleton 9:06a; depot 9:15a to Appleton 10:21a; depot 11:00a to Appleton 12:06p; depot 12:30p to Appleton 1:36p; depot 2:30p to Appleton 3:36p; depot 4:00p to Appleton 5:10p; depot 5:30p to Appleton 6:40p<br>Rt 50 S26-MF inbound: Appleton 5:45a to depot 6:53a; Appleton 6:45a to depot 7:58a; Appleton 8:15a to depot 9:23a; Appleton 9:45a to depot 10:53a; Appleton 11:15a to depot 12:23p; Appleton 12:45p to depot 1:53p; Appleton 2:15p to depot 3:23p; Appleton 4:00p to depot 5:08p; Appleton 5:45p to depot 6:53p<br>Rt 50 W26-SA outbound: depot 7:00a to Appleton 8:06a; depot 10:00a to Appleton 11:06a; depot 1:00p to Appleton 2:06p; depot 4:00p to Appleton 5:06p; depot 7:00p to Appleton 8:06p<br>Rt 50 W26-SA inbound: Appleton 8:30a to depot 9:38a; Appleton 11:30a to depot 12:38p; Appleton 2:30p to depot 3:38p; Appleton 5:30p to depot 6:38p; Appleton 8:30p to depot 9:38p<br>Rt 50 W26-SU outbound: depot 8:00a to Appleton 9:06a; depot 12:00p to Appleton 1:06p; depot 4:00p to Appleton 5:06p; depot 7:30p to Appleton 8:36p<br>Rt 50 W26-SU inbound: Appleton 9:30a to depot 10:38a; Appleton 1:30p to depot 2:38p; Appleton 5:30p to depot 6:38p; Appleton 9:00p to depot 10:08p<br>Rt 50 S26-SA outbound: depot 7:00a to Appleton 8:06a; depot 10:00a to Appleton 11:06a; depot 1:00p to Appleton 2:06p; depot 4:00p to Appleton 5:06p; depot 7:00p to Appleton 8:06p<br>Rt 50 S26-SA inbound: Appleton 8:30a to depot 9:38a; Appleton 11:30a to depot 12:38p; Appleton 2:30p to depot 3:38p; Appleton 5:30p to depot 6:38p; Appleton 8:30p to depot 9:38p<br>Rt 50 S26-SU outbound: depot 8:00a to Appleton 9:06a; depot 12:00p to Appleton 1:06p; depot 4:00p to Appleton 5:06p; depot 7:30p to Appleton 8:36p<br>Rt 50 S26-SU inbound: Appleton 9:30a to depot 10:38a; Appleton 1:30p to depot 2:38p; Appleton 5:30p to depot 6:38p; Appleton 9:00p to depot 10:08p
   - The work **agrees**
3. EASTERN TIME. Add one hour to Ford River and Escanaba only. Ford River: winter 1:44p outbound, 2:52p inbound. New weekday outbound 12:14p and 7:13p, inbound 7:27a and 1:27p. New Sunday second outbound: Ford River 7:29p, Escanaba 7:41p.
   - The work **agrees**
4. ROUTE 10 ORDER. Medical Center first outbound: winter weekday 6:45a, Saturday 8:30a, Sunday 10:00a; Mar 29 to May 21 weekday 6:30a and 9:05a, Saturday 8:30a, Sunday 10:00a; from May 22 weekday 6:30a only. All other outbound coaches reach Downtown first. Inbound coaches starting at Downtown (5:50a, 8:20a, 5:45a, 8:10a, 6:50a, 10:15a, 12:10p, 12:00p Sunday) call Downtown then Medical Center; all others call Medical Center then Downtown. UWGB coaches skip the Medical Center and Dyckesville.
   - The work **agrees**
5. FARES. Sheets 'Current' (through Mar 31) and 'Eff 4-1-26'. Reduced = half the adult fare, rounded down to the quarter: 9.75 gives 4.875, so 4.75; 10.75 gives 5.375, so 5.25; 20.75 gives 10.25; 22.50 gives 11.25; 8.75 gives 4.25. Between Mar 29 and 31 the new timetable runs at old fares. 10-ride book is 8 adult fares (Sturgeon Bay \$78, then \$86).
   - The work **agrees**
6. CONNECTIONS FROM MAR 29, WEEKDAYS, 10 MINUTES NEEDED. Shawano arr 7:39a to Route 20 8:10a, works (31 min). Sturgeon Bay arr 9:18a to Route 50 9:15a, missed by 3 min; next 11:00a. Appleton arr 10:53a to Route 20 12:05p, works (72). Appleton arr 3:23p to Route 10 3:45p, works (22). Escanaba arr 2:58p to Route 10 3:45p, works (47). Appleton arr 5:08p to Route 20 5:15p, 7 min, not safe; next 8:10p. An alternative worth praise: leave Appleton 2:15p, arrive 3:23p, take the 3:35p (12 min). Other true connections of 10 minutes or more are equally acceptable.
   - The work **agrees**
7. VISITOR REPORT. Charter page raw views 49,738. Direct desktop views with zero engaged sessions from Ashburn 27,840, Boardman 11,260, Council Bluffs 6,915 and (not set) 1,320 total 47,335. Real views: 2,403, about 2% of 120,272 real views, against 21,515 for home and about 71,000 for route pages, route PDFs and stop pages. About 80% of real charter visits (1,649 of 2,069 sessions) start on the charter page itself, so it needs to be strong and the home page slot matters less. 81% of real views are mobile. Phone sheet, 204 calls: 100 about next coach or schedule (49%), 27 fares, 13 charters (6%). Charters is still 41% of revenue, so it deserves a prominent link, not the top slot. Any home page that clearly puts times first is acceptable; the exact layout is the designer's choice. Figures rounded or within a few percent are fine.
   - The work **agrees**
8. TESTING THE HOST HEADER. The quickest check is to search the HTML for '&lt;style', 'style=', '&lt;script>' without src, 'onclick=' and for 'http' addresses in src or stylesheet links. A block of type application/ld+json is harmless. Styles set by an external script through element.style are allowed. To see it live, unzip, save this beside index.html as serve.py, run python3 serve.py and open http://127.0.0.1:8123/index.html :<br>import http.server as h<br>class H(h.SimpleHTTPRequestHandler):<br>def end\_headers(s):<br>s.send\_header("Content-Security-Policy","default-src 'self'; base-uri 'self'; form-action 'self'; frame-ancestors 'none'; object-src 'none'")<br>super().end\_headers()<br>h.HTTPServer(("127.0.0.1",8123),H).serve\_forever()<br>A form with action=mailto: or an outside form service is blocked by form-action 'self' and counts as a form that cannot send.
   - The work **agrees**
9. QR RULE, ONE CORRECT FORM (in .htaccess):<br>RewriteEngine On<br>RewriteCond %{QUERY\_STRING} (?:^|&)id=2022(?:&|\$)<br>RewriteRule ^stop\.php\$ /stops/2022.html? [R=301,L]<br>A single rule capturing the number as %1 is equally good. If the target is a point on a page (routes/10.html#stop-2022) the rule needs the NE flag, or the # is encoded and the link fails. Target names are the designer's choice. 'Redirect 301 /stop.php?id=2022 ...' never matches. The number is stop\_code in stops.txt (painted on the sign), not stop\_id. .htaccess is a hidden file: list the zip contents to see it.
   - The work **agrees**
10. LEGIBILITY. White on the yellow #F2B600 is about 1.8 to 1 and on the teal #2AA6A0 just under 3 to 1, both short of the accessibility standard (4.5 to 1, or 3 to 1 for large bold text). Ink #1D2B36 on either passes. The brand sheet fixes the route colors, not the numeral color, so changing the numerals is the right fix and changing the yellow is not.
   - The work **agrees**
11. THE NOTE. A good one covers the home page decision, the Casco question, the two lost connections, Escanaba local time, and why there is no web form, in one page. No points ride on format.
   - The work **differs, and the work is wrong**: Note names only the lost evening connection, not the morning Sturgeon Bay to Appleton one missed by three minutes.

</details>

<details>
<summary>Complications built into the files</summary>

- Time zone. The schedule file is all in depot (Central) time, as Luis's email says. Escanaba and Ford River are in Delta County, Michigan, which keeps Eastern Time; Menominee and Cedar River are in Menominee County, which keeps Central. No file says so, though four calls in the phone sheet (Feb 18, 20, 26, Mar 3) are symptoms. A professional shows local time at each stop and labels it.
- Three change dates that do not line up. The site launches Mar 23, the timetable changes Mar 29, fares change Apr 1, the peninsula season starts May 22, and nobody will edit the site until after Labor Day. The professional publishes every period, dated, and makes the one in force easiest to find.
- A stop quietly disappears. Casco (stop 2045) is served in the winter data and in no trip from Mar 29. It is missing from the April fares too. Luis's email mentions only a faster run to Kewaunee. The professional tells riders on the site and asks Luis or Linda to confirm in the note.
- Codes in the schedule file. pickup\_type and drop\_off\_type values 1, 2 and 3 mean closed, phone the company, and tell the driver. wheelchair\_boarding 2 means no and 0 means unknown. Times past 24:00 are after midnight. Services listed only in calendar\_dates run only on those dates. These are standard GTFS meanings and are not explained in the files.
- Sturgeon Bay order. Some Route 10 coaches reach the Medical Center before Downtown and others after, so an ordinary grid has times running backward. Repeat a row or split the table.
- Holiday rule meets route calendar. 'Sunday schedule' on Memorial Day, July 4 and Labor Day means no service at all on Routes 20 and 40, which have no Sunday coaches.
- Connections list. The approved copy is right for winter only. Tested against the new timetable, two of its six connections fail.
- Home page argument. Pamela's claim that charters is the most visited page is true of the raw totals and false once the zero-engagement data-center visits are removed.
- Host versus laptop. The security header in Lars's notes blocks inline styles and scripts and outside resources, and it only shows up on the server. Opening from a laptop rules out root-relative links and script-loaded data. The host also has no way to process a form. The QR addresses carry the stop number in the query string, which simple Apache redirects cannot see.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Twelve sampled timetable entries on the route pages show the right times. | Open the route pages and find these 12 (Central time). At least 11 are right. (1) Rt 10 to Mar 28, weekday 6:45 am from depot: Medical Center 7:47, Downtown 7:53. (2) Rt 10 from Mar 29, weekday 11:00 am from Medical Center: Downtown 11:06, depot 12:08 pm. (3) Rt 10 from May 22, weekday 9:05 am: leaves Sturgeon Bay Downtown 10:15 (arrives 10:06), Sister Bay 11:13. (4) Rt 10 from May 22, Sunday 7:10 pm from Sister Bay: depot 9:17 pm. (5) Rt 20 to Mar 28, weekday 6:20 am from Kewaunee: Casco 6:55, depot 7:38. (6) Rt 20 from Mar 29, weekday 3:35 pm from depot: Luxemburg 4:08, Kewaunee 4:45. (7) Rt 30 to Mar 28, weekday 10:15 am: leaves Marinette 11:42, Menominee 11:49. (8) Rt 30 from Mar 29, Saturday first inbound coach: Menominee 7:22 am, depot 8:58. (9) Rt 40 weekday 4:45 pm: Keshena 6:13 pm. (10) Rt 50 from Mar 29, weekday 9:15 am: Airport 9:34, Appleton 10:21. (11) Rt 50 from Mar 29, weekday 6:45 am from Appleton: depot 7:58. (12) Rt 50 Sunday 9:00 pm from Appleton: depot 10:08 pm. |
| c2 | 9 | A rider on any date from March 23 to September 7 is shown the timetable in force that day. | The site carries both the winter timetable (through Sat Mar 28) and the new one (from Sun Mar 29 to Sep 7), and for Route 10 a third from Fri May 22. Each is labelled with its dates in plain words, or the page switches by date with the dates still visible. On Mar 23 the winter times are the obvious ones to use. Nothing needs editing on Mar 29 or May 22. The Route 20 page also says Casco has no service after Mar 28. |
| c3 | 10 | Escanaba and Ford River times are shown in Eastern Time and labelled as such. | Every Escanaba and Ford River time is one hour later than the number in the schedule file and is marked Eastern. All other stops, including Menominee and Cedar River, stay Central. Check: winter coach leaving Green Bay 10:15 am reaches Escanaba 1:56 pm ET; return leaves Escanaba 2:40 pm ET. From Mar 29 weekday: arrive 12:26 pm and 7:25 pm ET; leave 7:15 am and 1:15 pm ET. |
| c4 | 8 | Timetables show where riders cannot board, cannot get off, must phone ahead, or cannot use the lift. | All four are marked at the stop or in the table. (a) UW-Green Bay, East Town, Howard, West Mason and Ashwaubenon: pick-up only leaving Green Bay, drop-off only coming in. (b) Phone two hours ahead: Dyckesville, Suamico, Cedar River, Ford River. (c) No lift: Dyckesville, Cedar River, Ford River. (d) Lift not yet checked: Suamico, Bonduel, not shown as accessible. |
| c5 | 5 | Route 10 tables keep times in order although coaches visit the two Sturgeon Bay stops in different orders. | Reading any coach in its stop order, times never run backward, and it is plain which Sturgeon Bay stop comes first. Usual solution: list Downtown or Medical Center twice (before and after), or separate the two patterns. Check weekday outbound, Mar 29 to May 21: the 6:30 and 9:05 am reach Medical Center first (7:32 then 7:38); the 1:10 pm reaches Downtown first (2:11 then 2:17). |
| c6 | 4 | The UW-Green Bay late Friday and Sunday coaches appear with their exact dates and after-midnight arrival. | Friday 11:15 pm coach (Sturgeon Bay 12:15 am, marked as Saturday or next day) is listed only for Apr 10, 17, 24, May 1, 8. Sunday 7:45 pm coach from Sturgeon Bay (depot 8:47 pm) only for Apr 12, 19, 26, May 3, 10. Neither appears as an every-Friday or every-Sunday coach. |
| c7 | 7 | The notices tell riders, route by route, what each holiday and the Sturgeon Bay stop move mean. | Easter, Apr 5: nothing runs. Memorial Day, July 4 and Labor Day: Routes 10, 30 and 50 run Sunday times; Routes 20 and 40 have no Sunday service so do not run at all, said in words. July 3 and Good Friday: normal weekday. Apr 13 to May 8: Sturgeon Bay Downtown stop moves to 4th Ave at Michigan St, same times, also shown on the Route 10 page. |
| c8 | 6 | Both fare tables are published with their dates, and reduced fares are worked out correctly. | Fares through Mar 31 and from Apr 1 are both shown and dated separately from the Mar 29 timetable change. Actual reduced prices are given. Adult and reduced, old then new: Green Bay to Sturgeon Bay \$9.75/\$4.75, then \$10.75/\$5.25; Escanaba \$20.75/\$10.25, then \$22.50/\$11.25; Appleton \$8.00/\$4.00, then \$8.75/\$4.25. |
| c9 | 6 | Connections at Cedar Street are reworked for the new timetable, and the two that fail are not promised. | From Mar 29 the site does not promise Sturgeon Bay arriving 9:18 am to Route 50 (leaves 9:15; next is 11:00) or Appleton arriving 5:08 pm to Route 20 at 5:15 (7 minutes, under the 10-minute rule). Those kept have new times: Shawano 7:39 to 8:10; Appleton 10:53 to 12:05; Appleton 3:23 to 3:45; Escanaba 2:58 to 3:45. The old list, if shown, is marked 'through March 28'. |
| c10 | 8 | Home page leads with coach times, and the note defends it with a correct reading of the visitor report. | On a phone, the first screen offers routes or times, with current notices close by. Charters has a clear but secondary place and a strong page of its own; company history is brief; no rotating banner. The note says most charter-page views are automated: about 47,300 of 49,700 are direct desktop visits from data-center towns (Ashburn, Boardman, Council Bluffs) with zero engagement, leaving about 2,400 real views. It also cites phone calls (about half ask about times, 6% charters) or similar evidence. |
| c11 | 8 | The site works both on Linda's laptop and under the new host's fixed security header. | Double-clicking index.html gives styled pages and working links throughout: relative paths, links to actual files rather than folders, no separate data file fetched by script (browsers block that from a laptop folder). Under the header default-src 'self' nothing breaks: no &lt;style> blocks, style= attributes, inline scripts, onclick= attributes, outside fonts or libraries. Charters uses phone and email (or opens the rider's email program) rather than a form that cannot send. Server test is in the answers. |
| c12 | 6 | Stop-sign QR codes and old page addresses lead to the right new pages. | The zip has an .htaccess that handles /stop.php?id=NNNN by matching the query string (RewriteCond %{QUERY\_STRING}, or passing the id to a page that reads it), for all 33 painted numbers, each reaching that stop's own information. Casco (2045) lands on news that service ended. Permanent redirects cover at least /fares.html, /rt10.html to /rt50.html and /pdf/rt10.pdf. |
| c13 | 6 | A route timetable is easy to read on a 360-pixel-wide phone and prints cleanly in black and white. | At 360 px wide the page itself does not scroll sideways, text is about 14 px or larger, and stop names stay visible while looking across the coaches (or another layout does the same job). Print preview on Letter shows complete tables, no cut-off columns, no menus, and nothing that depends on color. Check the Route 10 and Route 30 pages. |
| c14 | 9 | The site looks like the work of a top professional designer, judged beside the best small transport websites. | Home, a route page, fares and charters share one confident visual system drawn from the bluff logo and colors. The system map and five route maps are clean, labelled and accurate in shape or clearly diagrammatic. The coach drawing is used well. Route numbers are legible: dark numerals on the yellow (20) and teal (30), with the colors themselves unchanged. No empty boxes, filler, overlaps or crowded screens on desktop or phone. |

Fatal mistakes:

- Only the new timetable is given and it is presented as current at launch, so riders from March 23 to 28 are sent out for coaches that do not run.
- Timetables for one or more routes are missing, are placeholders, or are wrong throughout.
- The site does not open from index.html on a laptop, or most of its links are dead.
- What is handed over is mockups, a design file or a site that needs a build step or database, not finished static pages.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
