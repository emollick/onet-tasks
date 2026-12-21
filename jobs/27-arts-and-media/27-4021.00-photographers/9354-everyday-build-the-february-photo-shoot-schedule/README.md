# Build the February photo shoot schedule

[All jobs](../../../README.md) › [Arts and media](../../README.md) › [Photographers](../README.md) › everyday assignment for O\*NET task 9354

> **O\*NET task:** Perform general office duties, such as scheduling appointments, keeping books, and ordering supplies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Schedule a month of photo jobs for a construction company's two staff photographers, with travel, light, weather dates, edit time and a headshot sitting list. |
|:---|:---|
| Employer (invented) | Tillman-Yerger Constructors, Inc., Jackson, MS |
| To hand over | Excel workbook with month calendar, day-by-day bookings and headshot sitting list |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | Muse Ember: nothing; DeepSeek V4.1 Flash: 5 minutes |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Madison Stallworth, Lead Photographer  
> **From:** Arthur Mendez, Director of Marketing Communications  
> **Date:** Thursday, January 22, 2026  
> **Re:** February photo schedule
>
> Madison,
>
> First, thank you for January. Sergio told me the owners noticed how good the progress sets looked, and so did I.
>
> Now for February. The requests are all in, and I'd love for you to build the month's schedule for you and Darnell. Please put it in one Excel workbook with three sheets:
>
> 1. **Month at a glance.** A February calendar that prints on one landscape page, showing who is where each day. This one goes on the wall and out to the superintendents.
> 2. **Day-by-day bookings.** Every job with its request number, photographer, place and contact, the times for the day from loading to unloading, the kit to take, the weather date if it needs one, and the day the images will be delivered. You and Darnell will work from this, so please show edit time too.
> 3. **Headquarters headshot list.** A sitting time for each of the 42 people who signed up. Chidi will match names to the sign-up numbers and post it at the door.
>
> I've attached the request log, the site list with drive times, both calendars, the headshot sign-ups, sun times for Jackson and our booking guide. As far as I can see, everything can be fitted in. Where you have a choice of days, use your own judgment; you know the work better than I do.
>
> I'm happy to approve one hotel night on the Coast if it saves you a second long drive. Just show it on the schedule.
>
> Could I have the workbook by Tuesday, January 27? I'd like to send it round that afternoon so people can plan.
>
> Thank you, as always. I'm grateful for the care you two take.
>
> Arthur  
> amendez@tillmanyerger.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [calendars\_feb2026.xlsx](inputs/calendars_feb2026.xlsx) · Excel workbook, 7 KB
- [hq\_headshot\_signups.csv](inputs/hq_headshot_signups.csv) · CSV table, 4 KB
- [photo\_desk\_booking\_guide.docx](inputs/photo_desk_booking_guide.docx) · Word document, 38 KB
- [photo\_requests\_feb2026.xlsx](inputs/photo_requests_feb2026.xlsx) · Excel workbook, 10 KB
- [sites\_and\_drive\_times.xlsx](inputs/sites_and_drive_times.xlsx) · Excel workbook, 8 KB
- [sun\_times\_jackson\_feb2026.csv](inputs/sun_times_jackson_feb2026.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [photo\_schedule\_feb2026.xlsx](output/photo_schedule_feb2026.xlsx) · Excel workbook, 26 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Arthur,
>
> The February workbook is ready to send round. You were right that everything fits: all 24 live requests are booked inside their dates, and every delivery is on or before the day it's needed. Tunde withdrew the Natchez aerials (26-037), so they aren't booked.
>
> **Hotel night:** Darnell stays on the Coast Wednesday, February 25. He shoots Hattiesburg and Bayview on the way down, then the Coast Office headshots Thursday morning. In one day, those three jobs would run 12 hours 50 minutes, over our 12-hour limit. The hotel still needs booking.
>
> **Where the schedule is tight**
> - **Canton pour, Wednesday, February 4:** The Canton progress set is on the same visit, so it moves if the pour moves. Madison has Thursday clear for it. If the pour slips to Friday, the fire station picture moves to Monday, February 9, when B shift is also on duty.
> - **Headquarters headshots, February 11 and 12:** These are the only days that work for the room and the sign-ups. All 42 people have a time that fits what they asked for, and eight sittings are open for latecomers. Leadership is Thursday morning, with no second day behind it.
> - **Byram aerials:** If bad weather pushes these to February 4, Tunde gets them Monday, February 9. That is the day he needs them, but one day later than our usual two, because Darnell is out that Friday.
>
> **Before it goes out**
> - No one outside the Photo Desk has been contacted. The library, the Oxford leasing office and the fire station should each get a call to confirm.
> - Leave and personal appointments show only as "Out," and your meetings with Madison only as "Meeting," since the whole company may see this.
> - I assumed the desk has one van. Madison will need a pool car on February 10 and 25, and possibly on a few weather dates, which are listed under the bookings.
> - Chidi's list has a blank name column to fill in. I left off badge numbers and sign-up reasons because it will be posted at the door.
>
> The calendar prints on one letter page, and the headshot list on one page per day. The bookings sheet is set for 11 x 17.
>
> The workbook is `output/photo_schedule_feb2026.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every live request is booked within its dates, with workable travel, weather dates and headshot times. One set of photos is marked to go out on a travel day, but it's finished the day before and due four days later.
- **Nothing** (counts). Every job is booked within its dates, deadlines and travel limits, and all 42 sitters have suitable times. One delivery falls on a travel day, but those photos are finished the day before and not needed until Monday.
- **Nothing**. Every job is booked within its dates, hours and drive times, and all 42 sittings fit. The Byram photos are marked to go out on a travel day, but they're finished Wednesday and not needed until Monday.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The Byram aerial photos are marked to be sent Thursday, February 5, when Darnell is on the road to Oxford and Tupelo all day. They should go out Wednesday, when editing finishes. They are not needed until Monday, February 9. *(fact or figure)*

The verdict: A dependable schedule: all 24 live jobs fit their dates, travel and rest limits, and all 42 headshot sittings match people's availability. The only flaw is one delivery set for a day the photographer is travelling, which is easily absorbed.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | about the same |
| What it does best | It fits every live job, weather date, drive, kit and deadline into a workable month, pairing distant sites into sensible single trips. | Fits every live job, deadline, drive, kit and rest rule into a workable month, with sensible paired trips and usable weather dates. | Fits every live job, weather date and all 42 headshot sittings together without a clash, respecting daylight, travel, kit and working-hour limits. |
| What holds it back | The day-by-day sheet is wide and dense, and one send date falls on a day Darnell is travelling. | The day-by-day sheet is wide and dense, and one delivery is marked for a day Darnell is on the road. | The bookings sheet is wide and dense, with small print, and one delivery falls on a day Darnell is travelling. |
| Why this grade | All three sheets are ready to use. Sun direction, shift days, room openings, rest rules and sitters' availability are respected, with backup dates that work. Most professionals would miss at least one clash; the only slip here is harmless. | All three sheets are ready to use. Jobs, sitters, travel times and deadlines hold up against the source files, and private leave is kept off the wall calendar. Most professionals would miss a clash somewhere; this has one harmless slip. | This scheduling puzzle has many hidden conflicts, and most people would miss one or two. This workbook avoids them, adds backup plans, and can be sent out as is. Its only confirmed slip is harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every live job is booked within its dates, with sound travel times, weather dates and delivery days. All 42 headshot sittings fit people's availability. The "Meeting with Arthur" wording reveals nothing sensitive and changes nobody's plans.
- **Nothing** (counts). Every live job is booked within its dates, with workable travel times, daylight, backup days and deliveries, and all 42 sittings fit people's availability. The "Meeting with Arthur" wording reveals nothing sensitive, so it can go out today.
- **Nothing**. All 24 live jobs fit their dates, drive times, kit and deadlines, and all 42 headshot sittings suit people's availability. The calendar prints on one page. "Meeting with Arthur" on one sheet reveals nothing sensitive.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says Madison's meetings with Arthur appear only as "Meeting" because the whole company may see the workbook. The wall calendar does this, but the bookings sheet says "Meeting with Arthur" on February 3 and 27. The meeting subjects are not shown. *(wording)*

The verdict: A dependable schedule, ready to use: all 24 jobs fit their dates, drive times, daylight, rest rules and deadlines, and all 42 headshot sitters get a time that suits them. The only slip is a harmless mismatch over how two meetings are labelled.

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
| What it does best | Every live job fits its dates, light, travel, kit and delivery limits, with workable weather dates and sensible paired road trips. | Every live job fits its dates, light, travel and kit limits, with workable weather dates and honest fallback plans. | Every live job fits its dates, light, drive times, kit and rest rules, with workable weather dates and deliveries that meet every deadline. |
| What holds it back | The bookings sheet is dense, with 21 columns and small print, and takes effort to read on a working day. | The day-by-day sheet is very wide and dense, with 21 columns and small print, so it is slow to read on the road. | The bookings sheet is wide and dense, with 21 columns of small type, so it takes effort to follow on the road. |
| Why this grade | All 24 jobs and 42 headshot sittings are placed without a clash that matters, and tight spots are explained. Most professionals would miss a rule or two in a puzzle this tangled. It can go out as it is. | All 24 jobs and 42 headshots are fitted in correctly, with backup days, travel and editing time worked out. Most professionals would miss at least one hidden clash; only a trivial wording slip was found here. | All three sheets are ready to use. The plan avoids the hidden clashes, combines trips sensibly and warns where things are tight. Most professionals would miss at least one rule; the only slip found is trivial. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Coverage: 24 of the 25 logged requests are booked, and 26-037 (withdrawn) is correctly left out. Every job and weather date falls inside its earliest and latest dates.
- Delivery dates recalculated in working days: all firm jobs match the guide and meet the needed-by dates. The only late one is the Byram weather date (three working days), which is disclosed and still meets 2/9.
- On-site minutes match the request log for every job. The board booking also covers the wait until the 11:00 strike.
- Drive times, load and unload times, lunches, and day lengths recalculated by hand: all agree. The longest day is 11:30. The claimed 12 h 50 min for the three Coast jobs in one day is correct.
- Sunset and B shift checked for the fire station on 2/6 and 2/9: the on-site window runs from 75 minutes before sunset to 30 minutes after. Sun direction suits the Oxford and Brookhaven fronts.
- Site hours, Brookhaven interiors before 10:00, Thursday-only jobs, leave, meetings, CPR training and the dentist appointment: no conflicts.
- Kit, van and pool car use: no double booking. The pool car days listed match the rows.
- Weekly four-hour edit half days and 10-hour rest between days: met for both photographers every week.
- Headshot list: all 42 sign-ups appear once, with correct title, department and sitting type, and every availability limit is met. Breaks follow the guide, and there are eight open slots as stated.
- Page images: the calendar fits one landscape page, the headshot list is one page per day, and the bookings sheet is readable at 11 x 17.
- Claims in message.md compared with the workbook: all hold except how the meetings with Arthur are labelled.

Inspector 2:

- All 24 live requests are booked once (headquarters headshots over two days); 26-037 is correctly left out as withdrawn.
- Every shoot and weather date falls inside its request's earliest and latest dates, and on-site minutes match the log. The board job's longer span is the wait until 11:00 that the request describes.
- Delivery dates recomputed at 2 or 5 working days: all match the guide and meet the needed-by date. The two exceptions, the weather dates for Byram and the fire station, are explained in the notes.
- Drive, load, unload, lunch and day-length times recomputed for every trip: all correct. The longest day is 11:30, and the 12 h 50 min figure for doing the Coast in one day is right.
- Ten-hour rest, site hours, staff calendar clashes, Darnell-only aerials and single-kit use: no conflicts found.
- Each photographer has a four-hour edit half day every week, and no job or weather date sits on one.
- Dusk times for February 6 and 9 match sunset minus 75 and plus 30 minutes, and B shift is on duty both days. Sun bearings suit the Oxford and Brookhaven fronts.
- Headshot list: all 42 sign-ups appear once, with titles, departments and sitting types matching and every availability note met. Breaks, lunch, background change and room hours fit, and there are eight open slots as stated.
- Contacts and phone numbers match the site list; van and pool car days are consistent with one van.
- Print check: the calendar fits one landscape letter page, the headshot list is one page per day, and the bookings are four 11 x 17 pages. Nothing is clipped or unreadable.
- Claims in the message checked against the workbook and inputs: all hold.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **Muse Ember (Meta): nothing**. Public calendar stays generic and no meeting subject is shown. Arthur is already named openly elsewhere in the internal bookings, so this changes no booking or decision; use the workbook as it stands.
- **DeepSeek V4.1 Flash (DeepSeek): 5 minutes**. The schedule covers all 24 live requests, correct deliveries, 42 headshots and the required print settings. But two booking entries name Arthur, breaking the message's rule that these meetings appear only as 'Meeting'.
  - Change the 'Meeting with Arthur' entries on the bookings sheet for Feb 3 and Feb 27 to just 'Meeting', so the workbook does not reveal who Madison is meeting. (5 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 24 live requests must all be scheduled (26-014 to 26-038, 25 entries, less 26-037, withdrawn 1/20). A code-checked schedule that meets every rule exists; several day choices are open.
   - The work **agrees**
2. Headquarters headshots (26-032) need both Wed Feb 11 and Thu Feb 12. 36 standard x 10 min + 6 leadership x 20 min = 480 min, and Wednesday alone yields about 360 min after set-up, breaks, lunch and strike or wind-down. All six leadership sittings go in one block on Thu Feb 12 before 10:30 (8:15-10:15 works after a 15-minute light check, if the room is left set and locked overnight). The two payroll staff, the Safety Manager and the Senior Project Manager (HS-26, HS-13, HS-08, HS-28) must also be Thursday. Feb 18 and 25 are too late for images by Feb 20.
   - The work **agrees**
3. Darnell flies every aerial: 26-015 Vicksburg, 26-017 Gulfport, 26-018 Tupelo and 26-035 Byram, including their weather dates. Byram must be shot Feb 2-5 and needs a second date in the same span, because Darnell is off Fri Feb 6 and images are needed Mon Feb 9.
   - The work **agrees**
4. The Coast trip is best on Thu Feb 26: the only Thursday that falls in both the headshot window (26-033) and the Gulfport progress window, Feb 23-27 (26-017). Darnell goes. Hattiesburg (26-016) joins with the approved hotel night, for example Wed Feb 25 Hattiesburg, night on the Coast, Thu Feb 26 Gulfport. All three in one day would run about 12 h 50 min from loading to unloading, over the 12-hour limit. Madison covers the Feb 25 career fair if Darnell is travelling.
   - The work **agrees**
5. Madison Fire Station (26-025) is a dusk shoot on a B-shift day that leaves 5 working days before Feb 20: Feb 3, 6, 9 or 12, with another of these as weather date. On-site times from sunset less 75 min to plus 30 min: Feb 3 4:21-6:06 PM, Feb 6 4:24-6:09, Feb 9 4:27-6:12, Feb 12 4:29-6:14. If shot Feb 3, the same photographer cannot do the Feb 4 pour (loading about 4:40 AM) because of the 10-hour rest.
   - The work **agrees**
6. Brookhaven Library (26-024) faces east, so it is a morning job on site from about 7:30-7:45 AM, interiors finished by 10:00 and the front taken in morning sun. It leaves headquarters about 6:30-6:45 AM.
   - The work **agrees**
7. Natural shared trips: Tupelo with Oxford (about 11 h 30 min load to unload, Darnell; Oxford's south front is best from late morning to early afternoon), Vicksburg with Greenville (about 8 h 30 min, Darnell), Canton progress with the Feb 4 pour, Flowood progress with the Feb 19 topping-out, and the Pearl fleet with Terrence Hawkins's portrait in Feb 9-12.
   - The work **agrees**
8. Fixed dates: pour Feb 4 (on site 5:45 AM), groundbreaking Feb 10, safety lunch Feb 13, topping-out Feb 19, board Feb 24 (set-up by about 7:15 AM), career fair Feb 25. None takes a weather date. The apprentice class goes on Thu Feb 5, 12 or 19. Weather dates are needed for the 9 progress sets, Oxford, Brookhaven, the fire station, the fleet and Byram (14 requests). Delivery is 2 working days for progress, aerials, events and the pour, and 5 for portraits, completed projects and equipment.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
