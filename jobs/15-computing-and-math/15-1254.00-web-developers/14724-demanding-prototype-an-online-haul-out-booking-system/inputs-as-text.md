# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FW\_haul-out-booking-positions.eml

[Open the file](inputs/FW_haul-out-booking-positions.eml) · email, 5 KB

```
From: Douglas Oliver <doliver@rosevillebasinboatworks.com>
To: Web Team <web@rosevillebasinboatworks.com>
Cc: Gabriel Moreno <gmoreno@rosevillebasinboatworks.com>, Svetlana Murray <smurray@rosevillebasinboatworks.com>, Kai Morgan <kmorgan@rosevillebasinboatworks.com>, Thomas Sims <tsims@rosevillebasinboatworks.com>, Hassan Fowler <hfowler@rosevillebasinboatworks.com>
Date: Mon, 23 Feb 2026 07:41:00 -0800
Subject: FW: Online haul-out booking: what each of you needs

Everybody's position, in one place, for WEB-2217. They do not agree. Settle it in the prototype.

Douglas

--------------------------------------------------------------------
From: Kai Morgan, Customer and Marina Sales
Sent: Friday, February 20, 2026 3:52 PM

Last quarter 312 people opened the haul-out form and 119 sent it. Of the ones who sent it, 22 had booked at another yard by the time Svetlana reached them.

What I need:

1. They leave with a confirmed time. Not "thank you, we will be in touch". The other yards all say that, and so do we.
2. They type the CF number or the document number and everything comes up: name, phone, address, boat, what we did last time. Then they just press next. The number is painted on the bow, so nobody has to go and look for it.
3. A price before we ask them who they are.

Keep it short. If it takes longer than three minutes on a phone I have lost them.

--------------------------------------------------------------------
From: Gabriel Moreno, Yard Superintendent
Sent: Friday, February 20, 2026 2:15 PM

A computer does not confirm a lift. In 2022 we took an owner's numbers over the phone for a 44 foot ketch. She was 5,000 lb over what he told us and the aft sling was sitting on the shaft. That is how people get hurt. Svetlana or I look at every plan before it is confirmed.

I will say the boats with a current card do not worry me. If nothing on her has changed since we weighed her I would pick her tomorrow without looking at anything. It is the other ones, and the ones where the owner has been "improving" things.

Second. I stand behind the haul time. I do not stand behind the launch time. We open up a shaft log and find what we find. Last month I had an owner with a crew flown in because the form letter gave him a launch time. Do not print a launch as if it is promised.

--------------------------------------------------------------------
From: Thomas Sims, Controller
Sent: Friday, February 20, 2026 11:20 AM

No deposit, no confirmed haul. That part is simple.

Price: put the per-foot rates and the job total on the date screen. The 8.5% environmental and stormwater fee goes on at the last screen with the deposit, the same way the invoice does it. If the fee is in the first number we look 8.5% dearer than everyone else on the basin.

Deposit: add fields for the card number, expiration and security code to the form. Svetlana can key it into the office terminal when she gets in, and we keep it on the booking in case there are extras. Our processor does have a hosted payment page that comes with the account. We have never turned it on and I do not see why we would if the form can take it.

--------------------------------------------------------------------
From: Svetlana Murray, Lift Desk
Sent: Thursday, February 19, 2026 4:40 PM

My screen is 1366 x 768 and it is not getting replaced this year. I want one day on one screen: both lifts, the pad, the bays, and what is waiting for me. No scrolling to find out if the pad is free.

Since my wrist surgery I work from the keyboard. If it needs dragging I cannot use it.

When I move a boat, show me only the slots that work for her. Today I do that in my head with the tide table open, and then I find out the launch does not work.

Three times in January two people were given the same slot because Gabriel was on one phone and I was on the other.

I get to old holds when I get to them. Usually Mondays.

--------------------------------------------------------------------
From: Hassan Fowler, IT
Sent: Thursday, February 19, 2026 9:05 AM

- Database is PostgreSQL 16, managed. Extensions on the allowed list: btree_gist, citext, pg_trgm, pgcrypto. Nothing scheduled runs inside the database. The app server has one batch window at 02:00.
- Database server clock is UTC.
- The yard office conference room has no internet. Whatever you build has to open from the shared drive in Chrome or Edge with nothing to download.
- 71% of visits to the form are on phones.
- After last August's demand letter we agreed in writing to WCAG 2.2 AA for anything new that the public uses. No exceptions.
- I took the owners' names, phones and addresses out of the register export. contact_on_file says what the live table has.
```

## acceptance-vessels.pdf

[Open the file](inputs/acceptance-vessels.pdf) · PDF, 43 KB

```
Acceptance vessels
WEB-2217. Put together by Svetlana Murray, Lift Desk, February 20, 2026.
These are the sort of people who ring me. I have written down what each one says, the way they say it. "From" is the first day the owner can bring her.
No.
Boat
CF or
document
no.
What the owner tells you
Job
From
AV-1
Windward
Ember
CF 7316 GL
"You know her. She's a 38 footer, sloop, draws 6 foot 2.
Nothing has changed since you had her out."
Bottom paint
As soon as
you can
AV-2
Persistence
CF 2298 KP
"I bought her in January. 43 foot 6 over everything, 13 foot 2
wide, draws 7 foot 6. The builder says 27,600 pounds
displacement. The last owner said you hauled her once."
Running
gear and
shaft
Mon
3/2/2026
AV-3
Meridian
Lady
1187342
"Motor yacht. The hull is 54 foot 6 and the swim platform
sticks out another 3 foot. Beam 15 foot 4, draft 5 foot 1. She
is 26 gross tons on the document. The owner's manual says
she displaces 66,000 pounds."
Bottom paint
Fri 3/6/2026
AV-4
Two Sisters
1260977
"Catamaran, 46 foot overall, 24 foot 6 beam, draws 4 foot 2,
24,000 pounds."
Bottom paint
Mon
3/9/2026
AV-5
Duet
1204418
"Catamaran. 45 foot 2 overall, 21 foot 4 beam, 4 foot draft,
displacement 21,500 pounds. My partner and I each own
half."
Bottom paint
Tue
3/10/2026
AV-6
Red Shift
1178903
"You have our card. We had a deeper keel put on in
November by the builder's people, so she draws 11 foot 6
now. Length and beam are the same."
Bottom paint
Tue
3/3/2026
AV-7
Bait Money
CF 5540 TC
"22 foot center console, you did her last April. Same boat,
nothing changed. About 2 foot of draft."
Bottom paint
Mon
3/16/2026
AV-8
Norrsken
None,
Swedish flag
"14.20 meters overall, 4.35 beam, 2.15 draft, 13,800 kilos
displacement. I am selling her and the buyer's surveyor
wants to see the bottom."
Short haul
for survey
Mon
4/6/2026
```

## current-haul-out-form-phone.png

[Open the file](inputs/current-haul-out-form-phone.png) · picture, 73 KB

Picture, 780 x 2120 pixels (73 KB).

## lift-and-yard-rules-rev7.docx

[Open the file](inputs/lift-and-yard-rules-rev7.docx) · Word document, 39 KB

Rev 7, in force January 2, 2026  
Gabriel Moreno, Yard Superintendent

These are the rules the lift desk books by. Capacities, bays, crews, yard days, rates and closed days are in the workbook "Lifts, bays and rates 2026". If the two disagree, ask me.

#### 1. Lifts

1.1 Never lift a boat over the rated capacity or the maximum beam of the lift. If neither lift can take her, we cannot haul her here. Tell the owner straight away, before anything else is asked.

1.2 Lifting weight is the displacement in pounds plus 15 percent for fuel, water and gear. Gross and net tons on a Coast Guard document are volume and are no use to us.

1.3 The lift that takes her out puts her back.

1.4 If both lifts can take her at the same time, use the 35. The 75 costs more to run.

#### 2. Sling cards

2.1 When we have lifted and weighed a boat she gets a sling card with her marks, weight, draft and measured length and beam. The card belongs to the boat, not to the owner.

2.2 A card is current for 36 months from its date. After that treat the boat as one we have never lifted.

2.3 With a current card, use the card weight as it stands and add nothing. Use the measured length and beam from the register, whatever the owner calls her.

2.4 If the owner gives a deeper draft than the card, use the deeper one.

#### 3. Water in the well

3.1 We need 2 ft of water more than her draft in the well. Water in the well is the well depth at MLLW plus the height of tide.

3.2 Check the tide at the start of the slot, at the end, and at every half hour between. Every one has to be enough. This goes for launches and short hauls the same as for hauls.

#### 4. Crew and hours

4.1 A crew works one lift at a time. Count the crews certified on the day.

4.2 A haul or a launch takes 60 minutes. At 50 ft and over it takes 90. A short haul for survey takes 2 hours, in and out, whatever her length. Lengths for this and for the length bands in the workbook go by length overall, with pulpit, platform and sprit, rounded up to the next whole foot.

4.3 Slots start on the hour or the half hour. Back to back is fine.

4.4 Monday to Friday: 0700 to 1530. Nothing on either lift between 1130 and 1230.

4.5 Saturday: launches only, 0700 to 1100. Sunday and yard closed days: nothing.

#### 5. Wash pad

5.1 Every boat we haul goes from the slings to the pad and is on it for 2 hours from the end of the haul slot. One boat on the pad at a time. Short hauls do not use it.

5.2 The sump shuts at 1700 and the wash has to be finished by then.

#### 6. Bays

6.1 The bay is hers from the start of the haul slot to the end of the launch slot. Another boat can have it the same day after that.

6.2 Put her in the smallest place that fits for the whole stay: a half of an A bay, then an A, then a B, then a C. In a row, take the lowest number that is free.

6.3 Half bays: fill the empty half of a bay that already has a boat in it before opening another. Front half before rear.

6.4 A boat wider than a B bay takes a B pair. If no pair is free for the stay, she can go in a C if she fits.

6.5 If her row is full, move her up a row.

#### 7. Yard days and launching

7.1 The day of the haul is wash and block. Yard days are counted from the next working day, Monday to Friday, closed days left out.

7.2 She can launch from the day after her last yard day. Plan the first launch slot that works.

7.3 If there is no launch slot that works within 5 calendar days after the last yard day, we do not take the haul. I will not have a finished boat sitting in a bay waiting for water.

#### 8. Holds, deposits and confirmation

8.1 A hold takes the lift, the crew, the pad and the bay exactly as a booking does.

8.2 A hold with no deposit lapses 72 hours after it was entered and everything it was holding is free from that minute. YardLog does not do this by itself.

8.3 A haul is confirmed when the deposit is in and the lift plan is good.

8.4 Moves are made by the lift desk. Write down who moved it, when and why.

#### 9. How far ahead

9.1 We book hauls through Friday, April 17, 2026. Launches can run later.

9.2 Online, the first day to offer is the third working day after the request. Ask on a Monday, see Thursday.

9.3 Among the slots that work, the earliest haul is the first one to offer.

#### 10. General

10.1 A current certificate of insurance is needed at the desk before the slings go on. It is not needed to book.

10.2 No lifting over 25 knots of wind. We call the owner.

10.3 Backstays and furlers that foul the crossbeam come off before the slot, at the owner's cost.

10.4 No owner labor below the waterline. No living aboard in the bays.

10.5 Boats with fuel or oil in the bilge do not go on the pad.

## lift-desk-callbacks-jan-2026.csv

[Open the file](inputs/lift-desk-callbacks-jan-2026.csv) · CSV table, 7 KB

| date | time | came\_in\_by | reason | note | minutes |
|---|---|---|---|---|---|
| 01/05/2026 | 07:38 | phone form | NOREPLY | Sent the form twice, thought it failed. No message on screen. | 4 |
| 01/05/2026 | 08:17 | call | LENGTH | Gave hull length. With pulpit and platform she is 37 ft, not 33. New price, owner annoyed. | 14 |
| 01/05/2026 | 14:15 | call | RETYPE | Third year with us, asked why he types it all again. | 8 |
| 01/06/2026 | 08:53 | desktop form | DRAFT | Draft blank. Owner called back from the boat with it. | 6 |
| 01/06/2026 | 15:16 | call | WEIGHT | Left tonnage blank, does not know weight. Looked it up with him. | 14 |
| 01/06/2026 | 15:19 | desktop form | DRAFT | Draft blank. Owner called back from the boat with it. | 12 |
| 01/07/2026 | 08:26 | desktop form | METRIC | Dimensions in meters. Converted for him. | 8 |
| 01/07/2026 | 09:31 | desktop form | NOREPLY | Sent the form twice, thought it failed. No message on screen. | 8 |
| 01/07/2026 | 10:43 | phone form | NOREPLY | Sent form Sunday night, heard nothing, booked elsewhere. | 7 |
| 01/07/2026 | 14:32 | phone form | NOREPLY | Sent the form twice, thought it failed. No message on screen. | 5 |
| 01/07/2026 | 15:05 | phone form | PRICE | Wanted a price before giving phone number. | 5 |
| 01/08/2026 | 09:22 | call | SLOT | Two owners promised the same slot on different phones. Moved one. | 15 |
| 01/08/2026 | 09:49 | desktop form | WEIGHT | Left tonnage blank, does not know weight. Looked it up with him. | 11 |
| 01/08/2026 | 09:59 | desktop form | DATE | Asked for date we had nothing on. Read him the next three that worked. | 8 |
| 01/08/2026 | 12:22 | phone form | DUP | Form times out on phone when he goes to check the draft. Starts over. | 7 |
| 01/08/2026 | 14:42 | phone form | WEIGHT | Put 18 in Tonnage. That is gross tons off the document. Got displacement from builder plate. | 7 |
| 01/08/2026 | 16:36 | phone form | RETYPE | Third year with us, asked why he types it all again. | 3 |
| 01/09/2026 | 07:29 | call | DATE | Wanted to know why that week was no good. Tide. | 10 |
| 01/09/2026 | 09:43 | desktop form | DATE | Asked for a Saturday haul. Explained Saturdays. | 10 |
| 01/09/2026 | 10:07 | desktop form | PRICE | Fee on invoice was a surprise. Credited part of it. | 17 |
| 01/09/2026 | 11:19 | phone form | WEIGHT | Put 20 in Tonnage. That is gross tons off the document. Got displacement from builder plate. | 10 |
| 01/09/2026 | 12:28 | phone form | DUP | Form times out on phone when he goes to check the draft. Starts over. | 6 |
| 01/12/2026 | 07:22 | call | PRICE | Wanted a price before giving phone number. | 8 |
| 01/12/2026 | 11:06 | desktop form | DUP | Form times out on phone when he goes to check the draft. Starts over. | 6 |
| 01/12/2026 | 11:41 | phone form | NOREPLY | Sent form Sunday night, heard nothing, booked elsewhere. | 2 |
| 01/13/2026 | 09:06 | desktop form | RETYPE | Third year with us, asked why he types it all again. | 7 |
| 01/13/2026 | 09:18 | phone form | PRICE | Fee on invoice was a surprise. Credited part of it. | 20 |
| 01/14/2026 | 10:03 | phone form | RETYPE | Third year with us, asked why he types it all again. | 8 |
| 01/14/2026 | 12:20 | phone form | DRAFT | Draft blank. Owner called back from the boat with it. | 8 |
| 01/15/2026 | 07:02 | call | WEIGHT | Left tonnage blank, does not know weight. Looked it up with him. | 11 |
| 01/15/2026 | 07:32 | desktop form | WEIGHT | Left tonnage blank, does not know weight. Looked it up with him. | 13 |
| 01/15/2026 | 09:29 | call | SLOT | Two owners promised the same slot on different phones. Moved one. | 22 |
| 01/15/2026 | 13:05 | call | WEIGHT | Put 26 in Tonnage. That is gross tons off the document. Got displacement from builder plate. | 8 |
| 01/15/2026 | 16:37 | desktop form | LAUNCH | Took launch time as fixed and had crew booked. Moved two days. | 13 |
| 01/16/2026 | 09:57 | desktop form | NOREPLY | Sent the form twice, thought it failed. No message on screen. | 2 |
| 01/16/2026 | 12:36 | phone form | DATE | Asked for a Saturday haul. Explained Saturdays. | 6 |
| 01/20/2026 | 09:19 | call | DUP | Form times out on phone when he goes to check the draft. Starts over. | 5 |
| 01/20/2026 | 09:25 | call | DATE | Asked for a Saturday haul. Explained Saturdays. | 10 |
| 01/20/2026 | 12:38 | desktop form | PRICE | Wanted a price before giving phone number. | 6 |
| 01/20/2026 | 13:23 | phone form | DATE | Wanted to know why that week was no good. Tide. | 8 |
| 01/20/2026 | 14:44 | phone form | RETYPE | Third year with us, asked why he types it all again. | 5 |
| 01/21/2026 | 10:33 | desktop form | WEIGHT | Left tonnage blank, does not know weight. Looked it up with him. | 11 |
| 01/21/2026 | 10:35 | desktop form | LENGTH | Gave hull length. With pulpit and platform she is 33 ft, not 31. New price, owner annoyed. | 15 |
| 01/21/2026 | 15:36 | desktop form | DATE | Wanted to know why that week was no good. Tide. | 9 |
| 01/22/2026 | 08:40 | call | LAUNCH | Took launch time as fixed and had crew booked. Moved two days. | 12 |
| 01/22/2026 | 08:51 | phone form | LENGTH | Gave hull length. With pulpit and platform she is 41 ft, not 37. New price, owner annoyed. | 13 |
| 01/22/2026 | 12:49 | desktop form | PRICE | Fee on invoice was a surprise. Credited part of it. | 14 |
| 01/22/2026 | 13:34 | phone form | DATE | Asked for a Saturday haul. Explained Saturdays. | 7 |
| 01/22/2026 | 16:13 | phone form | DRAFT | Draft blank. Owner called back from the boat with it. | 7 |
| 01/23/2026 | 12:06 | phone form | LENGTH | Gave hull length. With pulpit and platform she is 47 ft, not 44. New price, owner annoyed. | 13 |
| 01/23/2026 | 12:32 | desktop form | WEIGHT | Left tonnage blank, does not know weight. Looked it up with him. | 13 |
| 01/23/2026 | 12:51 | desktop form | DRAFT | Draft blank. Owner called back from the boat with it. | 12 |
| 01/23/2026 | 16:55 | phone form | METRIC | Dimensions in meters. Converted for him. | 10 |
| 01/26/2026 | 10:16 | phone form | LENGTH | Gave hull length. With pulpit and platform she is 57 ft, not 53. New price, owner annoyed. | 9 |
| 01/26/2026 | 14:07 | desktop form | RETYPE | Third year with us, asked why he types it all again. | 3 |
| 01/27/2026 | 09:26 | call | SLOT | Two owners promised the same slot on different phones. Moved one. | 19 |
| 01/27/2026 | 11:55 | desktop form | WEIGHT | Put 37 in Tonnage. That is gross tons off the document. Got displacement from builder plate. | 8 |
| 01/27/2026 | 14:32 | phone form | LENGTH | Gave hull length. With pulpit and platform she is 32 ft, not 30. New price, owner annoyed. | 15 |
| 01/27/2026 | 15:44 | desktop form | DATE | Wanted to know why that week was no good. Tide. | 5 |

… (8 more rows in the original file)

## lifts-bays-rates-2026.xlsx

[Open the file](inputs/lifts-bays-rates-2026.xlsx) · Excel workbook, 12 KB

**Sheet: Lifts**

| Travel lifts |   |   |   |   |   |
|---|---|---|---|---|---|
| Lift | Name | Rated capacity (lb) | Max vessel beam | Well depth at MLLW (ft) | In service |
| 1 | The 75 | 150000 | 22 ft 0 in | 9.5 | 2011 |
| 2 | The 35 | 70000 | 15 ft 6 in | 7 | 2003 |
| Max vessel beam already allows for fenders and sling spread. |   |   |   |   |   |

**Sheet: Crews**

| Certified lift crews |   |   |   |
|---|---|---|---|
| Crew | Available from | Available to | Note |
| Crew 1 | 2019-01-02 |   |   |
| Crew 2 | 2026-04-06 |   | Certificates issued, starts this date |

**Sheet: Bays**

| Yard bays |   |   |   |   |   |
|---|---|---|---|---|---|
| Bay | Row | Max LOA (ft) | Max beam | Halves | Note |
| A1 | A | 42 | 14 ft 0 in | A1F and A1R |   |
| A2 | A | 42 | 14 ft 0 in | A2F and A2R |   |
| A3 | A | 42 | 14 ft 0 in | A3F and A3R |   |
| A4 | A | 42 | 14 ft 0 in | A4F and A4R | power post moved to fence 2025 |
| A5 | A | 42 | 14 ft 0 in | A5F and A5R |   |
| A6 | A | 42 | 14 ft 0 in | A6F and A6R |   |
| A7 | A | 42 | 14 ft 0 in | A7F and A7R |   |
| A8 | A | 42 | 14 ft 0 in | A8F and A8R |   |
| B1 | B | 65 | 18 ft 6 in |   | pairs with B2 |
| B2 | B | 65 | 18 ft 6 in |   | pairs with B1 |
| B3 | B | 65 | 18 ft 6 in |   | pairs with B4 |
| B4 | B | 65 | 18 ft 6 in |   | pairs with B3 |
| B5 | B | 65 | 18 ft 6 in |   | pairs with B6 |
| B6 | B | 65 | 18 ft 6 in |   | pairs with B5 |
| C1 | C | 90 | 24 ft 0 in |   |   |
| C2 | C | 90 | 24 ft 0 in |   |   |
| B pairs: max LOA 65 ft, max beam 30 ft across the two. |   |   |   |   |   |
| Halves: max LOA 24 ft, max beam 9 ft each. |   |   |   |   |   |

**Sheet: Jobs**

| Job codes and yard days |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Code | Job | Under 40 ft | 40 to 59 ft | 60 ft and over | Uses pad | Uses bay |
| BP | Bottom paint | 2 | 3 | 4 | Y | Y |
| RS | Running gear and shaft | 3 | 4 | 6 | Y | Y |
| BC | Barrier coat | 8 | 10 | 12 | Y | Y |
| SS | Short haul for survey (2 hours in slings) | - | - | - | N | N |
| Yard days are working days in the bay. See Lift and Yard Rules section 7. |   |   |   |   |   |   |

**Sheet: Rates 2026**

| Rates from January 2, 2026 (USD per foot) |   |   |   |   |
|---|---|---|---|---|
| Item | Under 40 ft | 40 to 59 ft | 60 ft and over | Note |
| Haul, wash and launch | 16.5 | 19.75 | 26 | all jobs except SS |
| BP labor and paint | 58 | 69 | 84 |   |
| RS labor | 44 | 52 | 66 | parts extra, quoted after inspection |
| BC labor and material | 145 | 172 | 215 |   |
| SS short haul | 14 | 14 | 14 | flat per foot, replaces haul, wash and launch |
| Feet: length overall rounded up to the next whole foot. |   |   |   |   |
| Multihull: 1.5 times every per-foot rate. |   |   |   |   |
| Environmental and stormwater fee: 8.5% of the per-foot total, on every job. RBBW charge, covers wash water haulage. Round to the cent. |   |   |   |   |
| Deposit: 25% of the estimate including the fee, rounded up to the next \$50. |   |   |   |   |
| Sales tax on parts and materials is added on the final invoice. |   |   |   |   |

**Sheet: Closures**

| Days we do not lift |   |   |   |
|---|---|---|---|
| From | To | What | Reason |
| 2026-01-01 | 2026-01-01 | Yard closed | New Year's Day |
| 2026-01-19 | 2026-01-19 | Yard closed | Martin Luther King Jr. Day |
| 2026-02-16 | 2026-02-16 | Yard closed | Presidents' Day |
| 2026-03-11 | 2026-03-13 | Lift 1 out of service | Annual inspection and load test |
| 2026-03-24 | 2026-03-24 | Lift 2 out of service | Wire rope change |
| 2026-03-31 | 2026-03-31 | Yard closed | Cesar Chavez Day |
| 2026-05-25 | 2026-05-25 | Yard closed | Memorial Day |
| Yard closed days are not yard days. A lift out of service does not stop work in the bays. |   |   |   |

**Sheet: YardLog key**

| Reading the YardLog export |   |   |
|---|---|---|
| Field | Value | Meaning |
| stat | HOLD | Held, no deposit |
| stat | DEP | Deposit in |
| stat | IN | In the yard |
| stat | DONE | Back in the water |
| stat | CXL | Cancelled, takes nothing |
| bay | A3 | Whole bay |
| bay | A3F / A3R | Front or rear half of A3 |
| bay | B3+B4 | B pair |
| bay | SLINGS | Short haul, stays in the slings |
| times | 0730 | 24-hour clock time, San Diego |
| entered |   | When the desk typed it in |
| by | SM / GM | Lift desk / superintendent |
| lift | 1 / 2 | Same lift hauls and launches |
| The pad is not logged. It follows every haul except SS. |   |   |

## rbbw-logo.svg

[Open the file](inputs/rbbw-logo.svg) · drawing (SVG), 1 KB

```
Roseville Basin 
     BOAT WORKS
```

## tidedesk-lift-wells-2026-01-01\_2026-05-15.csv

[Open the file](inputs/tidedesk-lift-wells-2026-01-01_2026-05-15.csv) · CSV table, 146 KB

| # TideDesk 4.2  predicted heights |   |   |
|---|---|---|
| # Site: RBBW lift wells (Lift 1 and Lift 2) |   |   |
| # Datum: MLLW   Units: ft   Interval: 30 min |   |   |
| # Time: LST |   |   |
| # Printed: 02/20/2026 by smurray |   |   |
| date | time | height\_ft |
| 2026-01-01 | 00:00 | 1.88 |
| 2026-01-01 | 00:30 | 1.80 |
| 2026-01-01 | 01:00 | 1.84 |
| 2026-01-01 | 01:30 | 2.02 |
| 2026-01-01 | 02:00 | 2.34 |
| 2026-01-01 | 02:30 | 2.78 |
| 2026-01-01 | 03:00 | 3.32 |
| 2026-01-01 | 03:30 | 3.93 |
| 2026-01-01 | 04:00 | 4.58 |
| 2026-01-01 | 04:30 | 5.22 |
| 2026-01-01 | 05:00 | 5.82 |
| 2026-01-01 | 05:30 | 6.33 |
| 2026-01-01 | 06:00 | 6.72 |
| 2026-01-01 | 06:30 | 6.96 |
| 2026-01-01 | 07:00 | 7.02 |
| 2026-01-01 | 07:30 | 6.91 |
| 2026-01-01 | 08:00 | 6.60 |
| 2026-01-01 | 08:30 | 6.12 |
| 2026-01-01 | 09:00 | 5.47 |
| 2026-01-01 | 09:30 | 4.70 |
| 2026-01-01 | 10:00 | 3.84 |
| 2026-01-01 | 10:30 | 2.92 |
| 2026-01-01 | 11:00 | 2.01 |
| 2026-01-01 | 11:30 | 1.13 |
| 2026-01-01 | 12:00 | 0.34 |
| 2026-01-01 | 12:30 | -0.33 |
| 2026-01-01 | 13:00 | -0.84 |
| 2026-01-01 | 13:30 | -1.17 |
| 2026-01-01 | 14:00 | -1.32 |
| 2026-01-01 | 14:30 | -1.27 |
| 2026-01-01 | 15:00 | -1.04 |
| 2026-01-01 | 15:30 | -0.64 |
| 2026-01-01 | 16:00 | -0.12 |
| 2026-01-01 | 16:30 | 0.50 |
| 2026-01-01 | 17:00 | 1.18 |
| 2026-01-01 | 17:30 | 1.87 |
| 2026-01-01 | 18:00 | 2.53 |
| 2026-01-01 | 18:30 | 3.12 |
| 2026-01-01 | 19:00 | 3.62 |
| 2026-01-01 | 19:30 | 3.98 |
| 2026-01-01 | 20:00 | 4.21 |
| 2026-01-01 | 20:30 | 4.29 |
| 2026-01-01 | 21:00 | 4.23 |
| 2026-01-01 | 21:30 | 4.05 |
| 2026-01-01 | 22:00 | 3.76 |
| 2026-01-01 | 22:30 | 3.40 |
| 2026-01-01 | 23:00 | 3.01 |
| 2026-01-01 | 23:30 | 2.61 |
| 2026-01-02 | 00:00 | 2.27 |
| 2026-01-02 | 00:30 | 1.99 |
| 2026-01-02 | 01:00 | 1.83 |
| 2026-01-02 | 01:30 | 1.80 |
| 2026-01-02 | 02:00 | 1.90 |
| 2026-01-02 | 02:30 | 2.16 |

… (6,426 more rows in the original file)

## vessel-register-2026-02-20.csv

[Open the file](inputs/vessel-register-2026-02-20.csv) · CSV table, 23 KB

| vessel\_no | boat\_name | reg\_or\_doc\_no | type | hulls | loa\_ft | beam\_ft | draft\_ft | owner\_stated\_displ\_lb | sling\_card\_no | card\_date | card\_weight\_lb | card\_draft\_ft | owner\_acct | owner\_from | owner\_to |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2874 | Persistence | CF 2298 KP | Cutter | 1 | 43.5 | 13.2 | 7.1 |   | SC-1733 | 06/22/2021 | 30100 | 7.1 | C11962 | 09/2014 |   |
| 3102 | Bonita | CF 2188 VD | Sportfisher | 1 | 31.1 | 11.1 | 3.5 | 9700 | SC-1218 | 07/21/2021 | 11200 | 3.5 | C18513 | 04/2006 |   |
| 3112 | Zephyrine | CF 3030 HY | Ketch | 1 | 37.1 | 11.4 | 5.5 | 12800 | SC-1226 | 09/14/2020 | 14700 | 5.5 | C16699 | 01/2006 |   |
| 3117 | Silver Fathom | 1189586 | Cutter | 1 | 38.8 | 12.8 | 5.5 |   | SC-1470 | 03/18/2024 | 16100 | 5.5 | C11888 | 10/2008 |   |
| 3125 | Painted Fathom | CF 9135 ZV | Motor yacht | 1 | 53.5 | 14.5 | 5.1 | 52200 | SC-1743 | 01/09/2026 | 60000 | 5.1 | C17828 | 10/2006 |   |
| 3129 | Stormglass | CF 2343 WK | Center console | 1 | 22.7 | 8.9 | 2.2 | 3900 |   |   |   |   | C15827 | 12/2012 |   |
| 3139 | Quiet Breeze | CF 6606 ET | Center console | 1 | 22.8 | 9.6 | 2.1 | 4100 | SC-2468 | 01/05/2026 | 4700 | 2.1 | C11471 | 09/2010 |   |
| 3145 | Copper Yonder | 700256 | Catamaran | 2 | 47.2 | 21.9 | 5.1 |   | SC-2070 | 01/23/2026 | 21500 | 5.1 | C11264 | 01/2019 |   |
| 3149 | Evening Lantern | CF 6687 AS | Ketch | 1 | 37.8 | 11.9 | 5.5 | 13200 |   |   |   |   | C12118 | 08/2014 |   |
| 3158 | Summer Beacon | CF 9136 CF | Center console | 1 | 22.1 | 9.2 | 2.2 | 3500 | SC-2225 | 02/09/2026 | 4000 | 2.2 | C14752 | 03/2017 |   |
| 3166 | Distant Swell | CF 3474 CF | Motor yacht | 1 | 73.7 | 18.4 | 6.6 | 130600 |   |   |   |   | C14022 | 01/2017 |   |
| 3172 | Nightjar | 733701 | Ketch | 1 | 51.1 | 14.0 | 7.3 | 30500 | SC-2155 | 09/12/2024 | 35100 | 7.3 | C11084 | 08/2024 |   |
| 3180 | Southern Skerry | 672733 | Ketch | 1 | 39.6 | 12.3 | 6.3 |   | SC-2002 | 01/20/2026 | 18100 | 6.3 | C12859 | 02/2017 |   |
| 3188 | Summer Drifter | 983386 | Trawler | 1 | 48.1 | 15.7 | 5.4 | 39000 |   |   |   |   | C11352 | 04/2022 |   |
| 3191 | Distant Breeze | CF 8770 DD | Center console | 1 | 23.1 | 9.5 | 2.2 |   | SC-2054 | 02/04/2026 | 4700 | 2.2 | C18070 | 08/2016 |   |
| 3202 | Solana | CF 3647 UA | Sloop | 1 | 43.9 | 13.0 | 6.4 | 20900 |   |   |   |   | C18854 | 06/2020 |   |
| 3207 | Silver Osprey | 777270 | Sportfisher | 1 | 40.9 | 13.1 | 4.3 | 23100 | SC-1556 | 12/28/2020 | 26600 | 4.3 | C18925 | 09/2013 |   |
| 3214 | Amber Halyard | CF 4924 PH | Sloop | 1 | 33.3 | 10.9 | 4.5 | 9500 |   |   |   |   | C18273 | 06/2011 |   |
| 3223 | Morning Curlew | CF 6642 SN | Sloop | 1 | 29.7 | 10.2 | 4.1 |   | SC-1846 | 01/06/2026 | 6600 | 4.1 | C11519 | 04/2011 |   |
| 3229 | Winter Kelp | CF 1033 TY | Sloop | 1 | 30.9 | 10.9 | 4.5 | 7000 | SC-2417 | 02/13/2026 | 8000 | 4.5 | C11589 | 11/2024 |   |
| 3236 | Painted Landfall | 1268842 | Sloop | 1 | 46.6 | 14.6 | 6.5 | 24600 | SC-2740 | 01/21/2026 | 28300 | 6.5 | C16685 | 08/2010 |   |
| 3240 | Farallon | CF 8626 YE | Center console | 1 | 20.0 | 9.0 | 2.0 | 2500 | SC-2320 | 01/05/2021 | 2900 | 2.0 | C17971 | 11/2023 |   |
| 3249 | Long Yonder | 748128 | Ketch | 1 | 41.4 | 11.3 | 6.8 | 17100 | SC-2885 | 12/23/2019 | 19700 | 6.8 | C13391 | 04/2008 |   |
| 3255 | Windward Curlew | CF 5251 VR | Sloop | 1 | 32.8 | 11.3 | 5.3 | 8500 |   |   |   |   | C11197 | 12/2015 |   |
| 3265 | Half Kelp | 1128131 | Sportfisher | 1 | 44.9 | 14.0 | 4.6 | 26500 |   |   |   |   | C12687 | 09/2021 |   |
| 3269 | Salt Current | 1098607 | Sportfisher | 1 | 57.6 | 18.4 | 6.4 | 66900 |   |   |   |   | C12171 | 09/2009 |   |
| 3276 | Hollow Tide | CF 2740 VB | Sloop | 1 | 38.8 | 12.9 | 5.8 | 12500 |   |   |   |   | C14737 | 01/2020 |   |
| 3287 | Hollow Breeze | CF 9393 GJ | Cutter | 1 | 36.2 | 12.2 | 5.4 | 10600 | SC-2192 | 08/11/2020 | 12200 | 5.4 | C18032 | 09/2024 |   |
| 3294 | Vagabond | CF 4321 SE | Sloop | 1 | 26.0 | 8.8 | 4.6 | 3800 |   |   |   |   | C16628 | 08/2013 |   |
| 3298 | Southern Compass | CF 3532 YZ | Sloop | 1 | 38.7 | 13.0 | 6.6 | 13700 | SC-1618 | 11/10/2022 | 15700 | 6.6 | C12448 | 08/2008 |   |
| 3308 | Wayfarer | 1054597 | Pilot boat | 1 | 52.7 | 16.1 | 5.5 | 43600 |   |   |   |   | C16816 | 06/2012 |   |
| 3312 | Evening Beacon | CF 8516 SA | Center console | 1 | 21.4 | 8.9 | 2.2 | 2900 | SC-2159 | 01/11/2024 | 3300 | 2.2 | C15040 | 09/2022 |   |
| 3317 | Windward Ember | CF 7316 GL | Sloop | 1 | 40.2 | 12.6 | 6.2 | 16500 | SC-2412 | 05/14/2024 | 19800 | 6.2 | C14077 | 04/2018 |   |
| 3319 | Copper Osprey | CF 2379 JJ | Cutter | 1 | 31.2 | 11.1 | 4.6 | 7500 |   |   |   |   | C13174 | 05/2008 |   |
| 3327 | Southern Reach | 1164778 | Sloop | 1 | 38.2 | 12.8 | 5.3 | 13900 |   |   |   |   | C18303 | 12/2013 |   |
| 3336 | Amber Tide | 619763 | Sloop | 1 | 43.0 | 12.3 | 6.7 | 20300 | SC-2741 | 01/28/2026 | 23300 | 6.7 | C14468 | 02/2007 |   |
| 3336 | Amber Tide | 619763 | Sloop | 1 | 43.0 | 12.3 | 6.7 | 20300 | SC-2741 | 01/28/2026 | 23300 | 6.7 | C12193 | 02/2007 |   |
| 3343 | Second Breeze | CF 7846 JX | Sportfisher | 1 | 40.4 | 12.2 | 4.2 | 21700 |   |   |   |   | C18832 | 12/2015 |   |
| 3346 | Leeward Harbor | 817985 | Sloop | 1 | 41.3 | 12.5 | 6.3 | 17200 | SC-2124 | 04/12/2021 | 19800 | 6.3 | C13114 | 05/2025 |   |
| 3353 | Stargazer | CF 4106 UT | Sloop | 1 | 31.3 | 10.5 | 5.4 | 7300 | SC-2015 | 12/17/2019 | 8400 | 5.4 | C11941 | 11/2022 |   |
| 3360 | Morning Heron | 827747 | Sportfisher | 1 | 44.4 | 14.4 | 5.0 | 25800 |   |   |   |   | C15814 | 04/2021 |   |
| 3369 | Painted Yonder | CF 5189 RF | Center console | 1 | 19.2 | 8.3 | 2.1 | 2300 | SC-2462 | 03/01/2019 | 2600 | 2.1 | C16440 | 09/2007 |   |
| 3377 | Second Heron | CF 3583 JS | Sportfisher | 1 | 32.8 | 11.2 | 3.9 | 10900 | SC-1845 | 01/07/2026 | 12500 | 3.9 | C15271 | 04/2005 | 09/2010 |
| 3377 | Second Heron | CF 3583 JS | Sportfisher | 1 | 32.8 | 11.2 | 3.9 | 10900 | SC-1845 | 01/07/2026 | 12500 | 3.9 | C15589 | 09/2010 |   |
| 3380 | Iron Fathom | 1289998 | Pilot boat | 1 | 56.0 | 16.7 | 5.7 | 50300 | SC-2133 | 07/03/2024 | 57800 | 5.7 | C10281 | 02/2020 |   |
| 3387 | Moonraker | 846232 | Ketch | 1 | 52.1 | 14.2 | 8.3 | 33600 | SC-2183 | 02/17/2026 | 38600 | 8.3 | C12743 | 11/2014 |   |
| 3394 | Silver Reach | CF 3373 BU | Sportfisher | 1 | 53.4 | 16.1 | 5.8 | 52800 | SC-2602 | 01/15/2026 | 60700 | 5.8 | C18482 | 03/2014 |   |
| 3406 | Winter Horizon | CF 4769 CA | Sloop | 1 | 28.7 | 10.1 | 3.9 | 5300 | SC-2404 | 01/28/2026 | 6100 | 3.9 | C16109 | 02/2023 |   |
| 3412 | Steady Osprey | CF 9709 ZH | Sportfisher | 1 | 30.7 | 11.1 | 3.4 | 10000 |   |   |   |   | C10254 | 08/2025 |   |
| 3420 | Ventana | 680180 | Motor yacht | 1 | 44.4 | 12.7 | 4.2 |   | SC-1580 | 01/09/2026 | 33500 | 4.2 | C13562 | 04/2020 |   |
| 3422 | Golden Tern | CF 4250 CX | Sloop | 1 | 37.2 | 12.9 | 6.0 | 11700 | SC-1620 | 01/20/2026 | 13400 | 6.0 | C11193 | 08/2009 | 10/2014 |
| 3422 | Golden Tern | CF 4250 CX | Sloop | 1 | 37.2 | 12.9 | 6.0 | 11700 | SC-1620 | 01/20/2026 | 13400 | 6.0 | C15187 | 10/2014 |   |
| 3429 | Lucky Anchor | CF 5767 UK | Pilot boat | 1 | 56.2 | 15.6 | 5.8 | 59200 | SC-2055 | 02/10/2026 | 68100 | 5.8 | C12141 | 09/2011 |   |
| 3438 | Distant Passage | 1133342 | Trawler | 1 | 47.4 | 15.1 | 5.7 |   | SC-2020 | 01/06/2026 | 35400 | 5.7 | C14601 | 07/2019 |   |
| 3438 | Distant Passage | 1133342 | Trawler | 1 | 47.4 | 15.1 | 5.7 |   | SC-2020 | 01/06/2026 | 35400 | 5.7 | C11679 | 07/2019 |   |
| 3443 | Salt Fathom | CF 3174 XY | Cutter | 1 | 35.0 | 11.9 | 5.9 | 10500 | SC-1330 | 01/12/2026 | 12100 | 5.9 | C16183 | 04/2016 |   |
| 3454 | Southern Heron | CF 5949 ER | Sportfisher | 1 | 28.0 | 10.3 | 3.5 | 6300 | SC-1747 | 11/17/2025 | 7300 | 3.5 | C12180 | 06/2017 |   |
| 3458 | Hollow Sextant | CF 1194 KJ | Center console | 1 | 22.0 | 8.9 | 2.1 | 3600 | SC-1904 | 02/05/2026 | 4100 | 2.1 | C16592 | 10/2011 |   |
| 3467 | Summer Sextant | CF 2668 BZ | Sloop | 1 | 32.1 | 10.6 | 5.5 | 7600 |   |   |   |   | C12639 | 04/2013 |   |

… (151 more rows and more columns in the original file)

## web-brand-sheet-v3.pdf

[Open the file](inputs/web-brand-sheet-v3.pdf) · PDF, 48 KB

```
Roseville Basin
B OAT W O R K S
Web brand sheet, version 3, May 2021. Customer and Marina Sales.
Color
Basin Navy
#12304A
Harbor Orange
#F47B20
Kelp
#2F7F86
Fog
#EEF2F4
Gull
#9AA7B0
Buttons
Request a haul-out
   
Back
Main button: white text on Harbor Orange. One to a screen. Second button: navy outline.
Type
Headings
Source Sans 3 Bold, navy, sentence case
Text
Source Sans 3 Regular, 16 px or larger, navy
Captions, hints and field notes
Source Sans 3 Regular, 13 px, Gull
No web font available
Segoe UI, then Arial
Voice
We talk like the yard does: plain, short, no exclamation marks. "Haul-out", with the hyphen.
"Launch", not "splash". The boat is "she" or goes by her name. We are 140 people and have been
on the basin since 1958, so we do not need to boast.
Logo
Navy on white or on Fog. Clear space the height of the hull on all sides. Not smaller than 120 px
wide.
```

## yardlog-export-2026-02-20.csv

[Open the file](inputs/yardlog-export-2026-02-20.csv) · CSV table, 18 KB

| ref | entered | by | stat | vessel\_no | boat | loa | job | lift | haul\_dt | haul\_tm | haul\_end | bay | launch\_dt | launch\_tm | launch\_end |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| YL-25418 | 12/08/2025 08:20 | SM | DONE | 3139 | Quiet Breeze | 22.8 | BP | 2 | 01/05/2026 | 0700 | 0800 | A1 | 01/08/2026 | 0700 | 0800 |
| YL-25424 | 12/10/2025 07:39 | GM | DONE | 4280 | Little Plover | 22.9 | SS | 2 | 01/05/2026 | 0930 | 1130 | SLINGS |   |   |   |
| YL-25431 | 12/12/2025 12:23 | GM | DONE | 3732 | Second Sextant | 42.2 | RS | 2 | 01/05/2026 | 1230 | 1330 | B3 | 01/10/2026 | 0800 | 0900 |
| YL-25420 | 12/09/2025 09:32 | GM | DONE | 4397 | Northern Plover | 44.5 | SS | 1 | 01/05/2026 | 1330 | 1530 | SLINGS |   |   |   |
| YL-25423 | 12/09/2025 15:10 | SM | DONE | 3438 | Distant Passage | 47.4 | BP | 2 | 01/06/2026 | 0730 | 0830 | B1 | 01/10/2026 | 0700 | 0800 |
| YL-25425 | 12/10/2025 12:55 | SM | DONE | 3223 | Morning Curlew | 29.7 | SS | 2 | 01/06/2026 | 0830 | 1030 | SLINGS |   |   |   |
| YL-25426 | 12/11/2025 07:58 | GM | DONE | 4075 | Windward Halyard | 43.1 | RS | 2 | 01/06/2026 | 1030 | 1130 | B2 | 01/13/2026 | 0700 | 0800 |
| YL-25427 | 12/11/2025 13:54 | GM | DONE | 3882 | Northern Cormorant | 35.0 | SS | 2 | 01/06/2026 | 1300 | 1500 | SLINGS |   |   |   |
| YL-25430 | 12/12/2025 07:27 | SM | DONE | 3647 | Copper Pelican | 29.6 | BP | 2 | 01/07/2026 | 0730 | 0830 | A2 | 01/10/2026 | 0900 | 1000 |
| YL-25436 | 12/15/2025 16:32 | SM | DONE | 3377 | Second Heron | 32.8 | BP | 2 | 01/07/2026 | 1000 | 1100 | A3 | 01/10/2026 | 1000 | 1100 |
| YL-25433 | 12/12/2025 16:48 | SM | DONE | 3753 | Encore | 42.5 | BP | 2 | 01/07/2026 | 1400 | 1500 | B4 | 01/14/2026 | 0700 | 0800 |
| YL-25434 | 12/15/2025 10:41 | SM | DONE | 3711 | Windrose | 31.0 | BP | 2 | 01/08/2026 | 0930 | 1030 | A1 | 01/13/2026 | 0930 | 1030 |
| YL-25438 | 12/16/2025 13:19 | GM | DONE | 3905 | Lucky Kelp | 38.9 | BP | 2 | 01/08/2026 | 1230 | 1330 | A4 | 01/14/2026 | 0800 | 0900 |
| YL-25440 | 12/17/2025 11:09 | GM | DONE | 3888 | Winter Anchor | 39.3 | SS | 2 | 01/08/2026 | 1330 | 1530 | SLINGS |   |   |   |
| YL-25446 | 12/19/2025 08:30 | SM | DONE | 3125 | Painted Fathom | 53.5 | RS | 2 | 01/09/2026 | 0700 | 0830 | B5 | 01/16/2026 | 0800 | 0930 |
| YL-25448 | 12/19/2025 12:51 | GM | DONE | 4015 | Long Skerry | 33.8 | BP | 2 | 01/09/2026 | 1000 | 1100 | A5 | 01/14/2026 | 1000 | 1100 |
| YL-25449 | 12/22/2025 09:51 | GM | DONE | 4406 | Steady Anchor | 42.5 | RS | 2 | 01/09/2026 | 1230 | 1330 | B6 | 01/16/2026 | 0930 | 1030 |
| YL-25451 | 12/22/2025 13:42 | GM | DONE | 3420 | Ventana | 44.4 | SS | 2 | 01/09/2026 | 1330 | 1530 | SLINGS |   |   |   |
| YL-25421 | 12/09/2025 13:32 | GM | DONE | 3443 | Salt Fathom | 35.0 | BC | 2 | 01/12/2026 | 0700 | 0800 | A2 | 01/24/2026 | 0800 | 0900 |
| YL-25432 | 12/12/2025 12:42 | SM | DONE | 4140 | Pescadero | 41.8 | SS | 1 | 01/12/2026 | 0800 | 1000 | SLINGS |   |   |   |
| YL-25435 | 12/15/2025 13:06 | SM | DONE | 3360 | Morning Heron | 44.4 | BP | 2 | 01/12/2026 | 1030 | 1130 | B1 | 01/16/2026 | 0700 | 0800 |
| YL-25442 | 12/18/2025 07:08 | GM | CXL | 3117 | Silver Fathom | 38.8 | SS | 2 | 01/12/2026 | 1230 | 1430 | SLINGS |   |   |   |
| YL-25452 | 12/23/2025 07:05 | GM | DONE | 3657 | Blue Harbor | 34.8 | RS | 2 | 01/12/2026 | 1300 | 1400 | A3 | 01/16/2026 | 1030 | 1130 |
| YL-25428 | 12/11/2025 16:07 | SM | DONE | 4089 | Zanzibar | 66.2 | BP | 1 | 01/13/2026 | 0800 | 0930 | C1 | 01/21/2026 | 0700 | 0830 |
| YL-25455 | 12/24/2025 07:26 | SM | DONE | 4328 | Steady Drifter | 38.8 | BP | 1 | 01/13/2026 | 1030 | 1130 | A7 | 01/16/2026 | 1230 | 1330 |
| YL-25450 | 12/22/2025 12:11 | SM | DONE | 4292 | Summer Curlew | 41.3 | BP | 1 | 01/13/2026 | 1300 | 1400 | A1 | 01/17/2026 | 0700 | 0800 |
| YL-25445 | 12/19/2025 07:54 | SM | DONE | 4337 | Copper Compass | 46.9 | BP | 1 | 01/14/2026 | 0900 | 1000 | B3+B4 | 01/21/2026 | 0930 | 1030 |
| YL-25459 | 12/24/2025 12:07 | SM | DONE | 4057 | Copper Cormorant | 30.2 | BP | 1 | 01/14/2026 | 1400 | 1500 | A4 | 01/17/2026 | 0800 | 0900 |
| YL-25454 | 12/23/2025 11:40 | SM | DONE | 4360 | Painted Passage | 38.0 | BP | 2 | 01/15/2026 | 0700 | 0800 | A5 | 01/21/2026 | 1230 | 1330 |
| YL-25453 | 12/23/2025 07:15 | SM | DONE | 4201 | Steady Albacore | 42.0 | BP | 2 | 01/15/2026 | 0930 | 1030 | A6 | 01/22/2026 | 0700 | 0800 |
| YL-25456 | 12/24/2025 08:57 | SM | DONE | 3394 | Silver Reach | 53.4 | BP | 1 | 01/15/2026 | 1300 | 1430 | B2 | 01/22/2026 | 0800 | 0930 |
| YL-25461 | 12/25/2025 07:05 | GM | DONE | 3695 | Summer Skerry | 31.8 | BP | 2 | 01/16/2026 | 1330 | 1430 | A7 | 01/22/2026 | 1030 | 1130 |
| YL-25419 | 12/09/2025 09:13 | SM | DONE | 3422 | Golden Tern | 37.2 | RS | 2 | 01/20/2026 | 0730 | 0830 | A1 | 01/24/2026 | 0700 | 0800 |
| YL-25429 | 12/11/2025 16:45 | SM | DONE | 3180 | Southern Skerry | 39.6 | BP | 2 | 01/20/2026 | 0930 | 1030 | A3 | 01/24/2026 | 0900 | 1000 |
| YL-25437 | 12/16/2025 10:56 | SM | DONE | 3492 | Western Sextant | 20.4 | SS | 2 | 01/20/2026 | 1230 | 1430 | SLINGS |   |   |   |
| YL-25444 | 12/18/2025 15:26 | SM | DONE | 3798 | Steady Breeze | 26.8 | RS | 2 | 01/21/2026 | 0830 | 0930 | A4 | 01/27/2026 | 0700 | 0800 |
| YL-25443 | 12/18/2025 15:16 | SM | DONE | 3236 | Painted Landfall | 46.6 | BP | 2 | 01/21/2026 | 1030 | 1130 | B1 | 01/27/2026 | 0800 | 0900 |
| YL-25458 | 12/24/2025 09:39 | SM | DONE | 3559 | Silver Heron | 37.4 | BC | 2 | 01/21/2026 | 1330 | 1430 | A5 | 02/03/2026 | 0800 | 0900 |
| YL-25457 | 12/24/2025 09:01 | SM | DONE | 3628 | Steady Skerry | 19.4 | RS | 2 | 01/22/2026 | 0930 | 1030 | A6F | 01/28/2026 | 0830 | 0930 |
| YL-25463 | 12/25/2025 09:46 | SM | DONE | 3664 | Hollow Petrel | 60.5 | BP | 1 | 01/22/2026 | 1230 | 1400 | B2 | 01/29/2026 | 0700 | 0830 |
| YL-25460 | 12/24/2025 16:02 | SM | DONE | 3145 | Copper Yonder | 47.2 | BC | 1 | 01/23/2026 | 0700 | 0800 | B3+B4 | 02/07/2026 | 0700 | 0800 |
| YL-25464 | 12/25/2025 09:59 | SM | DONE | 3467 | Summer Sextant | 32.1 | RS | 2 | 01/23/2026 | 0900 | 1000 | A8 | 01/29/2026 | 0930 | 1030 |
| YL-25465 | 12/25/2025 11:15 | SM | DONE | 4028 | Summer Horizon | 35.2 | RS | 2 | 01/23/2026 | 1230 | 1330 | A7 | 01/29/2026 | 0830 | 0930 |
| YL-25422 | 12/09/2025 14:02 | SM | DONE | 3531 | Iron Osprey | 38.5 | RS | 2 | 01/26/2026 | 0700 | 0800 | A1 | 01/30/2026 | 0700 | 0800 |
| YL-25441 | 12/17/2025 16:49 | GM | DONE | 3930 | Amber Lantern | 43.6 | SS | 2 | 01/26/2026 | 0800 | 1000 | SLINGS |   |   |   |
| YL-25462 | 12/25/2025 08:33 | SM | DONE | 3202 | Solana | 43.9 | BP | 1 | 01/26/2026 | 1000 | 1100 | B5 | 01/30/2026 | 0800 | 0900 |
| YL-25466 | 12/25/2025 11:30 | SM | DONE | 3572 | Golden Halyard | 50.0 | BC | 1 | 01/26/2026 | 1300 | 1430 | B6 | 02/10/2026 | 0700 | 0830 |
| YL-25467 | 12/25/2025 12:38 | SM | DONE | 3255 | Windward Curlew | 32.8 | RS | 2 | 01/27/2026 | 0900 | 1000 | A2 | 01/31/2026 | 0700 | 0800 |
| YL-25469 | 12/26/2025 14:02 | GM | DONE | 3933 | Steady Heron | 22.5 | BP | 2 | 01/27/2026 | 1300 | 1400 | A6R | 01/30/2026 | 0900 | 1000 |
| YL-25447 | 12/19/2025 12:13 | SM | DONE | 3336 | Amber Tide | 43.0 | BP | 2 | 01/28/2026 | 0730 | 0830 | B1 | 02/03/2026 | 0700 | 0800 |
| YL-25474 | 12/29/2025 13:15 | SM | DONE | 3406 | Winter Horizon | 28.7 | BP | 2 | 01/28/2026 | 0930 | 1030 | A3 | 01/31/2026 | 0800 | 0900 |
| YL-25472 | 12/29/2025 10:02 | GM | DONE | 4260 | Pacific Pelican | 21.4 | BC | 2 | 01/28/2026 | 1300 | 1400 | A6F | 02/10/2026 | 0830 | 0930 |
| YL-25475 | 12/30/2025 16:14 | SM | CXL | 3312 | Evening Beacon | 21.4 | BC | 2 | 01/29/2026 | 1030 | 1130 | A7F | 02/11/2026 | 0700 | 0800 |
| YL-25487 | 01/05/2026 13:33 | SM | DONE | 3924 | Saltbox | 40.0 | RS | 1 | 01/29/2026 | 1030 | 1130 | A7 | 02/05/2026 | 0830 | 0930 |
| YL-25470 | 12/29/2025 07:24 | SM | DONE | 4007 | Golden Yonder | 63.4 | BP | 1 | 01/29/2026 | 1300 | 1430 | B2 | 02/05/2026 | 0700 | 0830 |
| YL-25477 | 12/31/2025 11:45 | SM | CXL | 3915 | Painted Cormorant | 60.1 | BP | 1 | 01/30/2026 | 1000 | 1130 | B5 | 02/06/2026 | 1000 | 1130 |
| YL-25480 | 12/31/2025 16:50 | SM | DONE | 4228 | Outer Tide | 42.9 | RS | 1 | 01/30/2026 | 1000 | 1100 | B5 | 02/06/2026 | 1000 | 1100 |
| YL-25473 | 12/29/2025 13:13 | SM | DONE | 3511 | Outer Breeze | 40.9 | RS | 1 | 01/30/2026 | 1400 | 1500 | A4 | 02/06/2026 | 0800 | 0900 |
| YL-25439 | 12/17/2025 07:47 | SM | DONE | 3891 | Steady Fathom | 39.8 | BP | 2 | 02/02/2026 | 0830 | 0930 | A1 | 02/06/2026 | 0700 | 0800 |

… (96 more rows and more columns in the original file)
