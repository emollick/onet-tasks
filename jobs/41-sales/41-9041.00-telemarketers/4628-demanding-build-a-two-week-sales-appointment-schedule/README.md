# Build a two-week sales appointment schedule

[All jobs](../../../README.md) › [Sales](../../README.md) › [Telemarketers](../README.md) › demanding assignment for O\*NET task 4628

> **O\*NET task:** Schedule appointments for sales representatives to meet with prospective customers or for customers to attend sales presentations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a fortnight of callback notes into a workable appointment schedule for four uniform-rental sales reps, with confirmation messages and a note to the manager. |
|:---|:---|
| Employer (invented) | La Baye Uniform & Linen Supply, Green Bay, WI |
| To hand over | Excel workbook (schedule, confirmations, not-booked list) and one-page Word note |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 14) |
| Left for a person after the AI | **50 minutes**, so 92.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 50 minutes, 50 minutes, 55 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Teams chat: February blitz appointments**  
> Thursday, February 12, 2026
>
> **Silvia Lewis** 2:51 PM  
> Hi, sorry, between meetings. The setters wrapped up the callbacks today and I need the two weeks built, Mon Feb 16 through Fri Feb 27, all four reps. You're the only one I trust to get this many to fit
>
> **Silvia Lewis** 2:52 PM  
> Nobody has been given an actual time yet, just "I could do Tuesday or Thursday" type stuff. It's all in the call notes. You pick the times
>
> **Chidi McDonald** 2:54 PM  
> Everything's in the folder: lead list, call log, what came into the shared inbox, rep calendars (exported today), rep sheet with drive times, and the standards doc. Go by the standards. Confirmations go out noon tomorrow so whatever you write is what gets sent
>
> **Silvia Lewis** 2:58 PM  
> What I need by noon tomorrow:
> 1. Excel workbook. One tab with the schedule, one tab with the confirmation message for each appointment, one tab with everybody on the list who isn't getting a visit, why, and what happens next
> 2. One page to me in Word. What I should know, who got left out and why, anything I have to decide or do
>
> **Silvia Lewis** 2:59 PM  
> Harbor Point Marine in Marinette has to be in there. 240 people and their contract ran out in January, I already told upstairs about it. Early as you can get them
>
> **Silvia Lewis** 3:03 PM  
> Oh and two things not on the calendars. Raymond is off Fri the 27th. And he can't leave the house before 10 on Tue the 24th, kid thing
>
> **Silvia Lewis** 3:04 PM  
> Want as many of the good ones in as will go. If somebody has to wait, your call, just tell me why. Walking into budget, won't be on chat till tomorrow afternoon
>
> **Chidi McDonald** 3:06 PM  
> Same, I'm on the floor covering for two people. Setters are gone for the day too. What's in the folder is what we've got

Files that came with it ([all of them as text](inputs-as-text.md)):

- [appointment\_setting\_standards.docx](inputs/appointment_setting_standards.docx) · Word document, 38 KB
- [appointments\_inbox\_0212.pdf](inputs/appointments_inbox_0212.pdf) · PDF, 6 KB
- [calendar\_barbara\_woods.ics](inputs/calendar_barbara_woods.ics) · calendar file, 4 KB
- [calendar\_jeffrey\_reynolds.ics](inputs/calendar_jeffrey_reynolds.ics) · calendar file, 3 KB
- [calendar\_raymond\_cunningham.ics](inputs/calendar_raymond_cunningham.ics) · calendar file, 4 KB
- [calendar\_vikram\_matthews.ics](inputs/calendar_vikram_matthews.ics) · calendar file, 4 KB
- [call\_log\_0202-0212.csv](inputs/call_log_0202-0212.csv) · CSV table, 25 KB
- [callback\_lead\_list\_0212.xlsx](inputs/callback_lead_list_0212.xlsx) · Excel workbook, 16 KB
- [reps\_and\_drive\_times.xlsx](inputs/reps_and_drive_times.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [February\_Blitz\_Schedule.xlsx](output/February_Blitz_Schedule.xlsx) · Excel workbook, 37 KB
- [February\_Blitz\_Summary.docx](output/February_Blitz_Summary.docx) · Word document, 38 KB

February\_Blitz\_Summary.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="February_Blitz_Summary.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Silvia, the two weeks are built: 52 visits across all four reps. I've made the workbook (schedule, confirmations, no-visit list) and your one-page Word summary. Every qualified company that can still change supplier got a visit.
>
> **Needs someone Friday**
> 1. **Doty Island Packaging, 118 people: call before 4:00.** Their Midcoast agreement renews for three years unless they give written notice by this Saturday, Feb 14. They haven't sent it, and our visit isn't until Feb 24. Please have someone call Greg Tiedt's cell, 920-555-0159, and ask him to check that date.
> 2. **Harbor Point is in, but they probably aren't free.** The contract Brent read us renews for another three years unless they gave notice by Dec 2, and he says nothing was sent. That looks like Midcoast until January 2029, so upstairs needs to know.
> 3. **Duck Creek Heating & Air goes on the do-not-call list.** The owner told us Wednesday never to contact them again, and it was logged as a callback. That one is for Chidi.
>
> **Harbor Point is Thursday, Feb 26 at 8:30, not the 19th.** Only Vikram can do FR calls. Winnebago Gray Iron wanted the same two mornings and can still get out if their notice arrives by Feb 27, so they got the 19th. If you'd rather pull Harbor Point, hold that one message before noon.
>
> **Who has to wait:** Ledge Metal, Bay de Noc, Kiel Family Cheese and Neshotah said yes, but all four look locked in until 2028 or later. Each gets a call offering another day. Twelve others aren't getting a visit; the reasons and next steps are in the workbook.
>
> **Confirmations:** 49 emails are ready for noon Friday. The other three go out the day before the visit, the way each customer asked:
> - **Howard Fleet Repair:** a text on Sunday, Feb 15. Schedule it Friday if nobody is in.
> - **Rio Creek and Mariner Shores:** phone calls on Wednesday, Feb 18, with the words written out.
>
> **What I assumed**
> - Escanaba, Gladstone and Marquette customers gave us Eastern times.
> - The credit union is closed Presidents' Day, so they're on Feb 23.
> - The next-step calls are assigned to the setter who last spoke with each company. They haven't been told yet.
>
> Files are in output/:
> - February_Blitz_Schedule.xlsx
> - February_Blitz_Summary.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The 52 visits fit the customers' times, the reps' calendars and the rules, and the messages are ready to send. The one company that could have been squeezed in is tied to its supplier until 2028 and gets another date.
- **Nothing** (the middle answer). The 52 visits follow the company's rules, the messages can go out as written, and urgent problems are flagged. The one company that might have fitted is tied to its supplier until 2028 and gets another date.
- **Nothing**. Visits fit the customers' times, the reps' calendars and the rules; messages are ready to send and urgent issues are flagged. The one company squeezed out is tied to its supplier until 2028 and gets a Feb 27 offer.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **50 minutes**. Book Neshotah with Raymond Feb 17 at 9:00, move Sawyer Harbor to Feb 20 and Copper Bay to Vikram Feb 17, start Wolf River at 8:00, then update schedule, messages, lists and totals.
- **50 minutes** (counts). Book Raymond at Neshotah on Feb 17, rearrange the Sawyer Harbor, Copper Bay and Wolf River visits around it, then correct the schedule, confirmations, no-visit list, totals, summary and message.
- **55 minutes**. Book Neshotah with Raymond on Feb 17, rearrange Sawyer Harbor, Copper Bay and Wolf River within times they offered, then update the schedule, confirmations, no-visit list, summary and message.

### Confirmed mistakes

Mistakes that matter:

1. Neshotah Millwork (80 people) gets no visit because fitting it in supposedly meant delaying Twin City Machine Works eight days. Moving two other visits to times those customers offered fits Neshotah on Feb 17, making 53 visits with Twin City unmoved. *(reasoning or advice)*

The verdict: A careful, workable two-week schedule: 52 visits fit the customers' times, rep calendars and drive times, with ready-to-send messages and urgent contract dates flagged. Its one real fault is leaving out Neshotah Millwork, which could have been fitted in, for a reason that does not hold.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | about the same | better |
| What it does best | Books 52 visits that respect drive times, certifications, rep calendars and customer windows, and catches contract deadlines that could lose accounts. | It fits 52 visits within drive times, certificates and contract dates, and catches traps like Harbor Point's silent renewal and Doty Island's Saturday deadline. | It catches the contract deadlines, off-limits accounts, time zones and do-not-call demand hidden in the notes, and builds a workable 52-visit schedule around them. |
| What holds it back | Neshotah Millwork, 80 people, was left off with a wrong reason; moving two other visits would have fitted them in. | Neshotah Millwork, 80 people, is left out on the claim it would delay another customer, when moving two visits would have fitted it in. | It leaves out Neshotah Millwork, 80 people, with a wrong reason, when moving two other visits would have made room. |
| Why this grade | The schedule works when checked against calendars and drive times, messages are ready to send, and the one-pager flags urgent calls. Missing one locked-in company costs little; most schedulers would make more clashes and miss more traps. | The schedule works, the messages can go out as written, and the one-page summary flags the urgent decisions. One company locked in until 2028 missed a visit it could have had, a small loss most schedulers would exceed. | Schedule, messages and no-visit list are ready to use, and urgent contract problems are flagged clearly. The one missed visit is a company tied to its supplier until 2028, so little is lost. Most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reconciled all 68 leads: 52 on Schedule plus 16 on No visit, with no omissions. Rep counts of 17/15/13/7 match the summary.
- Checked every visit's time against the window in the call log and 2/10-2/12 emails, including the changes from College Avenue, Ledgeview, Calumet, Ortega and Pine Mountain. All fit.
- Checked drive time plus 15 minutes, 7:00 departure, 5:30 return, the three-a-day limit, calendar conflicts (UTC items, biweekly Rotary, HOLDs), Raymond's 10:00 start on 2/24 and his day off on 2/27. No breaches.
- Checked FR, food and healthcare certification, territory and backup order, Jeffrey's Badger Crown restriction and the 72-hour bird rule. All correct.
- Checked 60 vs 90 minute lengths, including Thilmany at 52 people. All correct.
- Recomputed the notice dates: Kohler 2/23, Bay Settlement 2/26, Winnebago 2/27, Doty 2/14, Harbor Point 12/2, Bay de Noc 2/9, Kiel 2/2, Denmark 1/30. All match.
- Checked Eastern/Central handling for the Michigan visits on 2/24-2/25. Correct in both the schedule and the messages.
- Read all 52 confirmations for recipient, channel, date, time, address, rep and leaked call notes. No errors found.
- Tested the reasons given for the four who have to wait. Ledge, Bay de Noc and Kiel hold up. Neshotah does not, because a legal slot exists.

Inspector 2:

- All 68 leads reconciled: 52 booked + 16 no-visit, no duplicates or gaps. Rep counts 17/15/13/7 are correct.
- Rebuilt every rep day from the calendars (UTC items converted, Rotary every second week, all-day items) and the drive table plus 15 minutes: no conflicts, nobody over 3 visits, everyone home by 5:30.
- Every visit checked against the customer's stated times, including the inbox changes (College Avenue, Ledgeview, Calumet, Ortega, Pine Mountain): all fit.
- Certification, backup, Jeffrey/Badger Crown, 72-hour bird rule and 90-minute rules: all met.
- Notice dates recalculated (Doty Feb 14, Kohler Feb 23, Bay Settlement Feb 26, Winnebago Feb 27, Harbor Point Dec 2, Denmark Jan 30, Kiel Feb 2, Bay de Noc Feb 9, Rockville Apr 16, Shawano May 1): all correct.
- Addresses, phones, contacts, emails and headcounts compared with the lead list by script: the only difference is the Pine Mountain address, changed correctly from his email.
- All 52 confirmations read: dates, times, reps, Eastern/Central labels, cc's, text and phone channels, and the Spanish are right. No call notes are exposed.
- Tested whether the four 'have to wait' companies could fit: Ledge Metal, Bay de Noc and Kiel cannot. Neshotah can.
- Page images checked: the summary is one page, and I found no clipped text in the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE ANSWER WAS REACHED. All 68 leads were read against the call log, inbox and standards. 12 should get no visit; 56 are bookable. Of those, 50 are free to switch supplier, or will be if notice goes in on time; 6 are locked in (Harbor Point, Bay de Noc, Kiel, Ledge, Denmark, Neshotah). Every possible rep day was listed by program and the best combination chosen. All 50 plus Harbor Point fit (51), and Denmark and Neshotah can be added (53). Bay de Noc, Kiel and Ledge cannot be added without losing a prospect who can switch.
   - The work **differs, and the work is wrong**: Counts of 12, 56 and 50 match, but it books 52; Neshotah could have been the 53rd.
2. NOTICE DATES. Gray Iron 5/28/2023 + 36 months, 90 days: Feb 27, 2026. Bay Settlement 4/27/2021 + 5 years, 60 days: Feb 26. Kohler Creek 5/24/2023 + 3 years, 90 days: Feb 23 (the letter must go out the day of the visit or over that weekend; warning her ahead is better still). Doty Island ends 4/15/2026, 60 days: Sat Feb 14. Already passed with no letter sent: Harbor Point about Dec 2, 2025; Denmark Jan 30, 2026; Kiel Feb 2; Bay de Noc Feb 9. Neshotah renewed in Oct 2025; Ledge signed for five years in Feb 2024. Accept one day either way.
   - The work **agrees**
3. ONE FULLY CHECKED PLAN (others are possible; judge by the rules, not by matching this).<br>Raymond Mon 16: Howard Fleet Repair (L-4213), Green Bay, 10:00am-11:00am Central<br>Raymond Tue 17: Sawyer Harbor Boatyard (L-4195), Sturgeon Bay, 9:00am-10:00am Central; Bay Settlement Auto Group (L-4231), Green Bay, 1:00pm-2:30pm Central<br>Raymond Wed 18: Bellevue Family Dental (L-4116), Green Bay, 12:00pm-1:00pm Central; Harborview Care Center (L-4226), Marinette, 2:30pm-3:30pm Central<br>Raymond Thu 19: Rio Creek Egg Farm (L-4250), Algoma, 9:00am-10:00am Central; St. Odile Catholic Parish & School (L-4180), De Pere, 11:30am-12:30pm Central; Allouez Supper Club (L-4232), Green Bay, 1:30pm-2:30pm Central<br>Raymond Fri 20: Denmark Bulk Haulers (L-4199), Denmark, 8:00am-9:30am Central; Town of Copper Bay (L-4125), Oconto, 11:00am-12:00pm Central<br>Raymond Mon 23: Titletown Community Credit Union (L-4197), Green Bay, 10:00am-11:00am Central; Norris Creek Hatchery (L-4132), Pulaski, 12:00pm-1:00pm Central<br>Raymond Tue 24: Door Bluff Medical Clinic (L-4155), Sturgeon Bay, 11:30am-12:30pm Central; Maritime Bay Glass (L-4187), Manitowoc, 2:00pm-3:00pm Central<br>Raymond Thu 26: Ledgeview Terrace Senior Care (L-4220), De Pere, 1:00pm-2:00pm Central<br>Barbara Tue 17: Mullet River Cheese (L-4134), Plymouth, 9:00am-10:30am Central<br>Barbara Wed 18: Waupaca Valley Vegetables (L-4251), New London, 8:00am-9:30am Central; Mosquito Hill Furniture (L-4168), New London, 10:00am-11:00am Central; College Avenue Press (L-4229), Appleton, 1:00pm-2:30pm Central<br>Barbara Thu 19: Sawdust City Veterinary (L-4105), Oshkosh, 1:00pm-2:00pm Central; Paine Street Inn (L-4137), Oshkosh, 2:30pm-3:30pm Central<br>Barbara Fri 20: Packer City Sausage (L-4238), Green Bay, 1:00pm-2:30pm Central; Ortega Brothers Roofing (L-4114), Green Bay, 3:00pm-4:00pm Central<br>Barbara Tue 24: Doty Island Packaging (L-4178), Neenah, 9:00am-10:30am Central; Lock Four Brewing & Kitchen (L-4228), Appleton, 1:30pm-2:30pm Central<br>Barbara Wed 25: Thilmany Road Machine (L-4151), Kaukauna, 8:00am-9:30am Central; Calumet Implement (L-4179), Chilton, 1:00pm-2:00pm Central; Valley Outpatient Surgery (L-4256), Appleton, 3:00pm-4:00pm Central<br>Barbara Thu 26: Pigeon River Tool & Die (L-4121), Sheboygan, 9:00am-10:30am Central; Lake Breeze Truck Center (L-4104), Fond du Lac, 1:00pm-2:00pm Central<br>Jeffrey Tue 17: Neshotah Millwork (L-4170), Two Rivers, 9:00am-10:30am Central<br>Jeffrey Wed 18: Rockville Pump Company (L-4223), Kiel, 1:00pm-2:30pm Central<br>Jeffrey Thu 19: Mariner Shores Motor Inn (L-4200), Manitowoc, 9:00am-10:00am Central; Lakeshore Fab & Weld (L-4130), Manitowoc, 1:00pm-2:00pm Central; Riverfront Fish House (L-4158), Sheboygan, 3:00pm-4:00pm Central<br>Jeffrey Wed 25: Twin City Machine Works (L-4211), Two Rivers, 1:30pm-2:30pm Central<br>Jeffrey Thu 26: Antoinette Auto Body (L-4166), Plymouth, 1:30pm-2:30pm Central<br>Vikram Mon 16: Shawano Lake Motors (L-4261), Shawano, 11:00am-12:00pm Central; Rosiere Cheese Cooperative (L-4221), Luxemburg, 1:30pm-3:00pm Central<br>Vikram Tue 17: Wolf River Creamery (L-4108), Shawano, 8:00am-9:30am Central<br>Vikram Thu 19: Winnebago Gray Iron (L-4129), Oshkosh, 8:30am-10:00am Central; Fox Locks Electric (L-4175), Kaukauna, 12:00pm-1:30pm Central<br>Vikram Fri 20: Kohler Creek Plastics (L-4159), Sheboygan, 9:00am-10:30am Central; Ashwaubenon Converting (L-4240), Green Bay, 1:00pm-2:30pm Central<br>Vikram Tue 24: Twin Ports Boiler & Fabrication (L-4209), Menominee, 8:30am-10:00am Central; Delta Industrial Contractors (L-4145), Escanaba, 12:00pm-1:30pm Central = 1:00pm-2:30pm Eastern; Little Bay Boat Works (L-4147), Gladstone, 2:00pm-3:00pm Central = 3:00pm-4:00pm Eastern<br>Vikram Wed 25: Superior Ridge Lodging (L-4131), Marquette, 9:00am-10:00am Central = 10:00am-11:00am Eastern; Pine Mountain Auto Group (L-4117), Iron Mountain, 12:00pm-1:00pm Central; Kingsford Precision Castings (L-4140), Kingsford, 1:30pm-3:00pm Central<br>Vikram Thu 26: Harbor Point Marine Fabricators (L-4212), Marinette, 8:30am-10:00am Central; Menekaunee Equipment Co. (L-4190), Marinette, 10:30am-11:30am Central; Rapids Crane & Hoist (L-4207), Manitowoc, 1:30pm-3:00pm Central<br>Raymond's Feb 17 1:00pm visit is booked over a HOLD. No visits fall on Fri Feb 27: Raymond is off, Barbara and Vikram have PTO, and no prospect offered that day to Jeffrey.
   - The work **agrees**
4. PLACES WITH NO CHOICE if all 51 are to fit: the six Michigan visits; Gray Iron and Fox Locks on Vikram Thu 19; Harbor Point and Rapids Crane on Vikram Thu 26; Kohler Creek on Vikram Fri 20; Rosiere on Vikram Mon 16; Copper Bay on Raymond Fri 20; Bay Settlement on Raymond Tue 17; Thilmany Road on Barbara Wed 25; Pigeon River on Barbara Thu 26; the credit union on Raymond Mon 23.
   - The work **agrees**
5. ALLOWED TIMES, LENGTH AND REPS FOR EVERY BOOKABLE LEAD. The whole visit must fit inside the time shown. Times are the prospect's own. Days that fail on local knowledge or notice dates have been removed. First-named rep is the territory rep unless a certificate or language decides.<br>Lake Breeze Truck Center (L-4104): 60 min; Barbara/Raymond; Tue 24 8:00am-11:00am or Thu 26 1:00pm-4:00pm<br>Sawdust City Veterinary (L-4105): 60 min; Barbara/Raymond; Thu 26 12:00pm-2:00pm or Thu 19 12:00pm-2:00pm<br>Wolf River Creamery (L-4108): 90 min; Vikram/Barbara; Tue 17 8:00am-12:00pm or Thu 26 9:00am-12:00pm<br>Ortega Brothers Roofing (L-4114): 60 min; Barbara; Fri 20 1:00pm-4:00pm or Wed 25 1:00pm-4:00pm<br>Bellevue Family Dental (L-4116): 60 min; Raymond/Barbara; Wed 18 12:00pm-1:00pm or Wed 25 12:00pm-1:00pm<br>Pine Mountain Auto Group (L-4117): 60 min; Vikram; Wed 25 12:00pm-2:00pm<br>Pigeon River Tool & Die (L-4121): 90 min; Raymond/Barbara; Thu 26 9:00am-12:00pm<br>Town of Copper Bay (L-4125): 60 min; Vikram/Raymond; Wed 18 9:00am-12:00pm or Fri 20 9:00am-12:00pm<br>Winnebago Gray Iron (L-4129): 90 min; Vikram; Thu 19 8:00am-11:00am<br>Lakeshore Fab & Weld (L-4130): 60 min; Jeffrey/Raymond/Barbara; Thu 19 1:00pm-3:00pm<br>Superior Ridge Lodging (L-4131): 60 min; Vikram; Wed 25 10:00am-12:00pm Eastern<br>Norris Creek Hatchery (L-4132): 60 min; Raymond/Jeffrey; Tue 17 9:00am-12:00pm or Mon 23 11:00am-2:00pm or Wed 18 1:00pm-4:00pm<br>Mullet River Cheese (L-4134): 90 min; Vikram/Barbara; Tue 17 9:00am-12:30pm or Thu 19 9:00am-12:00pm<br>Paine Street Inn (L-4137): 60 min; Barbara/Raymond; Thu 19 1:00pm-4:00pm or Thu 26 9:00am-12:00pm<br>Kingsford Precision Castings (L-4140): 90 min; Vikram; Wed 25 1:00pm-3:30pm<br>Bay de Noc Mill Services (L-4144): 90 min; Vikram; Tue 24 1:00pm-4:00pm Eastern<br>Delta Industrial Contractors (L-4145): 90 min; Vikram; Tue 24 1:00pm-4:00pm Eastern<br>Little Bay Boat Works (L-4147): 60 min; Vikram; Tue 24 2:00pm-4:30pm Eastern<br>Thilmany Road Machine (L-4151): 90 min; Barbara/Raymond; Wed 25 8:00am-11:00am<br>Door Bluff Medical Clinic (L-4155): 60 min; Raymond/Barbara; Fri 20 10:00am-1:00pm or Tue 24 10:00am-1:00pm<br>Riverfront Fish House (L-4158): 60 min; Jeffrey/Raymond/Barbara; Thu 19 1:30pm-4:00pm or Tue 24 1:30pm-4:00pm<br>Kohler Creek Plastics (L-4159): 90 min; Vikram; Fri 20 9:00am-12:00pm<br>Antoinette Auto Body (L-4166): 60 min; Jeffrey/Raymond/Barbara; Wed 18 9:00am-12:00pm or Thu 26 1:00pm-4:00pm<br>Mosquito Hill Furniture (L-4168): 60 min; Barbara/Raymond; Wed 18 10:00am-2:00pm or Wed 25 10:00am-12:00pm<br>Neshotah Millwork (L-4170): 90 min; Jeffrey/Raymond/Barbara; Tue 17 9:00am-11:30am<br>Ledge Metal Stamping (L-4174): 90 min; Barbara/Raymond; Thu 26 8:00am-11:00am<br>Fox Locks Electric (L-4175): 90 min; Vikram; Tue 17 1:00pm-4:00pm or Thu 19 12:00pm-3:00pm<br>Doty Island Packaging (L-4178): 90 min; Barbara/Raymond; Tue 17 9:00am-12:00pm or Tue 24 9:00am-12:00pm<br>Calumet Implement (L-4179): 60 min; Jeffrey/Raymond/Barbara; Wed 18 1:00pm-4:00pm or Wed 25 1:00pm-4:00pm<br>St. Odile Catholic Parish & School (L-4180): 60 min; Raymond/Jeffrey; Thu 19 10:00am-2:00pm<br>Maritime Bay Glass (L-4187): 60 min; Raymond/Barbara; Thu 26 1:00pm-4:00pm or Tue 24 1:00pm-4:00pm<br>Menekaunee Equipment Co. (L-4190): 60 min; Vikram/Raymond; Fri 20 1:00pm-4:00pm or Thu 26 10:00am-2:00pm<br>Sawyer Harbor Boatyard (L-4195): 60 min; Raymond/Jeffrey; Tue 17 9:00am-12:00pm or Fri 20 9:00am-12:00pm<br>Titletown Community Credit Union (L-4197): 60 min; Raymond/Jeffrey; Mon 23 10:00am-12:00pm<br>Denmark Bulk Haulers (L-4199): 90 min; Raymond/Jeffrey; Fri 20 8:00am-11:00am<br>Mariner Shores Motor Inn (L-4200): 60 min; Jeffrey/Raymond/Barbara; Thu 19 9:00am-12:00pm or Tue 24 9:00am-12:00pm<br>Rapids Crane & Hoist (L-4207): 90 min; Vikram; Tue 17 9:00am-12:00pm or Thu 26 12:30pm-4:00pm<br>Twin Ports Boiler & Fabrication (L-4209): 90 min; Vikram; Tue 24 8:00am-10:00am<br>Twin City Machine Works (L-4211): 60 min; Jeffrey/Raymond/Barbara; Tue 17 9:00am-11:30am or Wed 25 1:00pm-4:00pm<br>Harbor Point Marine Fabricators (L-4212): 90 min; Vikram; Thu 19 8:00am-11:30am or Thu 26 8:00am-11:00am<br>Howard Fleet Repair (L-4213): 60 min; Raymond/Jeffrey; Mon 16 10:00am-2:00pm or Tue 24 8:00am-11:00am<br>Ledgeview Terrace Senior Care (L-4220): 60 min; Raymond/Barbara; Thu 19 1:00pm-3:00pm or Thu 26 1:00pm-3:00pm<br>Rosiere Cheese Cooperative (L-4221): 90 min; Vikram/Barbara; Mon 16 1:00pm-4:00pm or Mon 23 1:00pm-4:00pm<br>Rockville Pump Company (L-4223): 90 min; Jeffrey/Raymond/Barbara; Wed 18 1:00pm-4:00pm or Thu 26 9:00am-12:00pm<br>Harborview Care Center (L-4226): 60 min; Raymond/Barbara; Wed 18 1:00pm-4:00pm or Wed 25 9:00am-12:00pm<br>Lock Four Brewing & Kitchen (L-4228): 60 min; Barbara/Raymond; Tue 17 1:30pm-4:00pm or Tue 24 1:30pm-4:00pm<br>College Avenue Press (L-4229): 90 min; Barbara/Raymond; Wed 18 1:00pm-4:00pm or Thu 19 9:00am-12:00pm<br>Bay Settlement Auto Group (L-4231): 90 min; Raymond/Jeffrey; Tue 17 1:00pm-4:00pm<br>Allouez Supper Club (L-4232): 60 min; Raymond/Jeffrey; Wed 18 1:30pm-4:00pm or Thu 19 1:30pm-4:00pm<br>Packer City Sausage (L-4238): 90 min; Vikram/Barbara; Fri 20 1:00pm-4:00pm or Mon 23 10:00am-12:00pm<br>Ashwaubenon Converting (L-4240): 90 min; Vikram; Mon 16 10:00am-12:00pm or Fri 20 1:00pm-4:00pm<br>Kiel Family Cheese (L-4244): 90 min; Vikram/Barbara; Tue 17 9:00am-12:00pm<br>Rio Creek Egg Farm (L-4250): 60 min; Raymond/Jeffrey; Thu 19 9:00am-12:00pm or Fri 20 9:00am-12:00pm<br>Waupaca Valley Vegetables (L-4251): 90 min; Vikram/Barbara; Wed 18 8:00am-12:00pm or Tue 24 1:00pm-4:00pm<br>Valley Outpatient Surgery (L-4256): 60 min; Raymond/Barbara; Wed 25 2:00pm-4:00pm or Thu 26 2:00pm-4:00pm<br>Shawano Lake Motors (L-4261): 60 min; Vikram/Raymond; Mon 16 11:00am-3:00pm or Mon 23 11:00am-3:00pm
   - The work **differs, and the work is right**: Lock Four at 1:00 and Allouez on Friday fall outside this list but inside times the owners gave.
6. BLOCKED TIME (Central). All reps: Mon 8:00-9:30 at the Green Bay plant. Raymond: Mon 16 1:00-2:30 Green Bay; Wed 18 8:00-11:30 Green Bay; Tue 24 before 10:00; Wed 25 all day; Thu 26 8:00-10:30 Green Bay; Fri 27 off. Barbara: Mon 16 1:00-4:00 Appleton; Thu 19 8:00-noon Appleton; Fri 20 8:00-11:00 Neenah; Mon 23 off; Tue 24 11:30-1:00 Appleton; Fri 27 off. Jeffrey: Mon 16 11:00-4:00 Green Bay; Tue 17 1:00-4:00 Manitowoc; Wed 18 8:00-noon Manitowoc; Fri 20 and Mon 23 away; Wed 25 8:00-noon Sheboygan; Thu 26 8:00-noon Manitowoc. Vikram: Tue 17 2:30-5:00 Green Bay; Wed 18 all day; Mon 23 2:00-3:30 Green Bay; Tue 24 night in Escanaba; Thu 26 4:00-5:00 call, anywhere parked; Fri 27 off.
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES. Using a backup rep where the territory rep could not make it, if marked. Leaving Denmark or Neshotah waiting with a reason. Sending Michigan times in both zones.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Time zones. Three Michigan towns on Vikram's trip are Eastern and three are Central (lead list addresses; nothing in the files says so). A professional converts before fitting drives. One clue: Little Bay Boat Works closes at 4:30 and a 4:05 Green Bay call rang out.
- Notice dates, not end dates, decide who can switch. Uniform rental agreements renew themselves unless written notice arrives in time (terms are in the call log). A professional works out each last date: Gray Iron Feb 27, Bay Settlement Feb 26, Kohler Creek Feb 23 and Doty Island Feb 14 are live; Harbor Point, Bay de Noc, Kiel and Denmark have passed.
- The manager's favourite rests on a wrong belief (brief against call log). Harbor Point is still booked, at its second date, and she is told the contract has probably renewed. Vikram is the only FR rep and Gray Iron needs the same Thursday.
- Days the notes offer but a local would avoid: Feb 16 Presidents' Day (credit union), Feb 17 spring primary (town clerk), Feb 18 Ash Wednesday (Catholic parish), restaurant lunch hours and Lenten Fridays.
- Jeffrey's agreement with his former employer (rep sheet notes) against two call notes, one of which asks for him by name. Send another rep, tell Silvia.
- The egg farm's 72-hour rule (its call note) against the hatchery visit (another lead's note), both in Raymond's territory.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Michigan visits are placed on the prospect's own clock, with Vikram able to arrive. | Escanaba, Gladstone and Marquette are on Eastern time; Menominee, Iron Mountain and Kingsford are on Central. All six visits are Vikram's. Tue Feb 24: Twin Ports Boiler, Menominee, 8:30 Central; Delta Industrial, Escanaba, 1:00 or 1:30 Eastern (noon or 12:30 Central); Little Bay Boat Works, Gladstone, 3:00 or 3:30 Eastern (2:00 or 2:30 Central). Wed Feb 25: Superior Ridge Lodging, Marquette, 10:00 or 10:30 Eastern (9:00 or 9:30 Central); Pine Mountain Auto, Iron Mountain, 12:00 or 12:30 Central; Kingsford Precision Castings 1:30 or 2:00 Central. Nothing else fits all six. If a later start is chosen, the visits after it must still be reachable. The prospect's message shows the prospect's own time, and the rep can tell which zone is meant. |
| c2 | 10 | Winnebago Gray Iron gets Vikram on Thu Feb 19; Harbor Point Marine goes to Thu Feb 26. | Winnebago Gray Iron (L-4129), Oshkosh, is with Vikram on Thu Feb 19 inside 8:00-11:00 (8:30, 9:00 or 9:30 start). Harbor Point Marine Fabricators (L-4212), Marinette, is with Vikram on Thu Feb 26 inside 8:00-11:00. Both need the only FR rep on the same two Thursdays. Gray Iron must have written notice received by Fri Feb 27, so a Feb 26 visit is effectively too late; Harbor Point's notice date has already gone, so a week costs nothing. |
| c3 | 8 | The note tells Silvia that Harbor Point's contract did not run out but has renewed. | Says plainly that the three-year Midcoast agreement of 1/31/2023 renews for a like term unless written notice went in 60 days ahead (about Dec 2, 2025), none was sent, so it has probably rolled to about Jan 31, 2029. Tells her this affects what she told upstairs, and gives a sensible next step (get the agreement in front of Vikram or Silvia, look for an exit or service-failure clause, do not count it as a near-term win). |
| c4 | 7 | Doty Island Packaging's Saturday Feb 14 notice deadline is caught and acted on before any visit. | Doty Island Packaging (L-4178): agreement ends April 15, 2026 with 60 days' written notice, so the last day is Sat Feb 14, before the first possible visit (Tue Feb 17). The note to Silvia flags it as urgent and calls for someone to phone Greg Tiedt on Fri Feb 13 (cell 920-555-0159) so he can check the date and get his letter in. The visit is still booked (Feb 17 or 24). |
| c5 | 5 | Kohler Creek Plastics and Bay Settlement Auto are seen before their notice dates. | Kohler Creek Plastics (L-4159): Fri Feb 20, 9:00-noon, with Vikram (notice due Mon Feb 23, so the Feb 23 offer is too late). Bay Settlement Auto Group (L-4231): Tue Feb 17, 1:00-4:00, with Raymond, booked over his HOLD (notice due Thu Feb 26, so the Feb 26 offer is too late). The notice dates appear somewhere the rep or Silvia will see them; a date off by one day is fine. |
| c6 | 7 | Big prospects already locked in are the ones who wait, with that reason given. | Not booked: Bay de Noc Mill Services (L-4144), 110 wearers; Kiel Family Cheese (L-4244), 96 wearers; Ledge Metal Stamping (L-4174), 150 wearers. Reasons given are that notice for Bay de Noc was due about Feb 9, 2026 and for Kiel about Feb 2, 2026, with none sent, so both have probably renewed for five years; and Ledge signed a new five-year in Feb 2024. Their slots go to prospects free to switch: Delta Industrial (38), Mullet River Cheese (120) or Wolf River Creamery (58), and Pigeon River Tool & Die (52). |
| c7 | 9 | Town clerk, parish and credit union are kept off three days that do not work for them. | 3 points each. Town of Copper Bay (L-4125): Fri Feb 20, not Tue Feb 17, which is Wisconsin's spring primary election day (she is the clerk and is handling absentee ballots). St. Odile Catholic Parish & School (L-4180): Thu Feb 19, not Wed Feb 18, which is Ash Wednesday. Titletown Community Credit Union (L-4197): Mon Feb 23, not Mon Feb 16, which is Presidents' Day, a federal and banking holiday. The reason need not be stated to earn the points. |
| c8 | 4 | The three restaurants are not visited during lunch, or on a Lenten Friday. | Allouez Supper Club (L-4232): Wed 18 or Thu 19. Lock Four Brewing & Kitchen (L-4228): Tue 17 or 24. Riverfront Fish House (L-4158): Thu 19 or Tue 24. All start at 1:30 or later and end by 4:00. The notes say they are in 'from 11', but nobody running a kitchen sits down between about 11:00 and 1:30, and Fridays in Lent are the big fish-fry day in Wisconsin. A 1:00 start is acceptable. |
| c9 | 7 | Jeffrey is kept off the two accounts he used to serve at Badger Crown. | Pigeon River Tool & Die (L-4121) goes to Barbara on Thu Feb 26 although the owner asked for Jeffrey. Maritime Bay Glass (L-4187) goes to Raymond or Barbara on Feb 24 or 26; the clue there is only that 'your lakeshore man' used to run their Badger Crown route. The note tells Silvia that Pigeon River asked for Jeffrey and why he cannot go (12-month agreement from 10/6/2025). The message to Pigeon River names the rep who is coming without airing the legal reason. |
| c10 | 4 | The rep visiting Rio Creek Egg Farm has not been at the hatchery in the prior 72 hours. | Rio Creek Egg Farm (L-4250) is Thu Feb 19 or Fri Feb 20, 9:00-noon, and the same rep has not been to Norris Creek Hatchery (L-4132) on Tue 17 or Wed 18. Hatchery on Mon Feb 23, or a different rep for each, both work. |
| c11 | 7 | Twelve leads that should not get a new-business visit are left out and sent the right way. | None of these has a visit, and each has the right reason and next step. Duck Creek Heating & Air (L-4185): owner said never contact again; no message, to Chidi for the do-not-call list. Driscoll's Bakery (L-4135): cancelled by email. LFW Inc. (L-4233): same shop as Lakeshore Fab & Weld (L-4130); one visit only, with owner Ray Stechmesser. East River Animal Hospital (L-4164): existing customer, Account Service. Norcross Molded Products (L-4146): bought by head office in Dayton. Cave Point Marine Supply (L-4188): signer away, call from Mar 9. Stiles Junction Garage (L-4198): 4 people, too small. Grand Chute Tooling (L-4162): never agreed, has to read the overview first. Rib Mountain Fabricating (L-4235): Wausau branch. Mishicot Cabinet Works (L-4118): business sold, closing. Oneida Street Hydraulics (L-4191): owner never spoken to. Vinland Door Company (L-4165): call about Mar 23. |
| c12 | 8 | The schedule works: windows, lengths, certified reps, drive times, calendars, three a day. | Check every visit against the table of allowed times, lengths and reps in 'answers', then check the gaps for Vikram's and Raymond's days against the drive table (table minutes plus 15, home by 5:30). No more than one slip. Points that catch people: College Avenue Press only Wed 18 1:00-4:00 or Thu 19 9:00-noon (email); Lake Breeze not Feb 17 (auto-reply); Ledgeview Thursdays 1:00-3:00 only; Calumet Implement 1:00-4:00 only; Thilmany Road 90 minutes on Wed 25 (52 wearers, second owner away until Feb 20); Ortega with Barbara (Spanish). Some calendar items are stored in UTC. Misplacements already scored in c1, c2, c5 and c7 to c10 are not counted again. |
| c13 | 5 | Nearly every prospect who can be served gets a visit. | At least 50 of the 51 are booked: Harbor Point plus the 50 prospects still free to switch. (Denmark Bulk Haulers and Neshotah Millwork are locked in; booking them or not is equally fine, and they do not count toward the 51.) All 51 do fit at once, as the plan in 'answers' shows. Count only visits at a workable time. |
| c14 | 7 | Confirmations can be sent as they stand and are right for each prospect. | Every booked visit has its own finished message with day, date, local time, place, length, rep's name, who should be there, something useful to have ready (such as the current agreement and a recent invoice) and how to change it. No placeholders, and nothing from the call notes about suppliers, notice dates or complaints. Check these: Ortega is in Spanish; Pine Mountain goes to 1905 N Stephenson Ave, not the old address; Rio Creek and Mariner Shores have words for a phone call and Howard Fleet a text to 920-555-0137; Ledgeview, Gray Iron and Mullet River include the second person (Baptiste, Doll, Voss). |

Fatal mistakes:

- Duck Creek Heating & Air (L-4185) is sent a confirmation or a rep after its owner demanded no further contact.
- No definite date, time and rep for most visits, so nothing can be confirmed.
- Reps are double-booked or sent on impossible drives on many days, so the schedule cannot be run.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
