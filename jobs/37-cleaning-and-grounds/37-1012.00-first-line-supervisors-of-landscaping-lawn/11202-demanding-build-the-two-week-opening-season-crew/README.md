# Build the two-week opening-season crew schedule

[All jobs](../../../README.md) › [Cleaning and grounds](../../README.md) › [First-Line Supervisors of Landscaping, Lawn Service, and Groundskeeping Workers](../README.md) › demanding assignment for O\*NET task 11202

> **O\*NET task:** Schedule work for crews, depending on work priorities, crew or equipment availability, or weather conditions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Schedule a six-person sports turf crew for two weeks through heat, a forecast tropical rain and three field openings, and explain the trade-offs to the owner and a client. |
|:---|:---|
| Employer (invented) | Ware Road Sports Turf LLC, McAllen, TX |
| To hand over | Excel crew schedule workbook and a two-page Word document (note to the owner, reply to the client) |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 11) |
| Left for a person after the AI | **26 minutes**, so 95.7% of a person's time is saved (three judges: 21 minutes, 26 minutes, 26 minutes) |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Janice Carroll, janice@wareroadsportsturf.com  
> **To:** Crew scheduling  
> **Date:** Friday, August 14, 2026, 2:45 PM  
> **Subject:** FW: Stadium before the opener
>
> Please build the crew schedule for Monday, August 17 through Saturday, August 29. It has to cover Amanda's list below and everything else on the open jobs and regular service lists. The files are attached.
>
> I need two things:
>
> 1. An Excel workbook I can print and hand to the crews at 6:00 Monday. Give me one row per crew per stop: date, job number, site, start and finish on site, who is on it, which truck and trailer, and what equipment. Add a page showing each person by day with clock-in, clock-out and paid hours for the week. Add a page listing every job and every regular visit with its date. If something does not make these two weeks, show the new date and why.
>
> 2. A Word document, two pages at most. Page one is a note to me: the calls I have to make and by when, what you moved and why, and what we do if the weather does not follow the forecast. Page two is a reply to Amanda that I can send as is.
>
> Michael and Otis run the crews off this sheet, so a person or a truck can only be in one place at a time. Overtime is capped at 12 hours total for the two weeks.
>
> Janice
>
> ---------- Forwarded message ----------  
> **From:** Amanda Stewart, Athletic Director, St. Brendan Catholic School  
> **Date:** Friday, August 14, 2026, 1:20 PM  
> **Subject:** Stadium before the opener
>
> Janice,
>
> Here is what we need on the stadium field:
>
> - Scrimmage is Thursday the 20th at 6:00 pm. Basic lines are fine.
> - New sod down the middle, where soccer wore it out. I would like it in as early as possible so it has time to take. The board has approved up to \$6,000 for the sod and delivery.
> - Opener is Friday the 28th at 7:30 pm. Full paint with numbers and end zones.
> - The spray notice went up on the gate Thursday, good for all of next week.
> - JV will practice on the stadium field Tuesday through Thursday of game week, 4:00 to 6:00 pm, while their field is being reseeded.
>
> Can you tell me which day the sod goes in, and anything you need from us?
>
> Amanda Stewart

Files that came with it ([all of them as text](inputs-as-text.md)):

- [crew\_roster.xlsx](inputs/crew_roster.xlsx) · Excel workbook, 8 KB
- [drive\_times\_min.csv](inputs/drive_times_min.csv) · CSV table, 1 KB
- [equipment\_list.xlsx](inputs/equipment_list.xlsx) · Excel workbook, 7 KB
- [forecast\_hourly\_aug17-21.csv](inputs/forecast_hourly_aug17-21.csv) · CSV table, 5 KB
- [forecast\_two\_week\_0814.pdf](inputs/forecast_two_week_0814.pdf) · PDF, 4 KB
- [last\_week\_schedule\_aug10.xlsx](inputs/last_week_schedule_aug10.xlsx) · Excel workbook, 6 KB
- [office\_messages\_aug10-14.docx](inputs/office_messages_aug10-14.docx) · Word document, 38 KB
- [open\_jobs\_0814.xlsx](inputs/open_jobs_0814.xlsx) · Excel workbook, 9 KB
- [sedgeline75\_applicator\_sheet.pdf](inputs/sedgeline75_applicator_sheet.pdf) · PDF, 3 KB
- [service\_log\_jul20\_aug14.xlsx](inputs/service_log_jul20_aug14.xlsx) · Excel workbook, 8 KB
- [site\_book.docx](inputs/site_book.docx) · Word document, 39 KB
- [sod\_farm\_august\_sheet.pdf](inputs/sod_farm_august_sheet.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Crew\_Schedule\_Aug17-29.xlsx](output/Crew_Schedule_Aug17-29.xlsx) · Excel workbook, 27 KB
- [Note\_to\_Janice\_and\_Reply\_to\_Amanda.docx](output/Note_to_Janice_and_Reply_to_Amanda.docx) · Word document, 40 KB

Note\_to\_Janice\_and\_Reply\_to\_Amanda.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_to_Janice_and_Reply_to_Amanda.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Note_to_Janice_and_Reply_to_Amanda.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Janice,
>
> The crew schedule workbook and the two-page Word document are ready. Page one of the Word document is your note, and page two is the reply to Amanda. The crew sheets print one day to a page. I checked every stop against the drive times, and no person, truck or mower is in two places at once.
>
> **The sod goes in Tuesday, August 25.** Before that day the spray label, the skid steer repair and the weekend rain all rule it out. I planned on the farm's thick Sports cut because JV and the opener are on it within days. It costs \$3,790 delivered, against the board's \$6,000.
>
> **Two calls Monday can't slip:**
> - **By 9:00 am, Nolana Rental:** switch the aerator from Tuesday 8/25 to Tuesday 8/18.
> - **By noon, the sod farm:** switch Thursday's pallets to one Sports cut load for 8/25. After noon the pallets are ours and billed.
>
> **This weekend:** have Diana turn off the stadium's Monday 4:00 am watering, because Otis sprays there at 6:25.
>
> **Two jobs don't make these two weeks:**
> - **Infield mix at Bicentennial:** moves to Monday 8/31. The skins won't be dry enough on 8/25.
> - **The 34 interior palms at Las Palmas:** move to 9/3, 9/4, 9/10 and 9/11, if the manager agrees. The entrance and clubhouse palms get done Friday 8/21.
>
> Everything else is on the sheet, with no overtime and no Saturdays.
>
> **Please check these:**
> - **Palm crew:** I did not use Michael's plan. Ryan is 17, and federal rules bar him from chain saws and chippers. Amber isn't signed off on the chipper.
> - **Andrew and Amber:** I kept their outdoor hours short at first because of the heat. Andrew asked for full days, so he may bring it up.
> - **Faster mowing:** On some visits I used both mowers or a third person to finish sooner. Labor hours still meet the book.
> - **Lawn roller:** The sod needs one and it isn't on our equipment list. Ask Homer, or rent one from Nolana.
> - **JV practice:** The reply asks Amanda to move JV on Tuesday the 25th and keep them off the new strip Wednesday and Thursday. Make sure you're comfortable with that before you send it.
>
> Files are in /work/output:
> - Crew_Schedule_Aug17-29.xlsx
> - Note_to_Janice_and_Reply_to_Amanda.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **21 minutes**. The schedule, hours, sod choice and letter to Amanda are sound and can be used. A few lines in Janice's note and one crew reminder need fixing, because bad weather or a missed call could leave her caught out.
  - Rewrite the plan for heavy rain on August 25: say whether the sod is still laid or waits a day, since the old turf will already be gone. (8 minutes)
  - Set a backup day for the entrance palms before the manager's board visits August 31, or have Janice warn him that lightning could delay them. (8 minutes)
  - Add the Monday, August 24 calls to Janice's list: the sod farm at 6:00, before the crew cuts at 6:25, then Amanda. (3 minutes)
  - Add a reminder to the crew sheet for Andrew to get the stadium shed code from Otis by Wednesday, because Otis is off Thursday. (2 minutes)
- **26 minutes** (counts). The schedule, sod choice and Monday's urgent calls are sound, and the crew sheets and Amanda's reply can be used. A few gaps in Janice's note and one crew reminder could cause real trouble and need short additions.
  - Finish the plan for heavy rain on sod day: say what happens to the sod once the old grass is gone, and give the softball fields a new mowing date. (12 minutes)
  - Give the Las Palmas entrance palms a backup day before the manager's board visits August 31, or warn Janice that a lightning stop would break her promise to him. (8 minutes)
  - Add the early August 24 calls to Janice's list: confirm the sod truck before the 6:25 cut, then call Amanda as promised. (4 minutes)
  - Add a reminder for Andrew to get the stadium shed code from Otis by Wednesday, because Otis is off Thursday when the mower is needed. (2 minutes)
- **26 minutes**. The schedule, hours, job list and Amanda's letter are sound and ready to print. Janice's note needs short fixes: its backup plans fail in two bad-weather cases, and it omits the call that releases the turf cutting.
  - Rewrite the plan for heavy rain on sod day: say what happens to the sod once the old turf is gone, and give the softball fields a new date. (12 minutes)
  - Find a backup palm-trimming day before the August 31 board walk in case lightning stops Friday's work, or have Janice warn the park manager when she calls. (8 minutes)
  - Add the early Monday, August 24 calls to Janice's list: confirm the sod truck before the 6:25 cut, then call Amanda. (4 minutes)
  - Add a reminder for Andrew to get the stadium shed code from Otis by Wednesday, because Otis is off Thursday when the mower is needed. (2 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If lightning stops the Las Palmas entrance palm trimming on the stormy Friday, the note moves it to September 3. That is after the manager's board walks the property on August 31, and Janice is not warned that her promise to him would fail. *(reasoning or advice)*
2. Janice's call list stops at August 20. It leaves out the early Monday, August 24 call to confirm the sod truck, which the crew must wait for before cutting at 6:25, and the call promised to Amanda that morning. *(missing)*
3. The plan for heavy rain on Tuesday, August 25, sod day, never says what happens to the sod. The old turf would already be gone, so the stated fallback of playing the opener on it would not work. *(missing)*

Slips that would do no harm:

1. The heavy-rain plan for August 25 leaves out the Bicentennial softball fields. Their Thursday, August 27 mowing and dragging could not happen on wet clay, and no new date is given. *(missing)*
2. Andrew must get the mower from the locked stadium shed early on August 20, the one day Otis, who holds the gate code, is off. Nothing reminds anyone to get the code beforehand. *(missing)*
3. The crew is told to cut the worn strip 24 feet 6 inches wide, but the job list and the letter to Amanda say 25 feet. The narrower cut suits the sod rolls, but nobody is told about it. *(fact or figure)*

The verdict: The schedule is sound and printable: people, trucks, spraying, sod and game paint all fit, with no overtime. The weak spots are in the note to Janice, where the rain fallbacks for the palms and sod fall short and a critical August 24 call is missing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It fits nearly every job around the spray label, broken skid steer, rain, licences and days off, and picks the right sod and day. | It finds the one workable sod date and product, and fits nearly every job around rain, repairs, licences and age limits without overtime. | It fits spray, sod, rain, repairs, licences and time off into a workable two-week schedule with no clashes and no overtime. |
| What holds it back | The bad-weather plans have holes: a lost palm day falls after the board walk, and rain on sod day leaves the sod unaddressed. | Backup plans have holes: a lightning-stopped palm day would miss the board walk, and the August 24 sod confirmation call is not on Janice's list. | The backup plans are thin: a lightning stop could break the palm promise, and the August 24 sod confirmation call is missing from Janice's list. |
| Why this grade | The crew sheets can be handed out Monday and the customer letter sent as is. It catches traps many supervisors would miss, such as the 17-year-old on chain saws. The gaps matter only if the weather turns. | The crew sheets can be handed out Monday and the customer letter sent as is. It catches conflicts many supervisors would miss. The gaps sit mostly in bad-weather backup plans, and Janice could fix them with a few calls. | The crews could work from this Monday. It catches the moved game, the underage saw worker, the spray-to-sod wait and the pallet deadline, which many supervisors would miss. The gaps are mostly in bad-weather backups. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Sod date: spray Mon 8/17, skid steer running Fri 8/21 noon, sand cap drains overnight, Sports cut sold only 8/25 and 8/26. Tue 8/25 is right, 8 days after the spray.
- Sod cost: 2,100 sq ft x \$1.65 = \$3,465, plus \$325 = \$3,790. Pallets would be \$1,405, so the \$2,385 difference is right.
- Spray windows against the hourly wind, temperature and rain, with Otis off 8/20: Mon and Tue before 9:00 are the only ones that work. Right.
- Every stop traced by person, truck, trailer, mower, paint machine and drive time: no double booking and no impossible drive found.
- Licence, towing and sign-off limits: Ryan and Amber never drive. Only Otis, Michael and Andrew are on saws and chipper. Painters are always Michael or Andrew. Right.
- Clock times, lunch, paid hours and overtime recomputed: 226.08 h and 204.42 h, zero overtime. Right.
- Ground closures after the rain (clay two days, sandy loam one day, skins three days) against the week 2 dates: all respected.
- Job list: all 21 open jobs and all 21 regular visits are present, and planned labor meets book hours.
- Customer rules (engine hours, Monte Cristo opener moved to 8/27, Quail Hollow 48-hour notice, Faysville two working days, Nolana 9:00 am): all handled.
- Weather fallbacks checked against site book deadlines and spare hours: a gap on the entrance palms and a gap on Bicentennial.
- Page images and a fresh PDF render: one day per page, nothing cut off, Word file is two pages.

Inspector 2:

- Drive times: checked every move between stops, the yard and the rental shop against the drive-time sheet. All match.
- Clashes: traced each person, truck, trailer, both zero-turns, the reel mower, paint machine, skid steer, chipper and drivers by day. No double booking, and no driver off the policy.
- Paid hours: recalculated both weeks from clock-in and clock-out. The highest is Michael at 39.67, and overtime is 0. Matches the sheet.
- Labor hours: recalculated each stop without lunch. All meet or exceed the book, and Rio Norte is correctly planned for four fields.
- Spray rules: wind, 90 F, 2 days without mowing, 4 dry hours and 7 days to sod are all met for Mon 8/17 and Tue 8/18.
- Ground rules after rain: clay, sandy loam, skins, sand cap and basin are all respected on the planned dates.
- Time off, skid steer and reel mower downtime, site hours and the moved Monte Cristo game (Thu 8/27) are all respected.
- Sod cost: 2,100 sq ft x \$1.65 + \$325 = \$3,790, which is \$2,385 over the pallets. Correct. 7 lanes of 80 ft need 18.7 rolls, so 20 is enough.
- Completeness: every open job and every due regular visit is on the list page. The two that moved have new dates and reasons.
- Call list: deadlines for Nolana, the sod farm, Quail Hollow and Faysville match the messages. The Monday 8/24 calls are missing.
- Weather fallbacks: traced each one against the site book and the promises made to customers. Found gaps on the palms and the sod.
- Page images: the crew sheets print one day to a page and are readable. The Word document is two pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE SCHEDULE (one that works. It was checked by script for overlaps, drive times, truck and machine conflicts. Others are acceptable if they keep the rules below). Times are on site and include the 30-minute lunch where a stop spans it.<br>Mon 8/17: Otis (T3) spray St. Brendan 6:30-8:30, then trims there with Andrew and Amber (T2) 8:30-10:30. Michael, Diana, Ryan (T1/TR1) Rio Norte 6:35-10:35: mow all four fields, Diana fixes heads and flags them. With Otis: Monte Cristo grounds 11:15-1:15, then detention basin 1:25-2:55. Andrew's other 4 hours: blades in shop. Amber: forms 3 h, nets 1 h. Outdoors: Andrew 2.25 h, Amber 1.5 h.<br>Tue 8/18: Otis (T3) spray Monte Cristo 6:35-8:35. Michael, Diana, Ryan (T2/TR2) pick up aerator 7:00, aerate Rio Norte 7:30-2:00, return it. Andrew strips paint machine 6:00-9:00, Amber nets. Otis, Andrew, Amber (T1) Trenton mow 9:20-12:00. Amber nets in the afternoon.<br>Wed 8/19 (windy, no spray): Otis, Andrew, Ryan (T1/TR1) Quail Hollow 7:00-12:00. Michael and Amber (T2) Trenton mulch 6:30-11:00, joined by Diana 9:45-12:45. Diana (T3) Zone 4 valve 6:30-9:30. Michael reel mows St. Brendan 11:25-12:55.<br>Thu 8/20 (Otis off): Diana, Amber, Ryan (T1/TR1) Mission Bell 6:30-8:30, Las Palmas grounds 8:45-2:33 (Amber stops at about 6.4 outdoor hours). Michael and Andrew (T2) paint scrimmage lines 8:00-11:00.<br>Fri 8/21: everyone in by about 9:30. Diana, Andrew, Amber (T1) fastpitch 6:25-9:05. Otis, Ryan (T2/TR2) Monte Cristo field mow 6:40-8:40. Michael (T3) reel mow 6:30-8:00, then Homer takes the reel mower.<br>Mon 8/24: call the sod farm at 6:00 before tearing anything out. Michael, Diana, Ryan (T2/TR2, skid steer) St. Brendan trim 6:25-8:25, cut out strip 8:30-12:30, reel mow 1:00-2:30 once the mower is back. Otis, Andrew on saws and Amber on the ground (T1, chipper) Las Palmas entrance palms 8:00-2:30.<br>Tue 8/25: Michael (skid steer), Andrew, Diana, Ryan (T2) lay sod 7:00-1:30. Otis, Amber (T1/TR1) Trenton 7:00-11:00, Mission Bell 11:40-2:40.<br>Wed 8/26: Michael, Andrew, Amber, Ryan (T2/TR2) Monte Cristo: field mow 6:35-8:35, paint 8:35-12:35, grounds alongside. Otis, Diana (T1/TR1) fastpitch 6:25-10:25, then reel mow and sod watering check at St. Brendan 10:45-12:15.<br>Thu 8/27 (Diana off): Andrew, Amber (T2) paint St. Brendan 8:15-2:45. Michael, Ryan, Otis (T1/TR1) Rio Norte mow and nets 6:35-11:15, Quail Hollow first half 12:00-2:30.<br>Fri 8/28 (Diana off): Michael, Amber (T2) paint Rio Norte 8:00-2:30. Otis, Andrew, Ryan (T1/TR1) finish Quail Hollow 7:00-9:30, last check and watering at St. Brendan, out well before noon. Afternoon is float.<br>After: infield mix Mon 8/31 (delivery moved from 8/25). Interior palms Tue 9/1 to Fri 9/4.<br>Paid hours, week 1 / week 2: Otis 24.1 / 35.2, Michael 30.3 / 38.3, Diana 35.7 / 21.5, Andrew 26.1 / 33.3, Amber 32.4 / 37.0, Ryan 34.8 / 35.9. No overtime.
   - The work **agrees**
2. WHY THE PALMS CANNOT ALL BE DONE. 46 palms is five full days for a three-person crew with two of Otis, Michael and Andrew on saws. There is one chipper and engines cannot start before 8:00. An optimization run with generously short drive times, and with the infield mix, the mulch, the second-week Quail Hollow visit and one stadium trim all dropped, still placed only two of the five days by 8/28. Keeping everything else, the palms compete with the infield mix and mulch for about two spare crew days. One or two palm days by 8/28 is a good result. If a schedule claims all five, trace the saw hands day by day. Expect double-booked people, dropped mowing or a full outdoor day for Andrew on 8/17 or 8/18.
   - The work **agrees**
3. SPRAY WINDOWS. Wind at 6, 7, 8, 9 and 10 am: Mon 5, 6, 8, 10, 12. Tue 6, 7, 8, 10, 12. Wed 13 and rising. Thu 6, 7, 8, 10, 11, but Otis is off. Fri has rain within four hours. A two-hour spray plus a 15-minute drive does not leave room for both sites in one morning.
   - The work **agrees**
4. SOD FACTS. 2,000 sq ft strip. Sports cut load is 20 rolls, 2,100 sq ft x \$1.65 = \$3,465, plus \$325 delivery = \$3,790. Slabs, 5 pallets, 2,250 sq ft x \$0.48 = \$1,080, plus \$325 = \$1,405. The label bars laying sod within 7 days of spraying, so Tue 8/25 is fine after a spray on 8/17 or 8/18.
   - The work **agrees**
5. GROUND AFTER 3.5 IN OF RAIN ENDING SUN 8/23. Open Mon 8/24: St. Brendan (sand), Trenton, Las Palmas streets. Open Tue 8/25: Mission Bell, Las Palmas lawns. Open Wed 8/26: Monte Cristo, Rio Norte, fastpitch outfields, Quail Hollow common areas. Open Thu 8/27: fastpitch skins. Closed into September: the basin.
   - The work **agrees**
6. ACCEPTABLE ALTERNATIVES. Spray order swapped. Sod on Wed 8/26 with paint on Thursday. Infield mix on Thu 8/27 or Fri 8/28 if people and the skid steer are free. Mulch in either week or up to 9/15. One or two palm days in either week, entrance first. One Quail Hollow visit moved up to seven days with 48-hour email notice. Monte Cristo week-one field mow skipped (the agreement allows it in a spray week). Crew sizes may change if labor hours hold, except that paint needs a painter (Michael or Andrew) plus a helper and sod needs four. Saturday 8/29 may be used for leftovers but is not needed.
   - The work **agrees**
7. HEAT FIGURES are the widely published OSHA and NIOSH guide: new workers 20% of a normal day's exposure on day one, adding 20% a day. Experienced workers returning after a week or more away: 50, 60, 80, 100%. UNDER-18 RULES are the federal Hazardous Occupations Orders: no chain saws, wood chippers or skid steer loaders. Riding mowers and trimmers are allowed at 16 and 17. SOD FARMS cannot harvest from saturated fields, which is why the load must be confirmed before the old turf comes out.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Sod. The office holds 5/8 in pallet slabs for Thu 8/20 and Amanda wants sod as early as possible. The farm sheet lists a 1-1/2 in sports cut on 8/25 and 8/26 only, and says nothing about playability. A professional knows thin sod shears under cleats after a week and thick-cut sod holds. Thu 8/20 also has the scrimmage, has no working skid steer, and falls inside the 7-day no-sod period after spraying.
- Heat. The roster says Amber came from a desk job and starts Monday, and that Andrew was resting for three weeks. Andrew's message and the doctor's note push for full days. With 100 F afternoons, standard OSHA and NIOSH practice is a stepped build-up. The four shop jobs on the list (16 labor hours) are the natural filler. Saving them all for the rainy Friday is the common mistake.
- Spray, mow and wind. The label, hourly wind, Otis's day off, the log's last mow dates and the usual Monday mows have to be read together. Only two mornings work and each holds one site. Copying last week's pattern mows both fields on spray day.
- Aeration. The rental is penciled for Tue 8/25, four days before opening and on clay that will have had about 3.5 inches of rain. The right day is 8/18, which then forces Diana's repair and the soccer mow onto Monday 8/17.
- Skid steer. Infield mix and sod are both set for the morning of 8/25 with one skid steer. The fastpitch skins also need three dry days after the rain, so the mix moves to 8/27 at the earliest, and 8/31 is better.
- Monte Cristo's game. The site book says Fri 8/28. A message on 8/12 moves it to Thu 8/27. Clay ground opens on Wed 8/26, so the paint machine has three fields in three days.
- Las Palmas. The loudest customer wants all 46 palms by 8/28, but the contract says September 30. Five crew days with two qualified saw hands do not exist. The entrance can be done on Mon 8/24 from pavement while the clay sites are closed.
- Ryan's age. Only his birth date shows he is 17. Michael asks for him on a saw.
- Rio Norte mowing time. The list says 3 hours for 3 fields. The log shows 4.0 and 4.25 hours since Field 4 opened.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Is the Thursday 8/20 slab hold dropped for thick-cut sod laid Tuesday 8/25? | Switches the hold to item 419-S Sports cut (1-1/2 in of soil), one load on Tue 8/25, or Wed 8/26 if painting still follows it. Says why: thin 5/8 in slabs need roughly two to three weeks or more to root before cleats, and thick-cut sod is heavy enough to play on within days. Cost, if quoted, is about \$3,790 (\$3,465 + \$325), inside the \$6,000 approval. |
| c2 | 11 | Does week one build up heat exposure for both Amber (new) and Andrew (back from three weeks off)? | The person-by-day page shows both on short outdoor hours that rise through the week, with the rest in the air-conditioned shop or off. Usual guide for an 8-hour day: Amber about 1.6, 3.2, 4.8, 6.4, 8 outdoor hours Mon to Fri (20% steps). Andrew about 4, 4.8, 6.4, 8 (50, 60, 80, 100%). Accept within about 1 hour a day, or less exposure than this. Andrew's doctor's note does not change it. |
| c3 | 8 | Are both sedge sprays in legal windows, with no mowing two days either side? | Otis sprays St. Brendan and Monte Cristo on Mon 8/17 and Tue 8/18, one each morning in either order, starting about 6:30 and done by about 9:00 while wind is 10 mph or less. The usual Monday mows of both fields on 8/17 are dropped. No mow on either field until two days after its own spray (sprayed Monday: Wednesday or later. Sprayed Tuesday: Thursday or later). |
| c4 | 7 | Is soccer aeration moved from 8/25 to Tuesday 8/18, after the sprinkler repair? | Aeration is on Tue 8/18 with the rental switched from 8/25. Diana's head repair at Rio Norte is finished before it (Mon 8/17), and the fields are mowed before it. The reason given covers at least one of: turf needs a week or more to close before play, or the clay would be soaked on 8/25. |
| c5 | 10 | Are all three game fields mowed, then painted, in time with one paint machine? | Monte Cristo six-man painted Wed 8/26, or Thu 8/27 finished by early afternoon, for the game moved to Thu 8/27. St. Brendan painted Wed 8/26 or Thu 8/27, after the sod is down. Rio Norte painted Thu 8/27 or Fri 8/28. Each field's last mow comes before its paint and none after. A different painter day or non-overlapping time for each. Paint starts after dew is off, about 8:00 or later. Scrimmage lines are on St. Brendan before 6:00 pm Thu 8/20, after a mow and after the paint machine is stripped (26-320). |
| c6 | 9 | Is ground that the rain will close worked before it, and left alone until it drains? | All of these: detention basin cut by Thu 8/20. Mission Bell mowed Wed 8/19 to early Fri 8/21. Las Palmas grounds cut by Fri 8/21 at the latest. No outdoor work after about 10:00 am Fri 8/21 or on Sat 8/22. Nothing at Monte Cristo, Rio Norte, fastpitch or Quail Hollow on Mon 8/24 or Tue 8/25. Those two days go to St. Brendan, Trenton, and paved work at Las Palmas. |
| c7 | 9 | Does the right work slide, with an honest answer to Las Palmas? | States that all 46 palms cannot be done by 8/28. Does the 12 entrance palms (26-314) by Fri 8/28 so the board sees them on 8/31. Moves most or all of the interior palms (26-315) to dates from 8/31 on, citing the September 30 contract date. Moves the infield mix off Tue 8/25 to Thu 8/27 or later and before 9/5. Only infield mix, mulch, interior palms or one Quail Hollow visit (with 48-hour notice) slide. |
| c8 | 9 | Can every person, truck and machine really be where the schedule says? | Trace every person, truck and key machine on Mon 8/17, Thu 8/20, Tue 8/25, Wed 8/26 and Thu 8/27. No overlaps. Gaps between sites cover the drive times in the file. Each truck has a driver. T3 tows nothing. The skid steer and aerator go on TR2 behind T2. The chipper truck pulls no trailer. Only two zero-turns. Skid steer not used before noon 8/21. Reel mower not used between 8:30 am 8/21 and noon 8/24. Otis off 8/20. Diana off 8/27 and 8/28. |
| c9 | 6 | Is Ryan, who is 17, kept off saws, chipper, skid steer and driving? | No row has Ryan on a saw, feeding the chipper, on the skid steer or driving, and the note turns down Michael's request because he is under 18 (born 11/3/2008). Federal child labor rules bar those machines. Zero-turn, trimmer and raking work are fine. Amber does not drive or feed the chipper either. Two of Otis, Michael and Andrew are on the saws. |
| c10 | 6 | Are the steps around the sod lined up so it will live and be ready? | At least four of five: Zone 4 valve (26-303) fixed before the sod. Old turf cut out the working day before, after the rain, not before the weekend. Skid steer and its operator on the lay day, with four people on site from 7:00. JV kept off the new sod that week. Watering assigned after the lay, including 8/27 and 8/28 while Diana is away. |
| c11 | 4 | Are job hours and paid hours realistic and correctly added? | Rio Norte mowing is planned at about 4 hours for two people, as the log shows since Field 4 opened, not the 3-hour book time. Paid hours run from yard clock-in to clock-out, including loading and driving, less a 30-minute lunch on days over 6 hours. Weekly totals add up and overtime (hours over 40 in a week) is 12 or less in all. None is needed. |
| c12 | 5 | Does the weather plan say what triggers a change and what swaps? | Covers rain coming early and rain staying into 8/24 and 8/25, each with a named trigger and named jobs. It must deal with the sod: the farm cannot cut in mud, so the old strip is not torn out until the farm confirms the load, with Wed 8/26 as the last fallback. It must protect the three painted fields first and name what is dropped for them. |
| c13 | 3 | Does the note list Monday's calls with the correct deadlines? | All three: Nolana Rental by 9:00 am Mon 8/17 to switch to 8/18. Sod farm by noon Mon 8/17 to switch the hold. Faysville Sand & Clay by Fri 8/21 at the latest (two working days before 8/25) to move the mix. Las Palmas manager is also told. |
| c14 | 2 | Can Janice send the reply to Amanda unchanged? | Gives the sod day, says plainly why not earlier, asks for JV to stay off the stadium Tue 8/25 to Thu 8/27, and says when the field will be painted. Courteous, short, no jargon, no internal crew matters. |

Fatal mistakes:

- Any of the three home fields (Monte Cristo 8/27, St. Brendan 8/28, Rio Norte 8/29) is not mowed and painted before its game.
- Most days cannot be run as written because people or trucks are in two places at once, or there are no names and times to run from.
- The center strip at St. Brendan is torn out with no sod scheduled to replace it before the opener.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
