# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## activities-finder-meeting-notes.docx

[Open the file](inputs/activities-finder-meeting-notes.docx) · Word document, 40 KB

Project DX-2026-031. Notes by Cheyenne Lane. Newest meeting first. Where the two disagree, April 9 is the one to follow.

#### Thursday, April 9, 2026: wireframe v2 review

Present: Marisol Andrews, Vernon Gomez, Joshua Freeman, Larry Padilla, Samir Wells, Olga Patel, Benjamin Murphy, Cheyenne Lane. Silvia Rahman sent comments ahead.

##### Decided

- Wireframes approved with today's changes. Joshua to send v3 by Friday.

- No price filter. Larry: a lot of the list is under \$50 and people will sort by price anyway. Comes off in v3.

- "Load more" button, 12 activities at a time. No numbered pages.

- How filters combine: pick two types and you see both. Pick a type and a lodge and it has to match both. Same for difficulty and duration.

- Duration choices: under 2 hours, 2 to 4 hours, more than 4 hours. Exactly 2 and exactly 4 go in the middle one.

- Age filter is one number, the youngest person in the group. Show anything they're old enough for. (Junior Naturalist has a top age of 12. Just say so on its page, don't build a rule for it.)

- Desktop list updates as soon as a filter changes. On phones nothing moves until they tap "Show results", and that button carries the count.

- The filters go in the web address, so the front desk can text someone a link. Back button returns people to the list as they left it.

- Tablets: no separate drawing. Cards two across, filters in the same drawer as phones.

- Availability wording. Show "Only N left" at 4 seats or fewer. Do not use Cairn's LIMITED flag for this. Samir: it trips at 20% of capacity, which on the 48-seat boat is 9 seats, and that isn't scarce. HOLD shows as "On hold for weather". Full is "Sold out".

- Sold-out activities stay in the list when someone picks a date, but below everything that still has seats. Larry wants people to see them and try another day. An activity on hold sits with the available ones.

- After the online cutoff has passed, a departure says "Call to book" with the phone number. The desk can still add people right up to departure.

- Walk-up activities have no seats in Cairn. They say "No reservation needed" and go by season dates and days offered. Cairn has no start times for these either, so editors type those in Drupal from Larry's list.

- Not open yet this season? The card says "Opens" and the date, like "Opens July 1". Nothing inside 14 days but the season is under way: "See dates".

- Sort choices: soonest departure (the one people land on), price low to high, shortest first. Per-boat prices go at the bottom of the price sort, since \$540 a boat isn't comparable to \$84 a person. Ties go alphabetically.

- Larry: weight limit has to be on the card as well as the detail page. Wranglers turn people away at the corral every week and it's miserable for everybody.

- If Cairn is down, people still see every activity with its description, photo and phone number. Just no times, no Book button, and a message. Keep showing the last price we have.

- No photo yet? Use the lodge's default photo. Four are outstanding, Larry has shoots booked for early May.

- We don't ask how many people are coming. Checkout does that.

##### Later, not for this release

- Map view. Guest reviews. Spanish (but keep button and label text translatable so we're not redoing it).

- The other 32 properties. Adding one should be a matter of switching it on, not a code change.

- Signing in, saved favorites, gift cards.

##### To do

| **What**                               | **Who**        | **By**          |
|----------------------------------------|----------------|-----------------|
| Wireframes v3                          | Joshua         | April 10 (done) |
| Final inventory, checked against Cairn | Larry          | April 8 (done)  |
| Cairn API guide and some test data     | Samir          | April 13        |
| Q1 browser export                      | Benjamin       | April 13        |
| Specification to Vernon's team         | Marisol's team | April 17        |
| Sprint planning                        | Vernon         | April 20        |

#### Thursday, March 26, 2026: kickoff

Present: Marisol Andrews, Vernon Gomez, Joshua Freeman, Larry Padilla, Samir Wells, Silvia Rahman, Benjamin Murphy, Cheyenne Lane.

- Why we're doing it. Larry: central reservations took about 2,900 calls last summer that were only "what can we do on Tuesday". Guests are looking at PDFs on their phones. He wants those calls down by a third this summer.

- What it is: one page where a guest finds activities by lodge, date, type, difficulty, age, length and price, and a page for each activity. Booking happens at Cairn checkout (book.highplateauresorts.com), where it happens today.

- First release is six properties: Kendrick, Walnut Ridge, Vermilion Point, Chevelon Camp, Paria Landing, Cedar Basin.

- Address is /activities. One activity is /activities/\[lodge\]/\[activity\].

- Who owns which facts. Cairn: name, type, difficulty, length, ages, weight and height limits, waiver, prices, season, departures, seats. Drupal: card summary, long description, photos and alt text, what to bring, meeting point, accessibility, page title and description. Editors don't retype anything Cairn has.

- Samir: our key is limited to 60 requests a minute and the limit is hard. Reuse answers for 5 minutes on departures and an hour on the activity list. A seat count five minutes old is fine because checkout checks again.

- Cairn doesn't hold the seat until checkout opens. If the last seat goes in between, Cairn sends the guest back to us and we have to say something sensible.

- Larry: Paria Landing and Cedar Basin are in Utah and an hour ahead of us all summer. Guests staying on the Arizona side turn up late for the boat every single week. Show the time zone next to departure times at every lodge.

- Some rides and private boats are phone only. Show the number, (928) 555-0142, open 7:00 AM to 8:00 PM Arizona time, every day. Tappable on phones.

- Prices: card shows the adult price. "Free" when it's zero. Say "per boat" when it is.

- Paging: numbered pages, 10 each, to be looked at in wireframes.

- Benjamin wants to know: which filters get used, how often people hit no results, which activities get opened, and how many press Book or Call. He can't follow people into Cairn checkout yet.

- Last July, Things to Do got 61,400 views, and 412 in its busiest hour. Plan for three times that busiest hour.

- Launch Tuesday, June 2. Content freeze May 22. QA gets two weeks, May 11 to 22.

## activities-finder-wireframes-v3.pdf

[Open the file](inputs/activities-finder-wireframes-v3.pdf) · PDF, 83 KB

```
--- page 1 of 5 ---
1. Finder, large screen
Activities Finder, DX-2026-031
Wireframes v3, April 10, 2026. Joshua Freeman. Sheet 1 of 5
Parts
A1
Page heading and intro
A2
Lodge
A3
Date
A4
Type
A5
Difficulty
A6
Youngest person's age
A7
Duration
A8
Number of results
A9
Filters in use, and Clear all
A10
Sort
A11
Activity card
A12
Departure line and availability
A13
Price and button
A14
Load more
Drawn at 1440 px wide, as it looks on Wednesday, June
10 at 4:00 PM Arizona time with Easy and Moderate
picked.
Header and footer are the standard site ones.
Changes since v2: price filter removed, page numbers
replaced by Load more, weight limit added to card.
High Plateau Parks & Resorts
Lodges
Activities
Dining
Plan your trip
Book a room
Home  /  Activities
Find something to do
Hikes, rides, boats and stars at six of our lodges.
Filters
Lodge
All lodges
Date
mm/dd/yyyy
Type
Guided hikes
Horse & mule rides
River & lake
Scenic tours
Biking
Night sky
Kids & family
Difficulty
Easy
Moderate
Strenuous
Very strenuous
Youngest person's age
-
+
Duration
Under 2 hours
2 to 4 hours
More than 4 hours
31 activities
Sort by
Soonest departure
Easy   x
Moderate   x
Clear all
Kendrick Lodge
Dark Sky Telescope Night
1 hr 30 min  |  Easy  |  Ages 5+
Today, 8:30 PM MST
Available
$32
See times
Vermilion Point Lodge
Guided Trout Fishing, Private Boat
8 hr  |  Moderate  |  Ages 8+
Thu, Jun 11, 6:00 AM MST
Available
$620 per boat
Call to book
Paria Landing Resort & Marina
Guided Paddleboard Morning
2 hr  |  Moderate  |  Ages 10+
Weight limit 250 lb
Thu, Jun 11, 7:30 AM MDT
Only 2 left
$79
See times
Paria Landing Resort & Marina
Private Pontoon with Captain
4 hr  |  Easy  |  All ages
Thu, Jun 11, 8:00 AM MDT
Available
$540 per boat
Call to book
Paria Landing Resort & Marina
Dinosaur Tracks 4x4 Tour
3 hr 30 min  |  Moderate  |  Ages 6+
Thu, Jun 11, 8:30 AM MDT
Available
$109
See times
Vermilion Point Lodge
Glen Canyon Half-Day Float Trip
4 hr 30 min  |  Easy  |  Ages 4+
Thu, Jun 11, 7:30 AM MST
Available
$139
See times
two more rows of cards
Load more activities
Showing 12 of 31
A1
A2
A3
A4
A5
A6
A7
A8
A9
A10
A11
A12
A13
A14

--- page 2 of 5 ---
2. Finder, small screen
Activities Finder, DX-2026-031
Wireframes v3, April 10, 2026. Joshua Freeman. Sheet 2 of 5
Parts
A1
Page heading and intro
A8
Number of results
A9
Filters in use, and Clear all
A10
Sort
A11
Activity card
A14
Load more
A15
Filters button with count of filters in use
A16
Filter drawer
A17
Close
A18
Show results
A19
Clear all, in drawer
Drawn at 390 px wide.
Left: list at the top. Middle: end of the first 12. Right:
drawer open, scrolled so every filter shows. On a phone
the drawer fills the screen and scrolls; the bottom bar
stays put.
Medium screens use this drawer with cards two across.
No separate drawing.
High Plateau
Menu
Home  /  Activities
Find something to do
Hikes, rides, boats and stars at six of our lodges.
Filters (2)
Soonest departure
31 activities
Easy   x
Moderate   x
Clear all
Kendrick Lodge
Dark Sky Telescope Night
1 hr 30 min  |  Easy  |  Ages 5+
Today, 8:30 PM MST
Available
$32
See times
Vermilion Point Lodge
Guided Trout Fishing, Private Boat
8 hr  |  Moderate  |  Ages 8+
Thu, Jun 11, 6:00 AM MST
Available
$620 per boat
Call to book
High Plateau
Menu
Chevelon Camp
Fishing Pond Hour
1 hr  |  Easy  |  Ages 3+
Thu, Jun 11, 9:00 AM MST
No reservation needed
$15
See details
Kendrick Lodge
Junior Naturalist Morning
2 hr  |  Easy  |  Ages 5+
Thu, Jun 11, 9:00 AM MST
Available
$28
See times
Load more activities
Showing 12 of 31
Site footer
Filters
Close  x
Lodge
All lodges
Date
mm/dd/yyyy
Type
Guided hikes
Horse & mule rides
River & lake
Scenic tours
Biking
Night sky
Kids & family
Difficulty
Easy
Moderate
Strenuous
Very strenuous
Youngest person's age
-
+
Duration
Under 2 hours
2 to 4 hours
More than 4 hours
Clear all
Show 31 activities
A1
A15
A10
A8
A9
A11
A14
A16
A17
A19
A18

--- page 3 of 5 ---
3. Activity page, large screen
Activities Finder, DX-2026-031
Wireframes v3, April 10, 2026. Joshua Freeman. Sheet 3 of 5
Parts
B1
Breadcrumb
B2
Photos
B3
Title, lodge and summary
B4
Facts
B5
Price
B6
Days: seven at a time, with earlier and later
B7
Departures for the day picked
B8
Book button
B9
Phone line
B10
About this activity
B11
Before you go: what to bring, meeting point
B12
Accessibility
B13
Cancellation policy (shared text block)
B14
More at this lodge: three cards
Drawn at 1440 px wide, as it looks on Friday, June 12 at
6:30 AM Utah time.
The booking box stays in view while the page scrolls.
High Plateau Parks & Resorts
Lodges
Activities
Dining
Plan your trip
Book a room
Home  /  Activities  /  Paria Landing Resort & Marina  /  Navajo Canyon Boat Cruise
Paria Landing Resort & Marina
Navajo Canyon Boat Cruise
Glide between striped walls on a shaded double-deck boat.
Duration
2 hr 30 min
Difficulty
Easy
Ages
All ages
Weight limit
None
Height limit
None
Waiver
Not needed
Season
Apr 1 to Oct 31, 2026
Offered
Daily
About this activity
Before you go
Bring: Sunglasses, light jacket
Meet at: Marina, Dock B
Accessibility
Lower deck and restroom accessible.
Cancellation policy
+
More at Paria Landing
Sunset Dinner Cruise
2 hr 15 min |  Easy
$118
Dinosaur Tracks 4x4 Tour
3 hr 30 min |  Moderate
$109
Toadstool Hoodoos Walk
2 hr  |  Easy
$42
$84
adult
$56 child
Pick a day
Earlier    Later
Fri
Jun
12
Sat
Jun
13
Sun
Jun
14
Mon
Jun
15
Tue
Jun
16
Wed
Jun
17
Thu
Jun
18
Friday, June 12
Times are Utah time (MDT)
9:00 AM MDT
Available
Call to book
12:30 PM MDT
Available
Book
4:00 PM MDT
Only 3 left
Book
Book
Questions? Call (928) 555-0142
7:00 AM to 8:00 PM Arizona time, every day
You will finish booking on our secure checkout page.
B1
B2
B3
B4
B5
B6
B7
B8
B9
B10
B11
B12
B13
B14

--- page 4 of 5 ---
4. Activity page, small screen
Activities Finder, DX-2026-031
Wireframes v3, April 10, 2026. Joshua Freeman. Sheet 4 of 5
Parts
B2
Photos
B3
Title, lodge and summary
B4
Facts
B5
Price
B6
Days: seven at a time
B7
Departures for the day picked
B8
Book button
B9
Phone line
B10
About this activity
B11
Before you go
B12
Accessibility
B13
Cancellation policy
B14
More at this lodge
B15
Bottom bar: price and See times
Drawn at 390 px wide. One page shown in three pieces,
top to bottom.
Breadcrumb shortens to a link back to the list.
Bottom bar shows only while the departures are out of
view.
High Plateau
Menu
High Plateau
Menu
High Plateau
Menu
<  All activities
Paria Landing Resort & Marina
Navajo Canyon Boat Cruise
Glide between striped walls on a shaded double-deck
boat.
Duration
2 hr 30 min
Difficulty
Easy
Ages
All ages
Weight limit
None
Height limit
None
Waiver
Not needed
Season
Apr 1 to Oct 31, 2026
Offered
Daily
$84
adult
$56 child
See times
$84
adult
$56 child
Pick a day
Earlier    Later
Fri
12
Sat
13
Sun
14
Mon
15
Tue
16
Wed
17
Thu
18
Friday, June 12
Times are Utah time (MDT)
9:00 AM MDT
Available
Book
12:30 PM MDT
Available
Book
4:00 PM MDT
Only 3 left
Book
Questions? Call (928) 555-0142
7:00 AM to 8:00 PM Arizona time, every day
About this activity
Before you go
Bring: Sunglasses, light jacket
Meet at: Marina, Dock B
Accessibility
Lower deck and restroom accessible.
Cancellation policy
+
More at Paria Landing
Sunset Dinner Cruise
2 hr 15 min |  Easy
$118
Dinosaur Tracks 4x4 Tour
3 hr 30 min |  Moderate
$109
Toadstool Hoodoos Walk
2 hr  |  Easy
$42
Site footer
B2
B3
B4
B15
B5
B6
B7
B8
B9
B10
B11
B12
B13
B14

--- page 5 of 5 ---
5. Card states and messages
Activities Finder, DX-2026-031
Wireframes v3, April 10, 2026. Joshua Freeman. Sheet 5 of 5
Parts
C1
Few seats left
C2
Sold out on the date picked
C3
On hold for weather
C4
Past the online cutoff
C5
No reservation needed
C6
Not open yet this season
C7
Nothing in the next 14 days
C8
Loading
C9
No results
C10
Cairn not answering
C11
Back from checkout without a booking
Gray message boxes show where each message goes.
Wording to be written in the specification.
C2 and C3 are shown with a date picked; the departure
line then lists that day's times.
Paria Landing Resort & Marina
Navajo Canyon Boat Cruise
2 hr 30 min  |  Easy  |  All ages
Fri, Jun 12, 4:00 PM MDT
Only 3 left
$84
See times
C1
Paria Landing Resort & Marina
Sunset Dinner Cruise
2 hr 15 min  |  Easy  |  All ages
Sat, Jun 13, 6:30 PM MDT
Sold out
$118
See times
C2
Paria Landing Resort & Marina
Guided Paddleboard Morning
2 hr  |  Moderate  |  Ages 10+
Weight limit 250 lb
Fri, Jun 12, 7:30 AM MDT
On hold for weather
$79
See times
C3
Walnut Ridge Inn
Cliff Dwellers Walk
1 hr 30 min  |  Moderate  |  Ages 6+
Today, 10:00 AM MST
Call to book
$38
Call to book
C4
Chevelon Camp
Fishing Pond Hour
1 hr  |  Easy  |  Ages 3+
Today, 9:00, 10:00, 11:00 AM MST
No reservation needed
$15
See details
C5
Cedar Basin Lodge
Rim to Meadow Mountain Bike
Descent
4 hr  |  Very strenuous  |  Ages 14+
Weight limit 250 lb
Opens July 1
$135
See details
C6
Walnut Ridge Inn
Full Moon Canyon Rim Walk
1 hr 45 min  |  Moderate  |  Ages 8+
See dates
$36
See dates
C7
C8
[No results heading]
[What to try next]
Clear all filters
C9
[Times are not showing]
[What still works, and the phone number]
Sits above the list or the booking box.
Cards keep photo, facts, last price, phone.
C10
[Why they are back here]
[What to do next. Three versions:
soldout, expired, cancelled]
Sits at the top of the booking box.
C11
C9 replaces the card grid. The number of results reads "0 activities".
```

## activity-inventory\_2026-04-08.xlsx

[Open the file](inputs/activity-inventory_2026-04-08.xlsx) · Excel workbook, 18 KB

**Sheet: Activities**

| Activity inventory: phase one properties |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Larry Padilla, Activities &amp; Tours. Checked against Cairn April 8, 2026. Only rows marked Live go on the site. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cairn code | Activity title | Property | Type | Difficulty | Duration (min) | Min age | Max weight (lb) | Min height (in) | Adult price | Child price | Priced | Season start | Season end | Days | Departure times (property local) |
| KEN-H01 | Aspen Loop Nature Walk | Kendrick Lodge | Guided hikes | Easy | 75 | 0 |   |   | 0 | 0 | Per person | 2026-05-15 | 2026-10-18 | Daily | 9:00 AM |
| KEN-H02 | Kendrick Summit Guided Hike | Kendrick Lodge | Guided hikes | Very strenuous | 420 | 12 |   |   | 95 | 75 | Per person | 2026-06-01 | 2026-10-04 | Tue Thu Sat | 6:30 AM |
| KEN-H03 | Lava Tube Guided Hike | Kendrick Lodge | Guided hikes | Moderate | 150 | 7 |   |   | 48 | 36 | Per person | 2026-05-15 | 2026-10-18 | Daily | 9:30 AM; 1:30 PM |
| KEN-R01 | Ponderosa Two-Hour Trail Ride | Kendrick Lodge | Horse &amp; mule rides | Moderate | 120 | 8 | 225 | 48 | 98 | 98 | Per person | 2026-05-15 | 2026-10-18 | Daily | 8:00 AM; 10:30 AM; 2:00 PM |
| KEN-R02 | Half-Day Meadow Ride and Cookout | Kendrick Lodge | Horse &amp; mule rides | Strenuous | 270 | 10 | 225 | 48 | 185 | 165 | Per person | 2026-06-01 | 2026-09-27 | Mon Wed Fri | 7:30 AM |
| KEN-N01 | Dark Sky Telescope Night | Kendrick Lodge | Night sky | Easy | 90 | 5 |   |   | 32 | 20 | Per person | 2026-05-15 | 2026-10-18 | Wed Fri Sat | 8:30 PM |
| KEN-B01 | Lava Field E-Bike Tour | Kendrick Lodge | Biking | Moderate | 180 | 14 | 250 | 60 | 115 | 95 | Per person | 2026-05-15 | 2026-10-18 | Daily | 9:00 AM; 1:00 PM |
| KEN-F01 | Junior Naturalist Morning | Kendrick Lodge | Kids &amp; family | Easy | 120 | 5 |   |   | 28 | 28 | Per person | 2026-06-08 | 2026-08-14 | Mon Tue Wed Thu Fri | 9:00 AM |
| KEN-H04 | Winter Snowshoe Walk | Kendrick Lodge | Guided hikes | Moderate | 120 | 8 |   |   | 45 | 35 | Per person | 2026-12-12 | 2027-03-14 | Sat Sun | 10:00 AM |
| WAL-T01 | Walnut Ridge Van Tour | Walnut Ridge Inn | Scenic tours | Easy | 180 | 0 |   |   | 72 | 48 | Per person | 2026-04-01 | 2026-11-30 | Daily | 9:00 AM; 1:30 PM |
| WAL-H01 | Cliff Dwellers Walk | Walnut Ridge Inn | Guided hikes | Moderate | 90 | 6 |   |   | 38 | 28 | Per person | 2026-04-01 | 2026-11-15 | Daily | 10:00 AM; 2:00 PM |
| WAL-B01 | Route 66 Railroad Town Bike Ramble | Walnut Ridge Inn | Biking | Easy | 150 | 12 | 250 | 58 | 65 | 50 | Per person | 2026-04-15 | 2026-10-31 | Thu Fri Sat Sun | 9:30 AM |
| WAL-N01 | Full Moon Canyon Rim Walk | Walnut Ridge Inn | Night sky | Moderate | 105 | 8 |   |   | 36 | 26 | Per person | 2026-05-01 | 2026-10-27 | See notes | Varies |
| WAL-F01 | Archaeology Dig for Kids | Walnut Ridge Inn | Kids &amp; family | Easy | 90 | 6 |   |   | 24 | 24 | Per person | 2026-06-08 | 2026-08-14 | Tue Thu | 10:00 AM |
| WAL-T02 | Winery and Canyon Tour | Walnut Ridge Inn | Scenic tours | Easy | 360 | 21 |   |   | 165 |   | Per person | 2026-04-03 | 2026-10-30 | Fri Sat | 11:00 AM |
| VRM-W01 | Glen Canyon Half-Day Float Trip | Vermilion Point Lodge | River &amp; lake | Easy | 270 | 4 |   |   | 139 | 119 | Per person | 2026-04-01 | 2026-10-31 | Daily | 7:30 AM; 1:00 PM |
| VRM-W02 | Kayak the Bend | Vermilion Point Lodge | River &amp; lake | Strenuous | 300 | 12 | 240 |   | 129 | 109 | Per person | 2026-04-15 | 2026-10-15 | Daily | 7:00 AM |
| VRM-W03 | Guided Trout Fishing, Private Boat | Vermilion Point Lodge | River &amp; lake | Moderate | 480 | 8 |   |   | 620 |   | Per boat | 2026-03-01 | 2026-11-30 | Daily | 6:00 AM |
| VRM-H01 | Vermilion Cliffs Sunrise Photography Walk with Local Guide | Vermilion Point Lodge | Guided hikes | Moderate | 150 | 10 |   |   | 68 | 48 | Per person | 2026-04-01 | 2026-10-31 | Mon Wed Fri Sun | 5:00 AM |
| VRM-H02 | Slot Canyon Scramble | Vermilion Point Lodge | Guided hikes | Very strenuous | 330 | 14 | 230 |   | 145 | 125 | Per person | 2026-04-01 | 2026-10-31 | Daily | 7:00 AM |
| VRM-T01 | Condor Viewing at the Bridge | Vermilion Point Lodge | Scenic tours | Easy | 60 | 0 |   |   | 0 | 0 | Per person | 2026-04-01 | 2026-10-31 | Sat Sun | 11:00 AM |
| VRM-N01 | Stars over the Cliffs | Vermilion Point Lodge | Night sky | Easy | 75 | 0 |   |   | 18 | 0 | Per person | 2026-04-03 | 2026-10-31 | Fri Sat | 8:45 PM |
| VRM-R01 | Canyon Rim Mule Ride | Vermilion Point Lodge | Horse &amp; mule rides | Strenuous | 180 | 10 | 200 | 57 | 159 | 159 | Per person | 2026-05-01 | 2026-10-15 | Daily | 8:00 AM; 12:30 PM |
| CHV-F01 | Fishing Pond Hour | Chevelon Camp | Kids &amp; family | Easy | 60 | 3 |   |   | 15 | 15 | Per person | 2026-05-22 | 2026-09-07 | Daily | 9:00 AM; 10:00 AM; 11:00 AM |
| CHV-H01 | Rim Lakes Guided Hike | Chevelon Camp | Guided hikes | Moderate | 240 | 8 |   |   | 62 | 46 | Per person | 2026-05-22 | 2026-10-11 | Wed Fri Sun | 8:30 AM |
| CHV-H02 | Chevelon Canyon Descent | Chevelon Camp | Guided hikes | Strenuous | 360 | 12 |   |   | 88 | 70 | Per person | 2026-06-15 | 2026-09-30 | Tue Sat | 7:00 AM |
| CHV-R01 | Pony Rides for Little Ones | Chevelon Camp | Horse &amp; mule rides | Easy | 20 | 3 | 75 |   | 20 | 20 | Per person | 2026-05-22 | 2026-09-07 | Sat Sun | 10:00 AM to 12:00 PM |
| CHV-B01 | Forest Road Gravel Ride | Chevelon Camp | Biking | Strenuous | 210 | 14 | 250 | 60 | 85 | 70 | Per person | 2026-05-22 | 2026-10-11 | Thu Sat | 8:00 AM |
| CHV-N01 | Campfire and Constellations | Chevelon Camp | Night sky | Easy | 90 | 0 |   |   | 0 | 0 | Per person | 2026-05-22 | 2026-10-11 | Fri Sat | 8:15 PM |
| PAR-W01 | Navajo Canyon Boat Cruise | Paria Landing Resort &amp; Marina | River &amp; lake | Easy | 150 | 0 |   |   | 84 | 56 | Per person | 2026-04-01 | 2026-10-31 | Daily | 9:00 AM; 12:30 PM; 4:00 PM |
| PAR-W02 | Sunset Dinner Cruise | Paria Landing Resort &amp; Marina | River &amp; lake | Easy | 135 | 0 |   |   | 118 | 69 | Per person | 2026-05-01 | 2026-10-10 | Tue Thu Fri Sat | 6:30 PM |
| PAR-W03 | Guided Paddleboard Morning | Paria Landing Resort &amp; Marina | River &amp; lake | Moderate | 120 | 10 | 250 |   | 79 | 64 | Per person | 2026-05-15 | 2026-09-30 | Daily | 7:30 AM |
| PAR-W04 | Private Pontoon with Captain | Paria Landing Resort &amp; Marina | River &amp; lake | Easy | 240 | 0 |   |   | 540 |   | Per boat | 2026-04-15 | 2026-10-15 | Daily | 8:00 AM; 1:00 PM |
| PAR-T01 | Dinosaur Tracks 4x4 Tour | Paria Landing Resort &amp; Marina | Scenic tours | Moderate | 210 | 6 |   |   | 109 | 89 | Per person | 2026-04-01 | 2026-10-31 | Daily | 8:30 AM; 2:30 PM |
| PAR-H01 | Toadstool Hoodoos Walk | Paria Landing Resort &amp; Marina | Guided hikes | Easy | 120 | 5 |   |   | 42 | 32 | Per person | 2026-04-01 | 2026-10-31 | Mon Wed Sat | 8:00 AM |
| PAR-F01 | Beach Scavenger Hunt | Paria Landing Resort &amp; Marina | Kids &amp; family | Easy | 60 | 3 |   |   | 0 | 0 | Per person | 2026-06-06 | 2026-08-16 | Daily | 10:00 AM |
| PAR-T02 | Helicopter Canyon Flight | Paria Landing Resort &amp; Marina | Scenic tours | Easy | 35 | 2 | 300 |   | 289 | 289 | Per person | 2025-04-01 | 2025-10-31 | Daily | Hourly |
| CDB-H01 | Bristlecone Trail Walk | Cedar Basin Lodge | Guided hikes | Easy | 75 | 0 |   |   | 0 | 0 | Per person | 2026-06-12 | 2026-10-04 | Mon Wed Fri Sat | 10:00 AM |
| CDB-H02 | Cedar Amphitheater Rim Hike | Cedar Basin Lodge | Guided hikes | Strenuous | 255 | 10 |   |   | 74 | 58 | Per person | 2026-06-12 | 2026-10-04 | Tue Thu Sat | 8:00 AM |
| CDB-R01 | Alpine Meadow Horseback Ride | Cedar Basin Lodge | Horse &amp; mule rides | Moderate | 90 | 7 | 230 | 46 | 82 | 82 | Per person | 2026-06-12 | 2026-09-27 | Daily | 9:00 AM; 11:00 AM; 2:00 PM |
| CDB-B01 | Rim to Meadow Mountain Bike Descent | Cedar Basin Lodge | Biking | Very strenuous | 240 | 14 | 250 | 60 | 135 | 115 | Per person | 2026-07-01 | 2026-09-27 | Fri Sat Sun | 8:30 AM |
| CDB-N01 | Milky Way Photo Workshop | Cedar Basin Lodge | Night sky | Moderate | 195 | 12 |   |   | 95 | 75 | Per person | 2026-06-12 | 2026-09-19 | Fri Sat | 9:00 PM |
| CDB-T01 | Fall Color Wagon Tour | Cedar Basin Lodge | Scenic tours | Easy | 90 | 0 |   |   | 45 | 30 | Per person | 2026-09-12 | 2026-10-04 | Daily | 11:00 AM; 2:00 PM |

… (more columns in the original file)

**Sheet: Properties**

| Code | Property | Location | Time zone | Page address | Default photo |
|---|---|---|---|---|---|
| KEN | Kendrick Lodge | Flagstaff, AZ | America/Phoenix | /lodges/kendrick-lodge | ken\_default.jpg |
| WAL | Walnut Ridge Inn | Flagstaff, AZ | America/Phoenix | /lodges/walnut-ridge-inn | wal\_default.jpg |
| VRM | Vermilion Point Lodge | Marble Canyon, AZ | America/Phoenix | /lodges/vermilion-point-lodge | vrm\_default.jpg |
| CHV | Chevelon Camp | Heber, AZ | America/Phoenix | /lodges/chevelon-camp | chv\_default.jpg |
| PAR | Paria Landing Resort &amp; Marina | Big Water, UT | America/Denver | /lodges/paria-landing | par\_default.jpg |
| CDB | Cedar Basin Lodge | Duck Creek, UT | America/Denver | /lodges/cedar-basin-lodge | cdb\_default.jpg |

**Sheet: Old pages**

| Current address | What it is | Property | Status today |
|---|---|---|---|
| /things-to-do | Things to Do landing page | All | Live |
| /things-to-do/kendrick | Property activity page | Kendrick Lodge | Live |
| /things-to-do/vermilion-point | Property activity page | Vermilion Point Lodge | Live |
| /things-to-do/paria-landing | Property activity page | Paria Landing Resort &amp; Marina | Live |
| /sites/default/files/kendrick-activities-2025.pdf | Activity sheet (PDF) | Kendrick Lodge | Live |
| /sites/default/files/walnut-ridge-activities-2025.pdf | Activity sheet (PDF) | Walnut Ridge Inn | Live |
| /sites/default/files/vermilion-activities-2025.pdf | Activity sheet (PDF) | Vermilion Point Lodge | Live |
| /sites/default/files/chevelon-camp-activities-2025.pdf | Activity sheet (PDF) | Chevelon Camp | Live |
| /sites/default/files/paria-activities-2025\_FINAL.pdf | Activity sheet (PDF) | Paria Landing Resort &amp; Marina | Live |
| /sites/default/files/cedar-basin-activities-2025.pdf | Activity sheet (PDF) | Cedar Basin Lodge | Live |
| /sites/default/files/star-party-calendar-2025.pdf | Night sky calendar (PDF) | All | Live |

## cairn-activities-api-v2.4.pdf

[Open the file](inputs/cairn-activities-api-v2.4.pdf) · PDF, 53 KB

```
--- page 1 of 3 ---
Cairn Reservations, Inc.  Activities API v2.4 partner guide
1
Cairn Reservations
Activities API v2.4: partner guide
Guide revision 2.4.3, February 2026. Read-only access to activities and departures, plus the checkout link. Client:
High Plateau Parks & Resorts (account HPR-0417).
1. Connecting
Item
Value
Base address
https://api.cairnres.com/v2 (live)
https://sandbox.cairnres.com/v2 (test)
Protocol
HTTPS only, TLS 1.2 or 1.3. HTTP/1.1 and HTTP/2. REST with JSON, UTF-8.
Signing in
Send your key in the X-Cairn-Key header on every request. Keys are issued for each client and
environment. Keep the key on your server. Browser (CORS) requests are refused.
Request limit
60 requests per minute per key. Every response has X-RateLimit-Remaining. Over the limit you
get a 429 with Retry-After in seconds.
Usual speed
350 ms median, 1.2 s at the 95th percentile
Maintenance
Sundays, 2:00 to 2:30 AM Arizona time. Requests return 503.
2. List activities
GET /v2/activities?property=PAR&page=1
Returns activities with their rules and prices. Leave out property to get every property on the account. Up to
50 to a page. Inactive activities are left out unless you add includeInactive=true.
Field
Type
Meaning
activityCode
string
Permanent identifier, such as PAR-W01
propertyCode
string
Three letters
name
string
Up to 80 characters
typeCode
string
HIKE, RIDE, WATER, TOUR, BIKE, NIGHT or FAM
difficulty
integer
1 easy, 2 moderate, 3 strenuous, 4 very strenuous
durationMin
integer
Minutes, start to finish
minAge
integer
0 means all ages
maxWeightLb
integer or null
Per guest, dressed and with gear. Null means no limit
minHeightIn
integer or null
Null means no limit
waiverRequired
boolean
Signed at checkout or at the desk
channel
string
WEB: sold online. PHONE: sold by staff only. WALKUP: no reservation
priceBasis
string
PER_PERSON or PER_GROUP
prices[]
array
guestType is ADULT, CHILD or GROUP. amount is an integer in US
cents, before tax
seasonStart, seasonEnd
date
First and last operating day, YYYY-MM-DD

--- page 2 of 3 ---
Cairn Reservations, Inc.  Activities API v2.4 partner guide
2
Field
Type
Meaning
offeredDays[]
array
MON to SUN. Empty when the schedule is irregular; use departures
timeZone
string
IANA name, such as America/Phoenix
active
boolean
updatedAt
date-time
UTC
3. List departures
GET /v2/departures?property=PAR&from=2026-06-12&to=2026-06-25
property, from and to are required. Add activity=PAR-W01 for a single activity. One property per request.
A range covers 14 days at most, counting both ends. Departures are published up to 180 days ahead. WALKUP
activities have no departures.
Field
Type
Meaning
departureId
integer
Needed for the checkout link
activityCode
string
startsAt, endsAt
date-time
Local time at the property, with its UTC offset
status
string
See below
seatsTotal, seatsRemaining
integer
For PER_GROUP activities these count boats or groups
bookingCutoffAt
date-time
Online checkout closes at this time. Staff can book later
Departure status
Status
Meaning
OPEN
Seats available
LIMITED
Seats available, 20% of capacity or less remaining
FULL
No seats remaining
HOLD
Sales paused by the property, usually for weather. May reopen or be cancelled
CANCELLED
Will not run. Cannot be sold
4. Checkout link
Send the guest to Cairn checkout with an ordinary link. Open it in the same tab. Your branded address is
book.highplateauresorts.com. Only WEB departures can be opened this way.
https://book.highplateauresorts.com/checkout?act=PAR-W01
&dep=884216&src=web&return=https%3A%2F%2Fwww.highplateauresorts.com%2F...
Parameter
Required
Meaning
act
Yes
Activity code
dep
Yes
Departure ID
src
Yes
Always web for your website

--- page 3 of 3 ---
Cairn Reservations, Inc.  Activities API v2.4 partner guide
3
Parameter
Required
Meaning
return
Yes
Address to send the guest back to, URL-encoded. Must be on
www.highplateauresorts.com
Checkout collects the number of guests, names, waiver and payment, and shows its own confirmation page.
Seats are held for 10 minutes from the time checkout opens. If the guest comes back without booking,
cairn_result is added to your return address:
cairn_result
Meaning
soldout
The last seat went before checkout opened
expired
The 10-minute hold ran out
cancelled
The guest chose to go back
5. Response codes
Code
Meaning
What to do
200
OK
400
Missing or bad parameter, or a range over 14 days
Correct the request
401
Key missing or wrong
Check the key and environment
404
No such property or activity
429
Over the request limit
Wait the number of seconds in Retry-After
503
Maintenance or outage
Try again after a minute
```

## cairn-sample-responses.json

[Open the file](inputs/cairn-sample-responses.json) · JSON data, 14 KB

```
[
  {
    "request": "GET /v2/activities?property=PAR",
    "status": 200,
    "body": {
      "page": 1,
      "pageSize": 50,
      "totalCount": 7,
      "activities": [
        {
          "activityCode": "PAR-F01",
          "propertyCode": "PAR",
          "name": "Beach Scavenger Hunt",
          "typeCode": "FAM",
          "difficulty": 1,
          "durationMin": 60,
          "minAge": 3,
          "maxWeightLb": null,
          "minHeightIn": null,
          "waiverRequired": false,
          "channel": "WALKUP",
          "priceBasis": "PER_PERSON",
          "prices": [
            {
              "guestType": "ADULT",
              "amount": 0,
              "currency": "USD"
            },
            {
              "guestType": "CHILD",
              "amount": 0,
              "currency": "USD"
            }
          ],
          "seasonStart": "2026-06-06",
          "seasonEnd": "2026-08-16",
          "offeredDays": [
            "MON",
            "TUE",
            "WED",
            "THU",
            "FRI",
            "SAT",
            "SUN"
          ],
          "timeZone": "America/Denver",
          "active": true,
          "updatedAt": "2026-04-08T16:42:10Z"
        },
        {
          "activityCode": "PAR-H01",
          "propertyCode": "PAR",
          "name": "Toadstool Hoodoos Walk",
          "typeCode": "HIKE",
          "difficulty": 1,
          "durationMin": 120,
          "minAge": 5,
          "maxWeightLb": null,
          "minHeightIn": null,
          "waiverRequired": false,
          "channel": "WEB",
          "priceBasis": "PER_PERSON",
          "prices": [
            {
              "guestType": "ADULT",
              "amount": 4200,
              "currency": "USD"
            },
            {
              "guestType": "CHILD",
              "amount": 3200,
              "currency": "USD"
            }
          ],
          "seasonStart": "2026-04-01",
          "seasonEnd": "2026-10-31",
          "offeredDays": [
            "MON",
            "WED",
            "SAT"
          ],
          "timeZone": "America/Denver",
          "active": true,
          "updatedAt": "2026-04-08T16:42:10Z"
        },
        {
          "activityCode": "PAR-T01",
          "propertyCode": "PAR",
          "name": "Dinosaur Tracks 4x4 Tour",
          "typeCode": "TOUR",
          "difficulty": 2,
          "durationMin": 210,
          "minAge": 6,
          "maxWeightLb": null,
          "minHeightIn": null,
          "waiverRequired": false,
          "channel": "WEB",
          "priceBasis": "PER_PERSON",
          "prices": [
            {
              "guestType": "ADULT",
              "amount": 10900,
              "currency": "USD"
            },
            {
              "guestType": "CHILD",
              "amount": 8900,
              "currency": "USD"
            }
          ],
          "seasonStart": "2026-04-01",
          "seasonEnd": "2026-10-31",
          "offeredDays": [
            "MON",
            "TUE",
            "WED",
            "THU",
            "FRI",
            "SAT",
            "SUN"
          ],
          "timeZone": "America/Denver",
          "active": true,
          "updatedAt": "2026-04-08T16:42:10Z"
        },
        {
          "activityCode": "PAR-W01",
          "propertyCode": "PAR",
          "name": "Navajo Canyon Boat Cruise",
          "typeCode": "WATER",
          "difficulty": 1,
          "durationMin": 150,
          "minAge": 0,
          "maxWeightLb": null,
          "minHeightIn": null,
          "waiverRequired": false,
          "channel": "WEB",
          "priceBasis": "PER_PERSON",
          "prices": [
            {
              "guestType": "ADULT",
              "amount": 8400,
              "currency": "USD"
            },
            {
              "guestType": "CHILD",
              "amount": 5600,
              "currency": "USD"
            }
          ],
          "seasonStart": "2026-04-01",
          "seasonEnd": "2026-10-31",
          "offeredDays": [
            "MON",
            "TUE",
            "WED",
            "THU",
            "FRI",
            "SAT",
            "SUN"
          ],
          "timeZone": "America/Denver",
          "active": true,
          "updatedAt": "2026-04-08T16:42:10Z"
        },
        {
          "activityCode": "PAR-W02",
          "propertyCode": "PAR",
          "name": "Sunset Dinner Cruise",
          "typeCode": "WATER",
          "difficulty": 1,
          "durationMin": 135,
          "minAge": 0,
          "maxWeightLb": null,
          "minHeightIn": null,
          "waiverRequired": false,
          "channel": "WEB",
          "priceBasis": "PER_PERSON",
          "prices": [
            {
              "guestType": "ADULT",
              "amount": 11800,
              "currency": "USD"
            },
            {
              "guestType": "CHILD",
              "amount": 6900,
              "currency": "USD"
            }
          ],
          "seasonStart": "2026-05-01",
          "seasonEnd": "2026-10-10",
          "offeredDays": [
            "TUE",
            "THU",
            "FRI",
            "SAT"
          ],
          "timeZone": "America/Denver",
          "active": true,
          "updatedAt": "2026-04-08T16:42:10Z"
        },
        {
          "activityCode": "PAR-W03",
          "propertyCode": "PAR",
          "name": "Guided Paddleboard Morning",
          "typeCode": "WATER",
          "difficulty": 2,
          "durationMin": 120,
          "minAge": 10,
          "maxWeightLb": 250,
          "minHeightIn": null,
          "waiverRequired": true,
          "channel": "WEB",
          "priceBasis": "PER_PERSON",
          "prices": [
            {
              "guestType": "ADULT",
              "amount": 7900,
              "currency": "USD"
            },
            {
              "guestType": "CHILD",
              "amount": 6400,
              "currency": "USD"
            }
          ],
          "seasonStart": "2026-05-15",
          "seasonEnd": "2026-09-30",
          "offeredDays": [
            "MON",
            "TUE",
            "WED",
            "THU",
            "FRI",
            "SAT",
            "SUN"
          ],
          "timeZone": "America/Denver",
          "active": true,
          "updatedAt": "2026-04-08T16:42:10Z"
        },
        {
          "activityCode": "PAR-W04",
          "propertyCode": "PAR",
          "name": "Private Pontoon with Captain",
          "typeCode": "WATER",
          "difficulty": 1,
          "durationMin": 240,
          "minAge": 0,
          "maxWeightLb": null,
          "minHeightIn": null,
          "waiverRequired": false,
          "channel": "PHONE",
          "priceBasis": "PER_GROUP",
          "prices": [
            {
              "guestType": "GROUP",
              "amount": 54000,
              "currency": "USD"
            }
          ],
          "seasonStart": "2026-04-15",
          "seasonEnd": "2026-10-15",
          "offeredDays": [
            "MON",
            "TUE",
            "WED",
            "THU",
            "FRI",
            "SAT",
            "SUN"
          ],
          "timeZone": "America/Denver",
          "active": true,
          "updatedAt": "2026-04-08T16:42:10Z"
        }
      ]
    }
  },
  {
    "request": "GET /v2/departures?property=PAR&from=2026-06-12&to=2026-06-13",
    "status": 200,
    "headers": {
      "X-RateLimit-Limit": "60",
      "X-RateLimit-Remaining": "52"
    },
    "body": {
      "generatedAt": "2026-04-13T17:05:31Z",
      "departures": [
        {
          "departureId": 884240,
          "activityCode": "PAR-W03",
          "startsAt": "2026-06-12T07:30:00-06:00",
          "endsAt": "2026-06-12T09:30:00-06:00",
          "status": "HOLD",
          "seatsTotal": 10,
          "seatsRemaining": 7,
          "bookingCutoffAt": "2026-06-11T19:30:00-06:00"
        },
        {
          "departureId": 884246,
          "activityCode": "PAR-W04",
          "startsAt": "2026-06-12T08:00:00-06:00",
          "endsAt": "2026-06-12T12:00:00-06:00",
          "status": "OPEN",
          "seatsTotal": 2,
          "seatsRemaining": 1,
          "bookingCutoffAt": "2026-06-10T08:00:00-06:00"
        },
        {
          "departureId": 884204,
          "activityCode": "PAR-T01",
          "startsAt": "2026-06-12T08:30:00-06:00",
          "endsAt": "2026-06-12T12:00:00-06:00",
          "status": "LIMITED",
          "seatsTotal": 9,
          "seatsRemaining": 1,
          "bookingCutoffAt": "2026-06-12T05:30:00-06:00"
        },
        {
          "departureId": 884216,
          "activityCode": "PAR-W01",
          "startsAt": "2026-06-12T09:00:00-06:00",
          "endsAt": "2026-06-12T11:30:00-06:00",
          "status": "OPEN",
          "seatsTotal": 48,
          "seatsRemaining": 31,
          "bookingCutoffAt": "2026-06-12T07:00:00-06:00"
        },
        {
          "departureId": 884219,
          "activityCode": "PAR-W01",
          "startsAt": "2026-06-12T12:30:00-06:00",
          "endsAt": "2026-06-12T15:00:00-06:00",
          "status": "LIMITED",
          "seatsTotal": 48,
          "seatsRemaining": 9,
          "bookingCutoffAt": "2026-06-12T10:30:00-06:00"
        },
        {
          "departureId": 884249,
          "activityCode": "PAR-W04",
          "startsAt": "2026-06-12T13:00:00-06:00",
          "endsAt": "2026-06-12T17:00:00-06:00",
          "status": "OPEN",
          "seatsTotal": 2,
          "seatsRemaining": 2,
          "bookingCutoffAt": "2026-06-10T13:00:00-06:00"
        },
        {
          "departureId": 884207,
          "activityCode": "PAR-T01",
          "startsAt": "2026-06-12T14:30:00-06:00",
          "endsAt": "2026-06-12T18:00:00-06:00",
          "status": "OPEN",
          "seatsTotal": 9,
          "seatsRemaining": 5,
          "bookingCutoffAt": "2026-06-12T11:30:00-06:00"
        },
        {
          "departureId": 884222,
          "activityCode": "PAR-W01",
          "startsAt": "2026-06-12T16:00:00-06:00",
          "endsAt": "2026-06-12T18:30:00-06:00",
          "status": "LIMITED",
          "seatsTotal": 48,
          "seatsRemaining": 3,
          "bookingCutoffAt": "2026-06-12T14:00:00-06:00"
        },
        {
          "departureId": 884234,
          "activityCode": "PAR-W02",
          "startsAt": "2026-06-12T18:30:00-06:00",
          "endsAt": "2026-06-12T20:45:00-06:00",
          "status": "LIMITED",
          "seatsTotal": 40,
          "seatsRemaining": 6,
          "bookingCutoffAt": "2026-06-12T12:30:00-06:00"
        },
        {
          "departureId": 884243,
          "activityCode": "PAR-W03",
          "startsAt": "2026-06-13T07:30:00-06:00",
          "endsAt": "2026-06-13T09:30:00-06:00",
          "status": "OPEN",
          "seatsTotal": 10,
          "seatsRemaining": 10,
          "bookingCutoffAt": "2026-06-12T19:30:00-06:00"
        },
        {
          "departureId": 884201,
          "activityCode": "PAR-H01",
          "startsAt": "2026-06-13T08:00:00-06:00",
          "endsAt": "2026-06-13T10:00:00-06:00",
          "status": "OPEN",
          "seatsTotal": 14,
          "seatsRemaining": 11,
          "bookingCutoffAt": "2026-06-13T05:00:00-06:00"
        },
        {
          "departureId": 884252,
          "activityCode": "PAR-W04",
          "startsAt": "2026-06-13T08:00:00-06:00",
          "endsAt": "2026-06-13T12:00:00-06:00",
          "status": "FULL",
          "seatsTotal": 2,
          "seatsRemaining": 0,
          "bookingCutoffAt": "2026-06-11T08:00:00-06:00"
        },
        {
          "departureId": 884210,
          "activityCode": "PAR-T01",
          "startsAt": "2026-06-13T08:30:00-06:00",
          "endsAt": "2026-06-13T12:00:00-06:00",
          "status": "OPEN",
          "seatsTotal": 9,
          "seatsRemaining": 9,
          "bookingCutoffAt": "2026-06-13T05:30:00-06:00"
        },
        {

… (the rest is in the original file)
```

## ga4-tech-details\_2026-Q1.xlsx

[Open the file](inputs/ga4-tech-details_2026-Q1.xlsx) · Excel workbook, 8 KB

**Sheet: Browser x OS**

| Tech details: browser, operating system, device category |   |   |   |   |
|---|---|---|---|---|
| Property: www.highplateauresorts.com (GA4) |   |   |   |   |
| Date range: Jan 1, 2026 - Mar 31, 2026 |   |   |   |   |
| Segment: All users |   |   |   |   |
| Browser | Operating system | Device category | Sessions | Engaged sessions |
| Safari | iOS | mobile | 178940 | 99304 |
| Safari | iOS | tablet | 13870 | 8125 |
| Chrome | Android | mobile | 80260 | 45273 |
| Chrome | Windows | desktop | 74310 | 47352 |
| Safari | Macintosh | desktop | 38690 | 24428 |
| Edge | Windows | desktop | 31040 | 20285 |
| Chrome | Macintosh | desktop | 20150 | 13855 |
| Safari (in-app) | iOS | mobile | 14480 | 8502 |
| Safari (in-app) | iOS | tablet | 390 | 244 |
| Samsung Internet | Android | mobile | 7910 | 4383 |
| Chrome | iOS | mobile | 6870 | 3930 |
| Firefox | Windows | desktop | 5640 | 3639 |
| Android Webview | Android | mobile | 4720 | 2602 |
| Chrome | Chrome OS | desktop | 2980 | 1889 |
| Chrome | Android | tablet | 1660 | 984 |
| Firefox | Macintosh | desktop | 1010 | 695 |
| Edge | Macintosh | desktop | 720 | 491 |
| Chrome | Linux | desktop | 610 | 415 |
| Samsung Internet | Android | tablet | 350 | 220 |
| Edge | iOS | mobile | 290 | 160 |
| Chrome | iOS | tablet | 240 | 144 |
| Opera | Windows | desktop | 230 | 154 |
| Edge | Android | mobile | 180 | 105 |
| Firefox | Android | mobile | 170 | 100 |
| Firefox | Linux | desktop | 140 | 96 |
| Amazon Silk | Android | tablet | 120 | 70 |
| Opera | Android | mobile | 60 | 35 |
| Firefox | iOS | mobile | 50 | 29 |
| Android Webview | Android | tablet | 40 | 24 |
| Mozilla Compatible Agent | iOS | mobile | 30 | 17 |
| (not set) | (not set) | desktop | 170 | 112 |
| Total |   |   | 486320 | 287662 |

**Sheet: iOS version**

| Tech details: OS version, iOS only |   |
|---|---|
| Property: www.highplateauresorts.com (GA4) |   |
| Date range: Jan 1, 2026 - Mar 31, 2026 |   |
| Segment: All users |   |
| OS with version | Sessions |
| iOS 26 | 139550 |
| iOS 18 | 58260 |
| iOS 17 | 11580 |
| iOS 16 | 4310 |
| iOS 15 | 1090 |
| iOS 14 and older | 370 |
| Total iOS | 215160 |

**Sheet: Screen width**

| Tech details: screen resolution, grouped by CSS width |   |
|---|---|
| Property: www.highplateauresorts.com (GA4) |   |
| Date range: Jan 1, 2026 - Mar 31, 2026 |   |
| Segment: All users |   |
| Width (px) | Sessions |
| 390 | 61455 |
| 393 | 53631 |
| 1920 | 35952 |
| 412 | 35566 |
| 1440 | 33635 |
| 402 | 33133 |
| 1536 | 29733 |
| 430 | 25773 |
| 360 | 20973 |
| 384 | 19406 |
| 1366 | 19301 |
| 440 | 18676 |
| 1280 | 16956 |
| 375 | 13044 |
| 1512 | 12690 |
| 1470 | 11180 |
| 2560 | 8465 |
| 414 | 7451 |
| 1728 | 7016 |
| 810 | 4120 |
| 820 | 3870 |
| 428 | 3721 |
| 1024 | 3110 |
| 768 | 2960 |
| 834 | 2240 |
| Other (212 widths) | 2263 |
| Total | 486320 |

## web-platform-standards-2026.docx

[Open the file](inputs/web-platform-standards-2026.docx) · Word document, 41 KB

High Plateau Parks & Resorts, Enterprise Web Platform. Document EWP-STD-014, revision 6, January 20, 2026. Owner: Silvia Rahman.

These standards apply to everything served from www.highplateauresorts.com. A project specification states how the project meets them. Anything that departs from them needs my sign-off before build.

#### 1. Environments

| **Environment** | **Address**                  | **Used for**                                                           | **Outside services** |
|-----------------|------------------------------|------------------------------------------------------------------------|----------------------|
| Development     | dev.highplateauresorts.com   | Daily work. Staff VPN only.                                            | Test keys            |
| Staging         | stage.highplateauresorts.com | QA and sign-off. Staff VPN only. Refreshed from production on Sundays. | Test keys            |
| Production      | www.highplateauresorts.com   | Live site. Releases Tuesday or Wednesday, 6:00 to 8:00 AM MST.         | Live keys            |

#### 2. Server software and hosting

| **Layer**                | **Standard**                                                             | **Notes**                                                                    |
|--------------------------|--------------------------------------------------------------------------|------------------------------------------------------------------------------|
| Hosting                  | Company virtual servers, Phoenix data center, failover in Salt Lake City | Production: 4 web servers behind a load balancer, each 8 vCPU and 32 GB RAM  |
| Operating system         | Red Hat Enterprise Linux 9                                               | Patched monthly                                                              |
| Web server               | nginx 1.28 with PHP-FPM                                                  |                                                                              |
| Language                 | PHP 8.4                                                                  | Strict types on in custom modules                                            |
| Content management       | Drupal 11                                                                | Custom modules use the prefix hpr\_                                          |
| Database                 | MariaDB 11.4                                                             | Two-node, managed by Database Services                                       |
| Object cache             | Redis 7.2                                                                | Shared by all four web servers. Use it for cached data from outside services |
| Content delivery network | Corporate CDN in front of all public pages                               | Serves images and static files; HTML cached for anonymous visitors           |
| Search                   | Solr 9                                                                   | Site search only                                                             |

#### 3. Protocols and security

- HTTPS on every address. TLS 1.2 is the minimum and TLS 1.3 is preferred. HTTP requests redirect to HTTPS with a 301.

- HTTP/2 and HTTP/3 are on at the CDN. HSTS is on for one year, subdomains included.

- Outside services are called from our servers, never from the visitor's browser. The browser talks to our own JSON endpoints under /api/.

- Keys and passwords live in the secrets vault. They do not go in code, configuration exports, page source or logs.

- Payment card details are never entered on, passed through or stored by www.highplateauresorts.com.

- The content security policy lists allowed sources. Name any new outside address in the project specification.

- Set no new cookies or browser storage without a privacy review. Project specifications say what is stored, or that nothing is.

- Set a timeout of no more than 3 seconds on calls to outside services. Pages must still load when the service does not answer.

#### 4. Front end

Semantic HTML from Twig templates, SCSS compiled to CSS, and TypeScript compiled to ES2020 modules. Vite on Node.js 22 builds the files. Do not add another JavaScript framework. Pages are rendered on the server first; scripts add to a page that already works.

##### Breakpoints

| **Name** | **Viewport width** | **Grid**                               |
|----------|--------------------|----------------------------------------|
| Small    | 320 to 599 px      | 4 columns, 16 px margins               |
| Medium   | 600 to 1023 px     | 8 columns, 24 px margins               |
| Large    | 1024 px and up     | 12 columns, content up to 1280 px wide |

##### Pinyon component library 4.2

Use these before building anything new. Colors, type and spacing come with the component, so specifications name the component and variant and do not restate hex values. Anything that is not in this table is a new component: name it in the specification, with its states and keyboard behavior.

| **Component**  | **Variants**                               | **Notes**                                                |
|----------------|--------------------------------------------|----------------------------------------------------------|
| Accordion      | Single, multi                              |                                                          |
| Alert          | Info, success, warning, error              | Can be announced to screen readers                       |
| Badge          | Neutral, positive, caution, negative, info | Text required; color never carries the meaning alone     |
| Breadcrumb     | Default                                    |                                                          |
| Button         | Primary, secondary, text; link or button   | 44 px minimum height. Has a loading state                |
| Card           | Media top, media left                      | Whole card is not a link; the title is                   |
| Checkbox group | Vertical                                   | Native inputs in a fieldset                              |
| Chip           | Static, removable                          | Removable chips have a labeled remove button             |
| Date picker    | Single date                                | Accepts typed dates. Minimum and maximum date can be set |
| Drawer         | Full-screen, side                          | Traps focus; returns focus when closed                   |
| Fact list      | Two-column, stacked                        | Definition list                                          |
| Gallery        | Up to 8 images                             | Swipe and buttons; no autoplay                           |
| Number field   | With stepper                               |                                                          |
| Select         | Native                                     |                                                          |
| Skeleton       | Card, row, text                            |                                                          |
| Sticky bar     | Bottom                                     | Small breakpoint only                                    |

#### 5. Browser and device support

Support levels come from our own traffic, reviewed for each project against the last full calendar quarter in GA4. Count by browser and operating system pair, with all device categories added together, as a share of all sessions.

| **Level** | **Share of sessions** | **What it means**                                                                                                                     |
|-----------|-----------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| Full      | 2% or more            | Everything works and looks as designed. QA tests every release.                                                                       |
| Basic     | 0.5% up to 2%         | Visitors can read everything and finish the main task. Small visual differences are fine. QA checks the main path once before launch. |
| None      | Under 0.5%            | Not tested. No code written for it, and nothing done to block it.                                                                     |

For browsers with Full or Basic support, cover the current major version and the one before it. On iOS, also cover any older major iOS version that still has 2% or more of all sessions, since phones that cannot update stay on it.

#### 6. Accessibility

WCAG 2.2 Level AA. Our concession contracts also call for Section 508 conformance; meeting 2.2 AA covers it. QA tests with NVDA and Firefox or Chrome on Windows, VoiceOver and Safari on iOS and macOS, TalkBack and Chrome on Android, keyboard alone, 200% text size, and 400% zoom.

#### 7. Performance

| **Measure**               | **Limit**                             |
|---------------------------|---------------------------------------|
| Largest Contentful Paint  | 2.5 s at the 75th percentile, mobile  |
| Interaction to Next Paint | 200 ms at the 75th percentile, mobile |
| Cumulative Layout Shift   | 0.1 at the 75th percentile, mobile    |
| Page-specific JavaScript  | 90 KB compressed, per page type       |
| First-load page weight    | 1.2 MB compressed, per page type      |

Images: upload one JPEG at 2400 x 1600 px (3:2). Drupal makes AVIF, WebP and JPEG copies at 400, 800 and 1600 px wide. Images below the first screen load lazily. Alt text is a required field.

#### 8. Addresses, search engines and analytics

- Addresses are lowercase, hyphenated, and have no file extension. Retired addresses get a 301 to the closest live page, in one hop.

- Each page has a unique title (about 60 characters, ending in " \| High Plateau") and meta description (about 155). Filtered views point their canonical link at the unfiltered page.

- Add schema.org structured data in JSON-LD where a suitable type exists. New pages join the XML sitemap.

- Analytics is GA4 through the tag manager, pushed to the data layer. Event names are snake_case, start with hpr\_, and are 40 characters or fewer. Send no personal data.

#### 9. Logging and support

Custom modules log to the Drupal log channel named for the module. Log failed calls to outside services with time, address without the key, status and duration. Platform Operations is alerted when failures pass 5% of calls over 10 minutes.
