# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## activities-finder-specification.docx

[Open the file](output/activities-finder-specification.docx) · Word document, 2.0 MB

Specification for build and test. Project DX-2026-031. Version 1.0, April 17, 2026.

#### The project on one page

Last summer central reservations took about 2,900 calls that only asked “what can we do on Tuesday?” Guests were reading PDFs on their phones. The Activities Finder answers that question on one web page. The goal is a third fewer of those calls this summer, which means about 1,930 or fewer.

**What guests will be able to do**

- See all 40 activities at six lodges: Kendrick, Walnut Ridge, Vermilion Point, Chevelon Camp, Paria Landing and Cedar Basin.

- Narrow the list by lodge, date, type, difficulty, the youngest person’s age, and length. Sort by soonest, price or shortest.

- See on every card the price, any weight limit, the next departure with its time zone, and whether there is space.

- Open a page for each activity, pick a day and press Book. Payment stays on the Cairn checkout we use today. Rides and boats sold by phone show the number instead.

**Where this differs from what people may expect**

- Sold-out activities stay in the list, below everything that still has seats, so guests can try another day.

- If Cairn goes down, guests still see every activity, its last known price and our phone number, but no booking times and no Book button.

- Not in this release: a map, guest reviews, Spanish, the other 32 properties, sign-in, saved favorites, gift cards, and a price filter.

**Dates**

| When             | What                                                          |
|------------------|---------------------------------------------------------------|
| Monday, April 20 | Sprint planning                                               |
| May 5, 6 and 7   | Photo shoots at Walnut Ridge, Chevelon Camp and Paria Landing |
| May 11 to 22     | QA testing. All activity text and photos are final by May 22  |
| Tuesday, June 2  | Launch, between 6:00 and 8:00 AM Arizona time                 |

**What we need from Larry**

1.  **A writer for the 40 long descriptions.** Your list has the short summaries but not the longer text each page needs. It is the biggest piece of work without an owner, and it is due May 22.

2.  **The cancellation policy wording.** One version, used on every page, also due May 22.

3.  **A date for the Milky Way Photo Workshop photo.** The other three missing photos have shoots booked. This one has no date.

4.  **A yes or no:** when a season ends, should the card stay in the list and say “Season ended September 7”? We will build it that way unless you object.

Contents

[The project on one page 1](#the-project-on-one-page)

[1. How to use this document 3](#how-to-use-this-document)

[1.1 Words used 3](#words-used)

[1.2 Questions still open 3](#questions-still-open)

[1.3 Choices made while writing 4](#choices-made-while-writing)

[1.4 Where the sources differ 4](#where-the-sources-differ)

[2. The Finder 5](#the-finder)

[2.1 The whole page 7](#the-whole-page)

[2.2 Filters in the address 7](#filters-in-the-address)

[2.3 Part by part 8](#part-by-part)

[3. The Activity page 11](#the-activity-page)

[3.1 The whole page 13](#the-whole-page-1)

[3.2 Part by part 13](#part-by-part-1)

[4. Availability, card states and messages 16](#availability-card-states-and-messages)

[4.1 Which badge a departure gets 17](#which-badge-a-departure-gets)

[4.2 What each card shows 17](#what-each-card-shows)

[4.3 Messages 18](#messages)

[5. Where each piece of information comes from 20](#where-each-piece-of-information-comes-from)

[5.1 From Cairn 20](#from-cairn)

[5.2 From Drupal, typed by editors 21](#from-drupal-typed-by-editors)

[5.3 Rules 21](#rules)

[5.4 Lodge settings 21](#lodge-settings)

[6. How we talk to Cairn 22](#how-we-talk-to-cairn)

[6.1 Connection 22](#connection)

[6.2 What we ask for and how long we keep it 22](#what-we-ask-for-and-how-long-we-keep-it)

[6.3 When Cairn is slow or down 23](#when-cairn-is-slow-or-down)

[6.4 Sending guests to checkout and getting them back 23](#sending-guests-to-checkout-and-getting-them-back)

[6.5 Our own endpoints 24](#our-own-endpoints)

[7. Browsers and devices 25](#browsers-and-devices)

[8. Server software, languages and protocols 25](#server-software-languages-and-protocols)

[8.1 What it runs on 26](#what-it-runs-on)

[8.2 Protocols, security and upkeep 26](#protocols-security-and-upkeep)

[8.3 Pinyon components 27](#pinyon-components)

[9. Accessibility 27](#accessibility)

[10. Speed 28](#speed)

[11. Search engines 29](#search-engines)

[12. Analytics 29](#analytics)

[13. What happens to the old pages 30](#what-happens-to-the-old-pages)

[14. Release and test setup 31](#release-and-test-setup)

[15. What is not in this release 31](#what-is-not-in-this-release)

[Appendix A. The 40 activities 32](#appendix-a.-the-40-activities)

[Appendix B. Worked examples for testing 34](#appendix-b.-worked-examples-for-testing)

[B.1 How many activities each filter finds 34](#b.1-how-many-activities-each-filter-finds)

[B.2 The first 12 cards 34](#b.2-the-first-12-cards)

[B.3 Paria Landing with Samir’s sample data 34](#b.3-paria-landing-with-samirs-sample-data)

[B.4 Departures on the boat cruise page 35](#b.4-departures-on-the-boat-cruise-page)

#### 1. How to use this document

- Every row with a number, such as [FND-36](#r_FND_36), is a requirement. It passes when what it says is true on the screen, in the address, or in the log it names. Numbers will not be reused or changed; new ones go at the end of their group.

- Part numbers (A1 to A19, B1 to B15, C1 to C11) are Joshua’s, from wireframes v3. All five sheets are reproduced here. Section 8.3 gives the Pinyon component for each part.

- The Source column says where each requirement comes from. “Apr 9” and “Mar 26” are the meeting notes, “Sheet 1” to “Sheet 5” the wireframes, “Cairn 3” section 3 of the Cairn API guide, “Std 4” section 4 of the platform standards (EWP-STD-014), “Inventory” Larry’s list of April 8, and “GA4” Benjamin’s export.

- “Set here” means no source covered the point, so it was decided while writing. Section 1.3 lists the ones worth a second look.

##### 1.1 Words used

| Word                 | Meaning                                                                                                         |
|----------------------|-----------------------------------------------------------------------------------------------------------------|
| Finder               | The list page at /activities.                                                                                   |
| Activity page        | The page for one activity, at /activities/\[lodge\]/\[activity\].                                               |
| Small, Medium, Large | Window widths from the platform standards: 320 to 599 px, 600 to 1023 px, and 1024 px and up.                   |
| Departure            | One start time on one day, as Cairn lists it.                                                                   |
| Today                | The current date at the lodge, worked out on our server. Never the date on the guest’s device.                  |
| Next 14 days         | Today and the 13 days after it.                                                                                 |
| Walk-up, web, phone  | Cairn’s channel. WALKUP needs no reservation, WEB is sold online, PHONE is sold by staff only.                  |
| Cutoff               | Cairn’s bookingCutoffAt. Online sales for that departure close then. Staff can still sell it until it starts.   |
| MST, MDT             | Arizona lodges are on MST all year. Utah lodges are on MDT, an hour ahead, until November 1, 2026, then on MST. |

##### 1.2 Questions still open

None of these stops sprint planning. If no answer comes, build what the last column says.

| Question                                                                                                                                                                                                                                                                                             | Who            | Needed by                       | If no answer                                                                                                                                                                      |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------|---------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1. Page text.** Larry’s list has no long descriptions, photo alt text, page titles or search descriptions for the 40 activities. Who writes them?                                                                                                                                                  | Larry, Marisol | Writer by May 8, text by May 22 | Titles and search descriptions use the patterns in section 11. “About this activity” is left off where it is empty. Alt text has no fallback: a photo cannot be saved without it. |
| **2. Cancellation policy.** Nobody has supplied the wording for B13.                                                                                                                                                                                                                                 | Larry          | May 22                          | B13 is left off every page until the text is there.                                                                                                                               |
| **3. Where content gets typed.** Staging is overwritten from production every Sunday, so anything typed there during QA is lost. Can the code go to production, switched off, by Wednesday, May 6, so that editors can type there?                                                                   | Vernon, Silvia | April 20                        | Plan for May 6, as in [REL-01](#r_REL_01).                                                                                                                                        |
| **4. Test checkout.** The Cairn guide gives no test checkout address, and says the return address must be on www. Is there a way to test the round trip from staging?                                                                                                                                | Samir          | May 11                          | QA tests the return messages by typing the address, and one live round trip is checked on launch morning ([REL-05](#r_REL_05)).                                                   |
| **5. Return address.** Ours already contains a “?”. Does Cairn then add &cairn_result=… rather than a second “?”?                                                                                                                                                                                    | Samir          | May 1                           | Assume it does. [CRN-29](#r_CRN_29) depends on it.                                                                                                                                |
| **6. Failure alerts.** The standard alert is 5% of calls in 10 minutes. At quiet times we make about 16 calls in 10 minutes, so one failure is 6% and sets it off. So will Cairn’s maintenance every Sunday at 2:00 AM. May we require at least three failures, and mute 2:00 to 2:30 AM on Sundays? | Silvia         | May 1                           | Use the standard alert unchanged.                                                                                                                                                 |
| **7. Tax.** Cairn’s prices are before tax. May the booking box say so? The words are in [MSG-16](#r_MSG_16).                                                                                                                                                                                         | Larry, Marisol | May 8                           | Show the sentence.                                                                                                                                                                |
| **8. The old landing page.** Larry’s list says Things to Do covers “All” properties. Does it carry anything for the 32 lodges that are not in this release? If so, the redirect takes it away.                                                                                                       | Larry          | May 8                           | Redirect it as in section 13.                                                                                                                                                     |

##### 1.3 Choices made while writing

Neither meeting covered these. Each is a requirement, and each can still be changed cheaply before the build starts.

| Choice                                                                                                        | Where               |
|---------------------------------------------------------------------------------------------------------------|---------------------|
| With no date picked, a card skips sold-out departures and shows the next one with seats.                      | [FND-40](#r_FND_40) |
| An activity that opens within 14 days shows its first departure. “Opens” is for those that open later.        | [STA-14](#r_STA_14) |
| When a season ends, the card stays and says so. It first happens on August 15. Larry is asked on page 1.      | [STA-17](#r_STA_17) |
| Private boats never say “Only 1 left”: Cairn counts boats there, and Joshua drew “Available”.                 | [STA-05](#r_STA_05) |
| A card for a day with several departures shows the best badge. “Sold out” means all of them are.              | [STA-07](#r_STA_07) |
| “Call to book” on a card dials on a phone. On wider screens it opens the Activity page, with the number.      | [FND-48](#r_FND_48) |
| In an outage the date filter is ignored, so that guests still see every activity.                             | [CRN-23](#r_CRN_23) |
| Adult and child prices that are the same show once, as “per person”.                                          | [DAT-12](#r_DAT_12) |
| “More at this lodge” picks the three activities that leave soonest. The cards on sheets 3 and 4 are examples. | [ACT-26](#r_ACT_26) |
| The age a guest enters is never sent to Google Analytics, including in the page address.                      | [ANL-07](#r_ANL_07) |
| Analytics also records why someone came back from checkout, the one thing we can see about it.                | [ANL-06](#r_ANL_06) |

##### 1.4 Where the sources differ

| Point                     | Sources                                                                                | This document follows                                       |
|---------------------------|----------------------------------------------------------------------------------------|-------------------------------------------------------------|
| Price filter              | Wanted on March 26, dropped on April 9                                                 | No price filter                                             |
| Paging                    | Numbered pages of 10 on March 26; Load more, 12 at a time, on April 9                  | Load more, 12 at a time                                     |
| Few seats                 | Cairn’s LIMITED flag trips at 20% of capacity; April 9 says 4 seats or fewer           | 4 or fewer. LIMITED is treated as OPEN                      |
| Walk-up times on the card | Sheet 2 shows only the next time; C5 on sheet 5 shows all the day’s times              | Next time with no date picked, all times with a date picked |
| Card summary              | The notes and Larry’s list call it a card summary, but v3 does not draw it on the card | Shown on the Activity page (B3), not on the card            |

#### 2. The Finder

(picture: Wireframe sheet 1: the Finder on a large screen, with filters at the left, three cards across and parts A1 to A14 numbered)

Sheet 1. The Finder at 1440 px, as it looks on Wednesday, June 10 at 4:00 PM Arizona time with Easy and Moderate picked. Wireframes v3, Joshua Freeman.

(picture: Wireframe sheet 2: the Finder on a small screen, showing the top of the list, the end of the first 12 cards and the filter drawer, with parts A1 and A8 to A19 numbered)

Sheet 2. The Finder at 390 px: top of the list, end of the first 12, and the filter drawer. Medium screens use the same drawer. Wireframes v3, Joshua Freeman.

##### 2.1 The whole page

| No.    | Requirement                                                                                                                                                                                                 | Source                     |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------|
| FND-01 | The Finder is at /activities. Cards are one across on Small, two across on Medium and three across on Large. Filters sit at the left on Large. On Small and Medium they are in the drawer (A16).            | Mar 26, Apr 9, sheets 1, 2 |
| FND-02 | Choices within one filter widen the list; different filters narrow it. Example: Kendrick Lodge with Horse & mule rides and Biking shows three activities: both Kendrick rides and the e-bike tour.          | Apr 9                      |
| FND-03 | On Large, a change to any filter updates the list, the count (A8), the chips (A9) and the address without a page reload and without a further click. The new list shows within 1 second.                    | Apr 9; time set here       |
| FND-04 | On Small and Medium, choices in the drawer change nothing outside it until the guest taps Show results (A18). Sorting and removing a chip are outside the drawer and take effect at once.                   | Apr 9; set here            |
| FND-05 | Every filter in use, the sort order and the number of cards showing are in the address, written as in section 2.2. Opening that address on another device shows the same filters, sort and number of cards. | Apr 9                      |
| FND-06 | After opening an activity, the browser’s Back button returns to the same filters, sort order and number of cards, with the card they opened in view.                                                        | Apr 9                      |
| FND-07 | A change of filter or sort replaces the current entry in browser history. From the list, one press of Back leaves the Finder, however many filters were tried.                                              | Set here                   |
| FND-08 | Changing a filter or the sort order goes back to the first 12 cards.                                                                                                                                        | Set here                   |
| FND-09 | An unknown name or value in the address is ignored and the rest still applies. A date that has passed is ignored and [MSG-09](#r_MSG_09) shows. No address under /activities? gives an error page.          | Set here                   |
| FND-10 | If a guest changes filters again before the list has caught up, only the result of the last change is shown.                                                                                                | Set here                   |
| FND-11 | With scripts turned off, the filters and sort work as an ordinary form with a Show results button, Load more works as a link, and every activity can be opened.                                             | Std 4                      |

##### 2.2 Filters in the address

| Name       | Values                                                                                                          | When it is not in use                     |
|------------|-----------------------------------------------------------------------------------------------------------------|-------------------------------------------|
| lodge      | One of kendrick-lodge, walnut-ridge-inn, vermilion-point-lodge, chevelon-camp, paria-landing, cedar-basin-lodge | Left out: all lodges                      |
| date       | Year, month, day: 2026-06-13                                                                                    | Left out: any date                        |
| type       | Any of hike, ride, water, tour, bike, night, fam, separated by commas                                           | Left out: all types                       |
| difficulty | Any of easy, moderate, strenuous, very-strenuous                                                                | Left out: all                             |
| age        | A whole number, 0 to 99                                                                                         | Left out: any age. age=0 is a real choice |
| duration   | Any of under-2, 2-to-4, over-4                                                                                  | Left out: any length                      |
| sort       | price or shortest                                                                                               | Left out: soonest departure               |
| show       | 24, 36 and so on                                                                                                | Left out: 12                              |

Example: boats and hikes at Paria Landing on June 13, cheapest first.

/activities?lodge=paria-landing&date=2026-06-13&type=hike,water&sort=price

##### 2.3 Part by part

###### A1 Page heading and intro

| No.    | Requirement                                                                                                                                                                                                                                               | Source                |
|--------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------|
| FND-12 | The breadcrumb reads Home / Activities. The main heading (H1) is “Find something to do”. The intro is “Hikes, rides, boats and stars at six of our lodges.” Editors can change the intro in Drupal, so the number can be corrected when a lodge is added. | Sheets 1, 2; set here |

###### A2 Lodge

| No.    | Requirement                                                                                                                                | Source  |
|--------|--------------------------------------------------------------------------------------------------------------------------------------------|---------|
| FND-13 | A list with “All lodges” first and selected, then every lodge that is switched on, A to Z by full name. One lodge can be picked at a time. | Sheet 1 |

###### A3 Date

| No.    | Requirement                                                                                                                                                                                                                                                         | Source            |
|--------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|
| FND-14 | A single date, blank at first. The earliest choice is today in Arizona and the latest is 180 days later, which is as far ahead as Cairn publishes. A date typed outside that range, or that is not a date, shows [MSG-17](#r_MSG_17) and leaves the list as it was. | Cairn 3; set here |
| FND-15 | With a date picked, the list shows only activities that have at least one departure that day which has not started and is not cancelled. Sold-out departures and departures on hold count.                                                                          | Apr 9             |
| FND-16 | Walk-up activities show for a date inside their season (first and last days included) on a day of the week they are offered, if at least one of that day’s times is still to come.                                                                                  | Apr 9             |

###### A4 Type and A5 Difficulty

| No.    | Requirement                                                                                                                                                         | Source         |
|--------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------|
| FND-17 | Type has seven checkboxes, in this order: Guided hikes, Horse & mule rides, River & lake, Scenic tours, Biking, Night sky, Kids & family. Any number can be ticked. | Sheet 1, Apr 9 |
| FND-18 | Difficulty has four checkboxes: Easy, Moderate, Strenuous, Very strenuous. Any number can be ticked.                                                                | Sheet 1, Apr 9 |

###### A6 Youngest person’s age

| No.    | Requirement                                                                                                                                                                                                     | Source   |
|--------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|
| FND-19 | Takes one whole number from 0 to 99 and is blank at first. The list shows every activity whose minimum age is that number or lower. Example: 7 shows activities for all ages and for ages 3+ to 7+, but not 8+. | Apr 9    |
| FND-20 | 0 is an answer, not a blank: it shows only “All ages” activities. From blank, + gives 0. At 0, − does nothing.                                                                                                  | Set here |
| FND-21 | There is no upper age rule. Junior Naturalist Morning (for ages 5 to 12) still shows when the number is 15. Its page gives the top age.                                                                         | Apr 9    |
| FND-22 | On Large, the list updates once, 0.4 seconds after the last key press or tap on + or −.                                                                                                                         | Set here |
| FND-23 | Anything other than a whole number from 0 to 99 shows [MSG-18](#r_MSG_18) and leaves the list as it was.                                                                                                        | Set here |

###### A7 Duration

| No.    | Requirement                                                                                                                                                                    | Source |
|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------|
| FND-24 | Three checkboxes: Under 2 hours (119 minutes or less), 2 to 4 hours (120 to 240 minutes, both included) and More than 4 hours (241 minutes or more). Any number can be ticked. | Apr 9  |

###### A8 Number of results

| No.    | Requirement                                                                                                                                                                                      | Source             |
|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|
| FND-25 | Shows how many activities match, including those not loaded yet: “31 activities”, “1 activity”, “0 activities”. Screen readers hear the new number after each update without losing their place. | Sheets 1, 5; Std 6 |

###### A9 Filters in use, and Clear all

| No.    | Requirement                                                                                                                                                                              | Source            |
|--------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|
| FND-26 | One chip for each choice, in the order of the filters. The text is the choice itself (“Easy”, “Paria Landing Resort & Marina”), the date as “Fri, Jun 12”, and the age as “Youngest: 7”. | Sheet 1; set here |
| FND-27 | The × on a chip removes that choice, clears its control in the filters and updates the list at once. Screen readers hear “Remove Easy”.                                                  | Sheet 1           |
| FND-28 | Clear all removes every filter and keeps the sort order. The whole row is absent when no filter is in use.                                                                               | Sheet 1; set here |

###### A10 Sort

| No.    | Requirement                                                                                                                                                                                                                                                                                                                       | Source                   |
|--------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------|
| FND-29 | Three choices: Soonest departure (the default), Price, low to high, and Shortest first.                                                                                                                                                                                                                                           | Apr 9                    |
| FND-30 | In every sort order, sold-out cards come after every card that still has seats. Under Price and Shortest first they come last of all. Cards on hold for weather sort with the available ones.                                                                                                                                     | Apr 9                    |
| FND-31 | Soonest departure orders by the actual moment of departure, not the clock time, so 7:30 AM MDT comes before 7:00 AM MST. With a date picked, it uses the first departure that day that is not sold out. Cards with no departure time come after the sold-out ones: first “Opens”, by date, then “See dates”, then “Season ended”. | Apr 9, sheet 1; set here |
| FND-32 | Price orders by adult price, with Free first. Per-boat prices come after every per-person price, lowest first.                                                                                                                                                                                                                    | Apr 9                    |
| FND-33 | Shortest first orders by duration.                                                                                                                                                                                                                                                                                                | Apr 9                    |
| FND-34 | In all three, ties are ordered A to Z by activity name.                                                                                                                                                                                                                                                                           | Apr 9                    |

###### A11 Activity card

| No.    | Requirement                                                                                                                                                                                                               | Source            |
|--------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|
| FND-35 | From top to bottom: photo, lodge name, activity name, one line with duration, difficulty and ages, weight limit if there is one, departure line and badge (A12), then price and button (A13). Formats are in section 5.1. | Sheet 1           |
| FND-36 | An activity with a weight limit shows it on the card, as “Weight limit 250 lb”. An activity without one has no such line. At launch 12 activities have one.                                                               | Apr 9             |
| FND-37 | The activity name is a link to the Activity page. The card as a whole is not a link, and nor is the photo.                                                                                                                | Std 4             |
| FND-38 | The photo is the activity’s first photo in Drupal. If there is none, it is the lodge’s default photo.                                                                                                                     | Apr 9             |
| FND-39 | Names wrap onto as many lines as they need. An 80-character name, the longest Cairn allows, shows in full at 320 px. Where the price and button do not fit side by side, the button moves below the price.                | Cairn 2; set here |

###### A12 Departure line and availability (badge rules are in section 4.1)

| No.    | Requirement                                                                                                                                                                                                                                                      | Source           |
|--------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------|
| FND-40 | With no date picked, the card shows one departure: the soonest in the next 14 days that has not started and is not cancelled or sold out. If every one is sold out, it shows the soonest of those.                                                               | Apr 9; set here  |
| FND-41 | With a date picked, the card lists all that day’s departures that have not started and are not cancelled, sold-out ones included.                                                                                                                                | Sheet 5          |
| FND-42 | One departure reads “Thu, Jun 11, 7:30 AM MDT”. If the day is today, “Today” replaces the weekday and date. Several read “Fri, Jun 12, 9:00 AM, 12:30, 4:00 PM MDT”: AM or PM appears after the last time it applies to, and the time zone once, at the end.     | Sheets 1, 5      |
| FND-43 | Every time on the site has its zone beside it, at all lodges. The letters come from the lodge’s time zone on that date. On a device set to New York time, an 8:00 AM Paria Landing departure in June still reads “8:00 AM MDT”.                                  | Mar 26           |
| FND-44 | Walk-up activities use the start times editors typed in Drupal, with the season and days offered from Cairn, in the same formats. One with no set start shows its hours: “Sat, Jun 13, 10:00 AM to 12:00 PM MST”. It counts as still to come until the end time. | Apr 9, Inventory |

###### A13 Price and button

| No.    | Requirement                                                                                                                                                       | Source             |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|
| FND-45 | Shows the adult price: “\$84”, “Free”, or “\$540 per boat”.                                                                                                       | Mar 26             |
| FND-46 | The button’s label, style and destination follow section 4.2. Its name for screen readers includes the activity: “See times for Navajo Canyon Boat Cruise”.       | Sheets 1, 5; Std 6 |
| FND-47 | See times and See dates open the Activity page at the booking box. See times also carries the date of the departure on the card, and the page opens on that day.  | Set here           |
| FND-48 | On Small, Call to book dials (928) 555-0142. On Medium and Large it opens the Activity page at the booking box, where the number shows as text and can be tapped. | Mar 26; set here   |

###### A14 Load more

| No.    | Requirement                                                                                                                                                                  | Source            |
|--------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|
| FND-49 | “Load more activities” adds the next 12 cards, or however many are left, below the ones showing. Nothing above moves. Keyboard focus goes to the name on the first new card. | Apr 9; Std 6      |
| FND-50 | The line below reads “Showing 12 of 31” and updates each time. When every card is showing, the button goes and the line stays. When there are no results, neither shows.     | Sheet 1; set here |

###### A15 to A19 Filters button and drawer (Small and Medium)

| No.    | Requirement                                                                                                                                                                                                                                                      | Source          |
|--------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|
| FND-51 | A15 reads “Filters (2)”, where the number is the count of chips in A9. With no filter in use it reads “Filters”.                                                                                                                                                 | Sheet 2         |
| FND-52 | A16 fills the screen and opens with the filters now in use already set. The filters scroll; the top and bottom bars stay put.                                                                                                                                    | Sheet 2         |

… (the rest is in the original file)
