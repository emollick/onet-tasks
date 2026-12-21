# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Activities-Finder-Specification.docx

[Open the file](output/Activities-Finder-Specification.docx) · Word document, 682 KB

Project DX-2026-031. Version 1.0, April 17, 2026. Questions to Marisol Andrews.

#### 1. The project on one page

The Activities Finder is a new page on our website where guests find things to do at six of our lodges. They can narrow the list by lodge, date, type, difficulty, age and length. Each of the 40 activities also gets its own page with photos, prices, rules and live departure times. Guests still book and pay at Cairn checkout, as they do today.

**It opens Tuesday, June 2.** The lodges are Kendrick, Walnut Ridge, Vermilion Point, Chevelon Camp, Paria Landing and Cedar Basin.

**Why we are doing it.** Last summer about 2,900 calls to central reservations only asked what there was to do on a given day. The goal is a third fewer this summer, which is about 970 calls.

###### What guests will notice

- Weight limits show in the list as well as on the activity’s own page, so guests know before they reach the corral.

- Every departure time carries its time zone. Paria Landing and Cedar Basin run an hour ahead of our Arizona lodges all summer.

- Seats are never more than five minutes out of date. At four seats or fewer, guests see “Only 3 left”.

- Sold-out activities stay in the list, below the ones with seats, so people can try another day.

- Phone-only rides and private boats say “Call to book” and give (928) 555-0142. Walk-up activities say “No reservation needed”.

- If Cairn goes down, guests still see every activity, its last known price and the phone number. Times and Book buttons come back when Cairn does.

###### What is not in this release

A map, reviews, Spanish, sign-in, saved favorites, gift cards and the other 32 properties. A property can be switched on later without new code.

###### Dates

| When                                          | What                                                                                    |
|-----------------------------------------------|-----------------------------------------------------------------------------------------|
| Monday, April 20                              | Vernon’s team plans the sprint from this document                                       |
| May 11 to 22                                  | Olga’s team tests. Content is frozen on May 22                                          |
| Tuesday, June 2, 6:00 to 8:00 AM Arizona time | Launch. The old Things to Do pages and activity PDFs start sending people to the Finder |

###### What we need from Larry

- **Words.** The activity list has a one-line summary for each activity but no longer description, and no descriptions of the photos for blind guests. Someone has to write 40 of each, ideally by May 8.

- **The cancellation policy.** It appears on every activity page and we have not been given the text.

- **One photo.** Three of the four missing photos have shoots booked for May 5, 6 and 7. The Milky Way Photo Workshop has no date. Until a photo arrives, the page shows the lodge’s standard photo.

**Contents**

[1. The project on one page 1](#the-project-on-one-page)

[2. Questions and judgment calls 3](#questions-and-judgment-calls)

[2.1 Questions still open 3](#questions-still-open)

[2.2 Judgment calls 3](#judgment-calls)

[3. How to use this document 4](#how-to-use-this-document)

[4. The Finder: parts A1 to A19 5](#the-finder-parts-a1-to-a19)

[4.1 Heading and filters 6](#heading-and-filters)

[4.2 Count, chips and sort 7](#count-chips-and-sort)

[4.3 The card and Load more 7](#the-card-and-load-more)

[4.4 Filters on small and medium screens 8](#filters-on-small-and-medium-screens)

[4.5 How the list behaves 8](#how-the-list-behaves)

[4.6 What goes in the address 9](#what-goes-in-the-address)

[5. The activity page: parts B1 to B15 10](#the-activity-page-parts-b1-to-b15)

[5.1 Photos, title and facts 11](#photos-title-and-facts)

[5.2 Booking box 12](#booking-box)

[5.3 The rest of the page 12](#the-rest-of-the-page)

[6. Card states and messages: parts C1 to C11 13](#card-states-and-messages-parts-c1-to-c11)

[6.1 What each departure says 14](#what-each-departure-says)

[6.2 What each card says 14](#what-each-card-says)

[6.3 Rules for the states 14](#rules-for-the-states)

[6.4 Wording of every message 15](#wording-of-every-message)

[7. Where the information comes from 16](#where-the-information-comes-from)

[7.1 Facts from Cairn 16](#facts-from-cairn)

[7.2 What editors enter in Drupal, for each activity 17](#what-editors-enter-in-drupal-for-each-activity)

[7.3 Settings 18](#settings)

[7.4 Rules 18](#rules)

[8. How we talk to Cairn 18](#how-we-talk-to-cairn)

[8.1 Connection 19](#connection)

[8.2 Calls and saved answers 19](#calls-and-saved-answers)

[8.3 When Cairn is slow or down 20](#when-cairn-is-slow-or-down)

[8.4 To checkout and back 20](#to-checkout-and-back)

[8.5 Our own endpoints 21](#our-own-endpoints)

[8.6 Logs and alerts 21](#logs-and-alerts)

[9. Server software, languages and protocols 22](#server-software-languages-and-protocols)

[9.1 What it runs on 22](#what-it-runs-on)

[9.2 Rules 22](#rules-1)

[9.3 Pinyon components 23](#pinyon-components)

[10. Browsers and devices 24](#browsers-and-devices)

[10.1 Browsers 24](#browsers)

[10.2 Requirements 25](#requirements)

[11. Accessibility 25](#accessibility)

[12. Speed 26](#speed)

[13. Search engines 26](#search-engines)

[14. Analytics 27](#analytics)

[15. What happens to the old pages 28](#what-happens-to-the-old-pages)

[16. Testing and launch 28](#testing-and-launch)

[17. Not in this release 29](#not-in-this-release)

[Appendix A. Activities in this release 30](#appendix-a.-activities-in-this-release)

[Appendix B. Test data with known answers 32](#appendix-b.-test-data-with-known-answers)

#### 2. Questions and judgment calls

##### 2.1 Questions still open

None of these stops sprint planning. The third column is what to build until there is an answer.

| No.    | Question                                                                                                                                                                                               | Build this meanwhile                                                                                                                                                        | Who, by when                     |
|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------|
| **Q1** | What is Cairn’s test checkout address? The guide gives only the live one, and says guests can be sent back only to www.highplateauresorts.com. So staging cannot run a full trip to checkout and back. | Make the checkout address a setting for each environment. On staging, QA checks the link without following it and tests the return messages by typing the address (TEST-2). | Samir, April 24                  |
| **Q2** | Who writes the 40 long descriptions and the photo alt text? Neither is in the activity list.                                                                                                           | A page cannot be published without them (INFO-5).                                                                                                                           | Larry and Marisol, text by May 8 |
| **Q3** | What is the cancellation policy text (part B13)?                                                                                                                                                       | Build the shared block. If it is empty, B13 does not show.                                                                                                                  | Larry, May 8                     |
| **Q4** | Cairn’s prices are before tax. Should we say so next to the price?                                                                                                                                     | As drawn, with no mention of tax.                                                                                                                                           | Larry, May 8                     |
| **Q5** | Things to Do covers all our properties, and the Finder covers six. Does the old page hold anything about the other 32 that needs a new home?                                                           | Redirect it as in section 15.                                                                                                                                               | Marisol and Larry, May 8         |
| **Q6** | Staging is overwritten from production every Sunday, including May 17, in the middle of QA. Can that be paused?                                                                                        | Plan on a pause from May 10 to May 22. Without it, activity pages typed into staging are lost.                                                                              | Vernon, May 1                    |

##### 2.2 Judgment calls

The notes and drawings were silent or disagreed on these points. The spec takes a position on each so building can start. Tell Marisol if one is wrong.

| Point                                 | What the spec says                                                                                                                                                                            | Where        |
|---------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|
| Private boats and “Only N left”       | Cairn counts boats, not seats, so a lodge with two boats would always read “Only 2 left”. Priced-per-boat activities read “Available” until they sell out, which is how sheet 1 draws them.   | C1.2         |
| All seats gone, no date picked        | The card skips sold-out departures and shows the next one with seats. If nothing has seats for 14 days it says “See dates”.                                                                   | C2.2         |
| Season finished                       | Neither meeting covered this. The card says “Season ended” and the date, and goes to the end of the soonest-departure list.                                                                   | C6.2         |
| Walk-up activities when Cairn is down | They keep their times, because those come from Drupal. The notes say “no times”; we read that as times we cannot get.                                                                         | C10.4        |
| How many times a card shows           | One, the soonest, unless a date is picked; then all that day’s. Sheet 2 draws Fishing Pond Hour with one time and sheet 5 (C5) with three. C5 is right only when today is picked as the date. | A12.1, A12.2 |
| “Call to book” on a card              | On small screens it dials. On wider screens it opens the activity page, where the number is printed, because most computers cannot dial.                                                      | A13.3        |
| Card summary                          | The notes call it the card summary, but v3 shows it only on the activity page (B3). The spec follows the drawing.                                                                             | A11.1        |
| Lodges opening within 14 days         | Before opening day the card says “Opens June 12” even if Cairn already lists departures. Picking a date shows that day’s times.                                                               | C6.1         |
| Closing the phone drawer              | Close drops any changes. Only “Show results” applies them.                                                                                                                                    | A17.1        |
| More at this lodge                    | The three soonest with seats. Sheet 3 does not say how its three were chosen.                                                                                                                 | B14.1        |
| Activity page on tablets              | Not drawn. One column in the small-screen order, without the bottom bar, because Pinyon’s sticky bar is for small screens only.                                                               | B0.1         |
| Drawing C1                            | It shows the wording, not a real case. The boat cruise has earlier departures that day, so its card would show 9:00 AM first.                                                                 | A12.1        |

#### 3. How to use this document

Every requirement has a number that will not change. Screen requirements use Joshua’s part numbers from wireframes v3, so A12.1 is the first requirement for part A12. The rest start with their subject, such as CAIRN-3. Each one is written to be pasted into a ticket with its test beside it. Every numbered requirement is in this release.

Where the two sets of meeting notes disagree, this document follows April 9. The price filter and numbered pages discussed on March 26 are gone.

###### Words used

| Word                        | Meaning                                                                                                        |
|-----------------------------|----------------------------------------------------------------------------------------------------------------|
| Activity                    | Something a guest can do, such as Navajo Canyon Boat Cruise. Each has a permanent Cairn code, such as PAR-W01. |
| Departure                   | One start time of an activity on one day. Walk-up activities have no departures in Cairn.                      |
| Online, phone-only, walk-up | How an activity is booked. Cairn’s channel field says WEB, PHONE or WALKUP.                                    |
| Online cutoff               | When Cairn stops online sales for a departure (bookingCutoffAt). Staff can still book people after it.         |
| Small, Medium, Large        | Screen widths: 320 to 599 px, 600 to 1023 px, and 1024 px and up.                                              |
| Today                       | The current date at the lodge, not where the guest is.                                                         |
| Lodge                       | Any of the six properties, including the inn, the camp and the marina resort.                                  |

###### Test dates

Many tests below use Friday, June 12, 2026, because Samir’s sample data covers June 12 and 13 at Paria Landing. Appendix B gives the full expected results. Counts assume all 40 activities are loaded and no date is picked.

#### 4. The Finder: parts A1 to A19

Address: /activities. This is the list guests filter and sort.

(picture: Wireframe of the Finder at 1440 pixels wide. Filters A2 to A7 run down the left. The result count, filter chips, sort menu and activity cards three across fill the right, with a Load more button below.)

Figure 1. The Finder on a large screen. Wireframes v3, sheet 1.

(picture: Wireframe of the Finder at 390 pixels wide in three views: the top of the list with Filters button and sort, the end of the first twelve cards with Load more, and the open filter drawer with Show results at the bottom.)

Figure 2. The Finder on a small screen: top of the list, end of the first 12, and the filter drawer. Sheet 2.

##### 4.1 Heading and filters

| No.      | What it must do                                                                                                                                                                                                                                                                  | How to tell it passed                                                                                      |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------|
| **A0.1** | Header and footer are the standard site ones. Large: filters on the left, cards three across. Medium: filters in the drawer, cards two across. Small: filters in the drawer, one card across.                                                                                    | At 599, 600, 1023 and 1024 px wide the layout is the one named here.                                       |
| **A1.1** | The breadcrumb reads “Home / Activities” and the page’s only H1 is “Find something to do”. The line under it is editable in Drupal and launches as “Hikes, rides, boats and stars at six of our lodges.”                                                                         | An editor changes the line and the new one is live within a minute, without a release.                     |
| **A2.1** | **Lodge** is a single choice. It starts on “All lodges”, then lists every lodge switched on in Drupal, A to Z by full name.                                                                                                                                                      | Six lodges are listed. Paria Landing gives 7 activities.                                                   |
| **A3.1** | **Date** takes one day, picked or typed as mm/dd/yyyy. The earliest is today in Arizona and the latest is 180 days on, as far ahead as Cairn publishes. It starts empty.                                                                                                         | Yesterday and day 181 cannot be picked.                                                                    |
| **A3.2** | With a date, the list keeps activities that have at least one departure that day, at the lodge’s local date. Sold-out and on-hold departures count. Cancelled ones and ones that have started do not. A walk-up is kept if the date is in its season and on a day it is offered. | Paria Landing on June 12 gives 6 activities, without Toadstool Hoodoos Walk. June 13 gives 7.              |
| **A3.3** | A typed date that cannot be used leaves the list as it was and shows message M12 or M13 under the field.                                                                                                                                                                         | Type 13/45/2026, then yesterday’s date.                                                                    |
| **A4.1** | **Type** has seven checkboxes in the order drawn. More than one can be ticked.                                                                                                                                                                                                   | Guided hikes gives 12. Guided hikes plus Horse & mule rides gives 17.                                      |
| **A5.1** | **Difficulty** has four checkboxes: Easy, Moderate, Strenuous, Very strenuous.                                                                                                                                                                                                   | Easy plus Moderate gives 31, as drawn.                                                                     |
| **A6.1** | **Youngest person’s age** takes one whole number from 0 to 99. The list keeps activities whose minimum age is that number or lower. Empty means no filter. Anything else shows M14 and leaves the list as it was.                                                                | 0 gives 9, 8 gives 26, 12 gives 36.                                                                        |
| **A6.2** | There is no rule for a top age. Junior Naturalist Morning states its limit of 12 in its description.                                                                                                                                                                             | Age 15 still lists Junior Naturalist Morning.                                                              |
| **A7.1** | **Duration** has three checkboxes: “Under 2 hours” (less than 120 minutes), “2 to 4 hours” (120 to 240, both included) and “More than 4 hours” (over 240).                                                                                                                       | They give 13, 19 and 8. Toadstool Hoodoos Walk (120) and Private Pontoon (240) are both in the middle one. |

##### 4.2 Count, chips and sort

| No.       | What it must do                                                                                                                                                                                                                      | How to tell it passed                                                   |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------|
| **A8.1**  | Shows how many activities match, not how many are on screen: “31 activities”, “1 activity”, “0 activities”.                                                                                                                          | With Easy and Moderate ticked it says 31 while 12 cards show.           |
| **A9.1**  | One removable chip for each choice in use, in the order of the filters. Chips use the choice’s own label, except a date (“Fri, Jun 12”) and an age (“Youngest is 8”). Removing a chip updates the list at once on every screen size. | Tick Easy and Moderate: two chips. Remove Easy: 13 activities.          |
| **A9.2**  | “Clear all” appears when there is at least one chip. It removes every filter and keeps the sort.                                                                                                                                     | Sort by price, filter, Clear all: 40 activities, still sorted by price. |
| **A10.1** | Sort offers “Soonest departure” (the default), “Price: low to high” and “Shortest first”. It applies at once on every screen size.                                                                                                   | See LIST-3 to LIST-6 for the order.                                     |

##### 4.3 The card and Load more

| No.       | What it must do                                                                                                                                                                                                                                      | How to tell it passed                                                                  |
|-----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|
| **A11.1** | Each card shows, in this order: photo; lodge; title; duration, difficulty and ages; weight limit if there is one; departure line; availability badge; price; button. The summary is not on the card.                                                 | Compare with Figure 1.                                                                 |
| **A11.2** | The title links to the activity page. The card as a whole is not a link. Long titles wrap and are never cut off.                                                                                                                                     | Vermilion Cliffs Sunrise Photography Walk with Local Guide shows in full at 320 px.    |
| **A11.3** | If Cairn has a weight limit, the card says “Weight limit 225 lb” in the position drawn. If not, the line is left out.                                                                                                                                | 12 of the 40 cards have the line. Appendix A lists them.                               |
| **A11.4** | The photo is the activity’s first one. Without one, the lodge’s default photo shows.                                                                                                                                                                 | Until its photo is added, Archaeology Dig for Kids shows wal_default.jpg.              |
| **A12.1** | **No date picked.** The departure line shows the soonest departure that has not started and is not sold out or cancelled, such as “Thu, Jun 11, 7:30 AM MDT”. If it is today, “Today” replaces the day and date. The badge describes that departure. | At 4:00 PM on June 10, Dark Sky Telescope Night reads “Today, 8:30 PM MST”.            |
| **A12.2** | **Date picked.** The line lists all that day’s departures that have not started or been cancelled. Sold-out times are left out unless all are sold out. AM or PM appears where it changes and the zone appears once, at the end.                     | Boat cruise on June 12 before 9:00 AM Utah time: “Today, 9:00 AM, 12:30, 4:00 PM MDT”. |
| **A12.3** | The time zone always shows. Its letters come from the activity’s timeZone and the date.                                                                                                                                                              | Paria Landing in June reads MDT. Kendrick reads MST.                                   |
| **A13.1** | The price is the adult one: “\$84”. Zero is “Free”. Private boats read “\$620 per boat”.                                                                                                                                                             | Free: Aspen Loop, Condor Viewing, Campfire, Beach Scavenger Hunt and Bristlecone.      |
| **A13.2** | The button’s words and style follow table 6.2. “See times” and “See dates” open the activity page at its departures; “See details” opens it at the top. If a date is picked, it carries over.                                                        | Pick June 13, press See times: the activity page opens with June 13 picked.            |
| **A13.3** | “Call to book” dials +1 928 555 0142 on Small. On Medium and Large it opens the activity page, where the number is printed.                                                                                                                          | On a phone the dialer opens with the number filled in.                                 |
| **A14.1** | The list starts with 12 cards. “Load more activities” adds the next 12 below, without moving what is already there. The line under it reads “Showing 12 of 31”. The button goes when every card is showing.                                          | With 31 matches: 12, then 24, then 31 and no button.                                   |

##### 4.4 Filters on small and medium screens

| No.       | What it must do                                                                                                                                                                                                   | How to tell it passed                                                 |
|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| **A15.1** | The button reads “Filters (2)”, where the number is the number of chips. With none it reads “Filters”.                                                                                                            | Easy plus Moderate reads “Filters (2)”.                               |
| **A16.1** | The drawer fills the screen and holds A2 to A7. The filters scroll and the bottom bar stays put. Nothing in the list behind changes while it is open.                                                             | Tick a filter, then Close: the list, count and address are unchanged. |
| **A17.1** | Close shuts the drawer and drops any changes made since it opened.                                                                                                                                                | Reopen: the filters match the list.                                   |
| **A18.1** | The button carries the count for the filters ticked in the drawer and updates as they change: “Show 31 activities”. Pressing it applies them, closes the drawer and puts the count (A8) at the top of the screen. | Tick Easy: “Show 18 activities”. Press it: 18 activities.             |
| **A18.2** | At zero it reads “Show 0 activities” and still works. The guest then sees C9.                                                                                                                                     | Night sky plus Strenuous gives 0.                                     |
| **A19.1** | Clear all in the drawer unticks everything there. The list changes only when the guest presses A18.                                                                                                               | Clear all, then Close: the old filters are still in use.              |

##### 4.5 How the list behaves

| No.         | What it must do                                                                                                                                                                                                                                                                                | How to tell it passed                                                            |
|-------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------|
| **LIST-1**  | Choices in the same filter widen the list. Different filters narrow it: an activity must match all of them.                                                                                                                                                                                    | Guided hikes plus Horse & mule rides at Kendrick Lodge gives 6.                  |
| **LIST-2**  | On Large, each filter change updates the list, count, chips and address straight away, without reloading the page or moving the keyboard focus. While someone is typing an age, wait half a second after the last key.                                                                         | Tick Biking: 4 activities, and focus is still on Biking.                         |
| **LIST-3**  | **Soonest departure** compares real moments, not clock readings, so 7:30 AM in Utah comes before 7:00 AM in Arizona. With a date picked, the first time on each card’s line counts. After the activities with a departure come “See dates”, then “Opens” by opening date, then “Season ended”. | Easy plus Moderate at 4:00 PM on June 10 gives the order in Appendix B.2.        |
| **LIST-4**  | **Price: low to high** uses the adult price. Per-boat prices go after every per-person price, cheapest boat first.                                                                                                                                                                             | The last two of 40 are Private Pontoon (\$540) and Guided Trout Fishing (\$620). |
| **LIST-5**  | **Shortest first** uses duration. In every sort, ties go A to Z by title.                                                                                                                                                                                                                      | Pony Rides for Little Ones (20 min) is first.                                    |
| **LIST-6**  | With a date picked, sold-out activities go below everything else whatever the sort. Activities on hold stay among the available ones.                                                                                                                                                          | Paria Landing, June 13: Sunset Dinner Cruise is last in all three sorts.         |
| **LIST-7**  | Filters, sort and number of cards loaded are kept in the page address, as in table 4.6. Anyone opening the address gets the same list.                                                                                                                                                         | Copy the address to another device: same list, chips and sort.                   |
| **LIST-8**  | Names or values the Finder does not know are ignored. So are dates outside A3.1.                                                                                                                                                                                                               | /activities?type=hats&date=2020-01-01 shows all 40 with no error.                |
| **LIST-9**  | Changes replace the current browser history entry instead of adding one. Back from an activity page returns to the same filters, sort, cards and scroll position.                                                                                                                              | Filter, load 24 cards, open the 20th, go back: card 20 is in view.               |
| **LIST-10** | The page works before scripts load or without them. The filters then have a “Show results” button, and Load more is an ordinary link.                                                                                                                                                          | With JavaScript off, filter, sort, load more and reach an activity page.         |

##### 4.6 What goes in the address

Use these in this order and leave out any that are not in use. Several values in one filter are separated by commas.

| Name       | Values                                                                                                   | Example                  |
|------------|----------------------------------------------------------------------------------------------------------|--------------------------|
| lodge      | cedar-basin-lodge, chevelon-camp, kendrick-lodge, paria-landing, vermilion-point-lodge, walnut-ridge-inn | lodge=paria-landing      |
| date       | YYYY-MM-DD                                                                                               | date=2026-06-12          |
| type       | guided-hikes, horse-mule-rides, river-lake, scenic-tours, biking, night-sky, kids-family                 | type=biking,night-sky    |
| difficulty | easy, moderate, strenuous, very-strenuous                                                                | difficulty=easy,moderate |
| age        | 0 to 99                                                                                                  | age=8                    |
| duration   | under-2, 2-to-4, over-4                                                                                  | duration=2-to-4          |
| sort       | price, shortest. Left out for soonest departure                                                          | sort=price               |
| show       | 24, 36, 48 and so on. Left out for 12                                                                    | show=24                  |

#### 5. The activity page: parts B1 to B15

Address: /activities/\[lodge\]/\[activity\], such as /activities/paria-landing/navajo-canyon-boat-cruise.

(picture: Wireframe of the Navajo Canyon Boat Cruise page at 1440 pixels wide. Photos, title, facts and text are on the left. The booking box on the right has the price, seven days, three departures with Book buttons and the phone line.)

Figure 3. An activity page on a large screen, at 6:30 AM Utah time on Friday, June 12. Sheet 3.

(picture: Wireframe of the same activity page at 390 pixels wide in three pieces: photo, title and facts with the bottom bar; price, days and departures; and before you go, accessibility, cancellation policy and three more activities.)

Figure 4. The same page on a small screen, in three pieces from top to bottom. Sheet 4.

##### 5.1 Photos, title and facts

| No.      | What it must do                                                                                                                                                                                                                                  | How to tell it passed                                                                      |
|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------|
| **B0.1** | Large: two columns, with B5 to B9 in a booking box on the right. Medium and Small: one column in the order of Figure 4.                                                                                                                          | At 1023 px there is one column and no bottom bar. At 1024 px there are two columns.        |
| **B1.1** | Medium and Large: “Home / Activities / \[lodge\] / \[activity\]”. The lodge opens the Finder filtered to that lodge. Small: a single link, “All activities”, which returns to the guest’s list, or to /activities if they did not come from one. | Arrive from a filtered list on a phone and press All activities: the filters are still on. |
| **B2.1** | Up to 8 photos, the first one largest. If there are none, the lodge’s default photo shows. With only one, there is no row of small photos.                                                                                                       | Test with 0, 1 and 8 photos.                                                               |
| **B3.1** | The lodge’s full name, the activity’s name as the page’s only H1, then the summary.                                                                                                                                                              | Compare with Figure 3.                                                                     |
| **B4.1** | Eight facts, always all eight and in this order: Duration, Difficulty, Ages, Weight limit, Height limit, Waiver, Season, Offered. Wording is in section 7.1.                                                                                     | Boat cruise: weight limit “None”, waiver “Not needed”.                                     |

##### 5.2 Booking box

| No.      | What it must do                                                                                                                                                                                                                                                                                  | How to tell it passed                                                                        |

… (the rest is in the original file)
