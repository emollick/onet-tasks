# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SPEC-021\_online\_hold\_requests.docx

[Open the file](output/SPEC-021_online_hold_requests.docx) · Word document, 1.1 MB

Halloran Prop House

**SPEC-021: Online hold requests**

| **Ticket** | **Author**   | **Builder**    | **Version** | **Status**                         |
|------------|--------------|----------------|-------------|------------------------------------|
| WEB-412    | Reggie Lewis | Terry Thompson | 1.0         | First issue, for C. Cox to approve |

| **Version** | **Date**         | **Change**  |
|-------------|------------------|-------------|
| 1.0         | January 21, 2026 | First issue |

#### 1. Purpose and scope

This spec describes online hold requests at www.halloranprophouse.com. A customer builds a pull list from the catalog, picks a pickup and a return date, sees what is free and sends the hold. It goes straight into StockLine, our rental system. Today customers phone or email a list of SKUs and the hold desk types it in. The desk still does everything after the hold: insurance, contract, pickup.

In scope: the pull list buttons, the pull list, request and "Your hold" pages, four routes on our server, the calls to StockLine and the events it sends back, six emails, and the tables, jobs and server settings behind them.

Out of scope: customer accounts and logins, online payment or deposits, uploading insurance certificates, booking delivery, changing a hold on the site, saving requests while StockLine is down.

StockLine is the record. The site keeps its own copy only to draw the "Your hold" page and send emails. If the two differ, StockLine is right.

| **Word**                | **Meaning here**                                                                                                                                          |
|-------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| Hold                    | Pieces kept for one customer for one pair of dates. Free of charge. It becomes a rental only when the desk confirms it                                    |
| First hold, second hold | First in line for a piece, and next in line if the first hold ends. StockLine calls them position 1 and position 2. One hold can have lines of both kinds |
| Business day            | Monday to Friday, except closed days (D-10)                                                                                                               |
| Counted day             | The business day a request counts as sent on (D-2)                                                                                                        |
| Deadline                | When a line ends unless the desk acts. expires_at in StockLine                                                                                            |
| Lapse                   | StockLine ends a line by itself at its deadline                                                                                                           |

#### 2. Users and activities

| **User**                                 | **What they do here**                                                                                                                   |
|------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| Set decorator, shopper, stylist, student | Builds a pull list, picks dates, sends the hold, follows or releases it from a private link. No login                                   |
| Hold desk                                | Gets an email for each web hold. Extends, changes and confirms it in StockLine, as now. Takes calls about anything the site does not do |
| StockLine                                | Answers our calls, keeps the holds, ends them at their deadlines, tells the site what changed                                           |
| Systems                                  | Sets up the server (7.2), gets the alert emails, turns the switch on and off (section 10)                                               |

#### 3. Features

##### 3.1 Requirements

Each requirement has a number. Use it in commits, tickets and test notes. "Note" is the number in the January 8 decision notes, so Mei and Carolyn can check the rules against them. The builder does not need those notes.

| **No.** | **Requirement**                                                                                                                                                                                                                                           | **Note** |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|
| F-1     | Every item page and every card in search results has an "Add to pull list" button. The item page has a quantity box, starting at 1. A card adds 1. After adding: "Added. 3 lines on your pull list." The header of every page shows "Pull list (3)".      | 1        |
| F-2     | Items with hold_mode DESK show "Call to hold 212-555-0148", a phone link, in place of the button. So does any item at rate 0.                                                                                                                             | 1        |
| F-3     | A pull list takes up to 100 lines. One line is one SKU and a quantity from 1 up to qty_owned. Adding a SKU already on the list raises that line's quantity.                                                                                               | 2        |
| F-4     | No login. The list stays in that browser for 30 days after the last change.                                                                                                                                                                               | 3        |
| F-5     | One pickup date and one return date for the whole list. Both must pass D-4. If not, the page says why and what to do (4.4).                                                                                                                               | 4, 5     |
| F-6     | The site checks with StockLine as soon as both dates are in, again when a date or quantity changes or a line is added, and once more on Send.                                                                                                             | 6        |
| F-7     | Each line shows one of the four states in 4.2, and nothing else. Never show who has a piece or why it is out.                                                                                                                                             | 7        |
| F-8     | Continue and Send stay off until every line is Available or a ticked second hold.                                                                                                                                                                         | 8        |
| F-9     | If anything on the list is taken between the last check and Send, nothing is held. The customer goes back to the list, and the lines that changed are marked.                                                                                             | 9        |
| F-10    | The list shows "Estimated rental" by D-8 and D-9, second-hold lines included, with "Leaves out tax, delivery and damage charges." Rows: "Week 1", then "Week 2, half rate" or "Weeks 2 to 7, half rate", then "Total". The same figure goes to StockLine. | 14, 15   |
| F-11    | The request form has the fields in 4.3.                                                                                                                                                                                                                   | Form     |
| F-12    | If the email belongs to a StockLine customer, the hold goes on that customer. If it belongs to several, on the one who rented most recently. If to none, the site makes a new customer. The visitor is never told which.                                  | 16       |
| F-13    | The form has the same Cloudflare Turnstile check as the contact form.                                                                                                                                                                                     | 17       |
| F-14    | After Send the customer sees the hold number and the date and time it runs to, and gets an email with a private link.                                                                                                                                     | 18       |
| F-15    | The private link opens "Your hold": each line with first or second hold, status and deadline. It works through the 30th day after the return date.                                                                                                        | 18, 20   |
| F-16    | From that page the customer can release the whole hold, after one "Are you sure?". Nothing else can be changed there. The page gives the desk phone and email for that.                                                                                   | 19       |
| F-17    | When a second hold moves up to first, the site works out the new deadline (D-6) and sets it in StockLine. StockLine does not do this by itself.                                                                                                           | 12       |
| F-18    | When the desk extends a hold or changes its lines or dates in StockLine, the site follows. No email for this.                                                                                                                                             | 13       |
| F-19    | The site sends the six emails in 4.6, and no others, to customers and the desk. None when the desk confirms.                                                                                                                                              | Emails   |
| F-20    | If StockLine is down or slow, the pull list stays as it is and the page says the hold was not placed and gives the desk phone and email. The request is not kept to send later.                                                                           | 21       |
| F-21    | The site's copy of a hold is deleted 24 months after the return date.                                                                                                                                                                                     | 22       |
| F-22    | One switch takes the buttons and the pull list pages away and leaves the catalog alone. Holds already made keep working: page, release, deadlines and emails.                                                                                             | 24       |

##### 3.2 Date and price rules

These are the only date and price rules. Put them in one PHP class, used by the pages, routes, jobs and tests. The browser shows results and never works them out itself.

| **No.** | **Rule**                                                                                                                                                                                                                                                      | **Note**    |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|
| D-1     | Every rule is in New York time. Use the named zone America/New_York, never a fixed offset: New York is UTC-4 in summer and UTC-5 in winter. Store and send times in UTC.                                                                                      | 10          |
| D-2     | **Counted day.** A request sent before 5:00:00 PM on a business day counts on that day. Sent at 5:00:00 PM or later, or on a weekend or closed day, it counts on the next business day.                                                                       | 11          |
| D-3     | **First hold.** The deadline is the earlier of: 5:00 PM on the third business day after the counted day; 5:00 PM on the last business day before pickup. The first business day after the counted day is day one.                                             | 10          |
| D-4     | **Dates allowed.** Pickup and return are both business days. Pickup is no earlier than the second business day after the counted day, and no later than 180 calendar days after it. Return is not before pickup, and no more than 56 days (8 weeks) after it. | 4, 5        |
| D-5     | **Second hold.** The deadline is 5:00 PM on the last business day before pickup.                                                                                                                                                                              | 12          |
| D-6     | **Moved up.** When a second hold becomes first, use D-2 and D-3 again, with the moment it moved up in place of the moment of sending.                                                                                                                         | 12          |
| D-7     | **"Ends today" email.** 9:00 AM on the day of a first hold's deadline. If 9:00 AM has already passed when that deadline is set, skip it. Second holds never get one.                                                                                          | Emails      |
| D-8     | **Weeks.** Days from pickup to return, divided by 7, rounded up, and at least 1. Tuesday to the next Tuesday is one week.                                                                                                                                     | 14          |
| D-9     | **Estimate.** Week one is the sum of weekly rate x quantity over all lines. Each later week is half of that. In cents: total = week one x (weeks + 1) / 2, with a half cent rounded up.                                                                       | 14, 15      |
| D-10    | **Closed days** come from StockLine (6.3). Do not write them into the code. For 2026: Jan 1, Jan 19, Feb 16, May 25, Jun 19, Jul 3, Sep 7, Nov 26, Nov 27, Dec 24, Dec 25, Dec 31. Also Jan 1, 2027.                                                          | Closed days |

##### 3.3 Five worked cases

These are Mei's five cases with the answers. They are also test A-1. All times in the first table are New York time, except the column sent to StockLine.

[TABLE]

- **A:** Memorial Day, Mon May 25, is closed, so day one is Tue May 26.

- **B:** sent after 5:00 PM on a Friday, so it counts on Monday.

- **C:** pickup is so close that the second limit in D-3 comes first. Wed Apr 8 is the earliest pickup allowed for this request.

- **D:** Juneteenth, Fri Jun 19, is closed, so day one after moving up is Mon Jun 22. "Sent" on the second row is the moment it moved up. The first deadline goes to StockLine with the hold, the second in a PATCH (6.7). Moving up brings the deadline forward by two days. That is the rule, and the "You moved up" email must give the new deadline.

- **E:** Dec 24 and 25 are closed, so day one is Wed Dec 23, day two Mon Dec 28 and day three Tue Dec 29. New York is on winter time, so 5:00 PM is 22:00 UTC and the 9:00 AM email goes at 14:00 UTC. In A to D it goes at 13:00 UTC.

| **Case** | **Pickup**      | **Return**      | **Days** | **Weeks** | **Week one** | **Later weeks** | **Estimate**   | **web_estimate** |
|----------|-----------------|-----------------|----------|-----------|--------------|-----------------|----------------|------------------|
| A        | Mon Jun 8       | Thu Jun 18      | 10       | 2         | \$840.00     | 1 x \$420.00    | **\$1,260.00** | 126000           |
| B        | Wed Jul 22      | Wed Jul 29      | 7        | 1         | \$365.00     | None            | **\$365.00**   | 36500            |
| C        | Wed Apr 8       | Wed Apr 29      | 21       | 3         | \$511.00     | 2 x \$255.50    | **\$1,022.00** | 102200           |
| D        | Mon Jun 29      | Fri Aug 14      | 46       | 7         | \$225.00     | 6 x \$112.50    | **\$900.00**   | 90000            |
| E        | Mon Jan 4, 2027 | Mon Mar 1, 2027 | 56       | 8         | \$1,150.00   | 7 x \$575.00    | **\$5,175.00** | 517500           |

D's estimate does not change when it moves up. E is exactly 8 weeks, the longest online rental.

#### 4. Pages and screens

##### 4.1 Pages

[TABLE]

- The header link reads "Pull list (3)", and "List (3)" under 700 px. Browser code fills in the number from the cookie, because most pages come from the shared page cache.

- Date fields are plain \<input type="date"\> everywhere, so phones open their own picker. The browser's picker cannot gray out closed days, so the check runs on change. The day is written out under each field: "Tue Mar 31, 2026".

- Remove takes a line off at once. Going back from the form keeps what was typed, in sessionStorage, until the hold is placed or the tab is closed.

- The pull list and form need JavaScript. Without it they show: "To hold pieces without JavaScript, call 212-555-0148 or email holds@halloranprophouse.com." "Your hold" and release work without it.

- /pull-list/, /pull-list/request/ and /hold/ are noindex.

##### 4.2 Line states

[TABLE]

- Clear a tick when the dates or that line's quantity change, or when the piece stops being HELD.

- If a ticked piece turns out to be FREE on Send, place it as a first hold.

- If an item became DESK since it was added, its line shows "Call to hold 212-555-0148". If it left the catalog, it shows "Not available for these dates". Either must be removed to go on.

##### 4.3 Request form

| **Field**                    | **Needed?** | **Rule**                                                                                                                                                | **StockLine field**         |
|------------------------------|-------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------|
| Your name                    | Yes         | 1 to 80 characters                                                                                                                                      | customer contact_name       |
| Company                      | No          | Up to 80                                                                                                                                                | customer company            |
| Email                        | Yes         | A valid address, up to 120                                                                                                                              | customer email              |
| Phone                        | Yes         | Up to 20 characters: digits, spaces, + ( ) - . and 7 to 15 digits. No US format forced                                                                  | customer phone              |
| Production name              | Yes         | 1 to 60                                                                                                                                                 | production_name             |
| Production type              | Yes         | Pick one. Word on the page = StockLine code: Film = FILM, TV = TV, Commercial = COMM, Theater = THTR, Photo shoot = PHOTO, Event = EVENT, Student = EDU | production_type             |
| Job number                   | No          | Up to 30                                                                                                                                                | job_no                      |
| Notes for the desk           | No          | Up to 500                                                                                                                                               | notes                       |
| I have read the rental terms | Yes         | Tick box, not ticked to start. "rental terms" links to /rental-terms/ in a new tab                                                                      | Not sent. We store the time |
| Bot check                    | Yes         | Turnstile widget                                                                                                                                        | Not sent                    |

Trim spaces at both ends before checking. Lengths are StockLine's own limits, in characters. Problems show as red text under the field and as a list at the top that links to each field. A summary beside the form shows lines, pieces, dates, number of second holds and the estimate, as on screen 3.

##### 4.4 Messages

| **When**                              | **Text**                                                                                                                                                    |
|---------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Weekend or closed day                 | "We are closed Mon May 25 (Memorial Day). Pick another day." For a weekend: "We are closed on weekends. Pick another day."                                  |
| Pickup too soon                       | "The earliest pickup online is Wed Apr 8. For anything sooner, call the hold desk at 212-555-0148."                                                         |
| Pickup too late                       | "The latest pickup online is {date}. For later dates, call the hold desk at 212-555-0148."                                                                  |
| Over 8 weeks                          | "The longest rental online is 8 weeks. For longer, call the hold desk at 212-555-0148."                                                                     |
| Return before pickup                  | "Return must be on or after pickup."                                                                                                                        |
| Over what we own                      | "We own 40 of these." The quantity goes to 40                                                                                                               |
| 101st line                            | "A pull list takes up to 100 lines. Send this one first, or call the hold desk at 212-555-0148."                                                            |
| Check failed                          | "We could not check these dates just now. Your list is safe. Try again, or call 212-555-0148 or email holds@halloranprophouse.com." With a Try again button |
| Something changed on Send (F-9)       | At the top of the list: "Nothing was held. Some pieces changed since you last looked." Each changed line is marked "Changed"                                |
| Price changed on Send                 | At the top of the list: "Nothing was held. The estimate changed from \$766.50 to \$790.00. Check it and send again."                                        |
| StockLine down or slow on Send (F-20) | "Your hold was not placed. Your pull list is safe. Try again in a few minutes, or call 212-555-0148 or email holds@halloranprophouse.com."                  |
| Bot check failed                      | "The bot check did not go through. Try it again, or call 212-555-0148."                                                                                     |
| Too many tries (429)                  | "Too many tries in a short time. Wait a minute and try again."                                                                                              |
| Release failed                        | "We could not release this hold just now. Try again, or call 212-555-0148."                                                                                 |
| Private link unknown or ended         | 404 page: "This link does not work or has ended. Call 212-555-0148 or email holds@halloranprophouse.com." Same text for both                                |

##### 4.5 Your hold

| **StockLine line status** | **Word on the page** | **Runs to**                         |
|---------------------------|----------------------|-------------------------------------|
| ACTIVE                    | On hold              | The deadline: "Mon Mar 30, 5:00 PM" |
| CONFIRMED                 | Confirmed            | Blank                               |
| RELEASED                  | Released             | Blank                               |
| LAPSED                    | Ended                | Blank                               |

| **Lines on hold**              | **Box at the top of the page**                                                                                                |
|--------------------------------|-------------------------------------------------------------------------------------------------------------------------------|
| First holds, one deadline      | "First holds run to Mon Mar 30, 5:00 PM New York time. Call or email the desk to confirm."                                    |
| First holds, several deadlines | "The next first hold runs out Mon Mar 30, 5:00 PM New York time. Each line shows its own. Call or email the desk to confirm." |
| Second holds only              | "Second holds wait until Mon Mar 30, 5:00 PM New York time. We email you if one moves up."                                    |
| None, at least one confirmed   | "This hold is confirmed. Call the desk with any questions."                                                                   |
| None, none confirmed           | "This hold has ended. Nothing is on hold now."                                                                                |

The Release button shows while at least one line is on hold and none is confirmed, because StockLine refuses a release once a line is confirmed. It asks once: "Release all 3 lines? You cannot undo this.", with "Release" and "Keep it". The number counts lines still on hold. The page does not show the customer's email, phone or notes, since links get forwarded.

##### 4.6 Emails

Plain text, from "Halloran Prop House" holds@halloranprophouse.com, Reply-To the same address. Dates as in "Mon Mar 30, 5:00 PM New York time".

| **Email**            | **To**   | **When**                                                              | **Subject**                        | **Says**                                                                                                                                                       |
|----------------------|----------|-----------------------------------------------------------------------|------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Hold placed          | Customer | Straight after the hold is made                                       | Hold {no.} is placed: {production} | Pickup and return. Deadline for first holds. For second holds: when they wait until, and that we write if one moves up. Lines. Estimate and what it leaves out |
| New web hold         | holds@   | Straight after the hold is made                                       | New web hold {no.}: {production}   | All form fields as typed, hold number, dates, lines with first or second and deadline, estimate                                                                |
| Your hold ends today | Customer | D-7                                                                   | Hold {no.} ends today at 5:00 PM   | The first-hold lines that end today. Call or reply to confirm or extend                                                                                        |
| You moved up         | Customer | When a second hold becomes first, once StockLine has the new deadline | You moved up to first hold: {item} | The lines that moved up. Their new deadline                                                                                                                    |
| Your hold has ended  | Customer | When lines lapse                                                      | Hold {no.} has ended               | The lines that ended. If others are still on hold or confirmed, says so                                                                                        |
| Hold released        | Customer | When the hold is released, by them or the desk                        | Hold {no.} is released             | The lines released                                                                                                                                             |

- Each customer email ends with the private link and "To confirm, change or extend, reply to this email or call 212-555-0148, Monday to Friday, 9:00 AM to 5:00 PM."

- One email covers all lines in the same change. "Ends today" gives the real time if the desk set one other than 5:00 PM. "You moved up" names the first item and adds "and 2 more" if there are more.

- The desk email carries the typed name, company and phone, because StockLine keeps its own details when the customer already exists (F-12).

##### 4.7 Screens

Mei's screens, draft 3, January 9, 2026. They show layout and wording, not exact sizes. Where a screen and the text of this spec differ, follow the text.

(picture: Item page with quantity box and Add to pull list button, and three search cards, one with Call to hold)

Screen 1: item page and search cards

(picture: Pull list with dates, three lines, estimate panel, and examples of the partial and not available states)

Screen 2: pull list, ready to send, with the other two line states below

(picture: Request form with contact and production fields, bot check, terms box, Send button and summary)

Screen 3: request form

(picture: Your hold page with hold number, deadline box, three lines, desk contact details and Release button)

Screen 4: your hold. Sent Wed Mar 25 for pickup Tue Mar 31, so both limits in D-3 fall on Mon Mar 30

(picture: Pull list and request form on a phone, one column)

Screen 5: phone

#### 5. Data

One cookie, four new tables and two options. Nothing in wp_hph_items changes. This feature starts using its hold_mode, weekly_rate_cents and qty_owned. All DATETIME columns are UTC. Tables are InnoDB, utf8mb4_unicode_520_ci.

##### 5.1 Pull list cookie

hph_pull_list, set by our server in the reply to the pull-list route (6.2). Max-Age 2592000 (30 days), Path=/, Secure, SameSite=Lax. Not HttpOnly, so browser code can read it for the count. Browser code must not write it, and must not keep the list in localStorage: Safari deletes anything a script stored once the customer stays away for 7 days, and Safari is 48% of our visits.

1.2026-03-31.2026-04-14.884120-12-0_802266-2-0_771034-1-1

version . pickup . return . item_id-quantity-second hold ticked, joined by "\_". Dates can be empty.

100 lines take less than 2,100 characters, inside the 4,096 limit. It holds no personal data. Setting it again on each change restarts the 30 days. Opening a page does not. A placed hold clears it.

##### 5.2 Requests

| **Column in wp_hph_hold_requests**              | **Type**                                                          | **Source**         | **Notes**                                                        |
|-------------------------------------------------|-------------------------------------------------------------------|--------------------|------------------------------------------------------------------|
| id                                              | BIGINT UNSIGNED, primary key, auto                                | Us                 |                                                                  |
| request_ref                                     | CHAR(36), unique                                                  | Browser, UUID      | Sent to StockLine as Idempotency-Key and source_ref              |
| content_hash                                    | CHAR(64)                                                          | Us                 | SHA-256 of dates, lines, ticks and form fields                   |
| token_hash                                      | CHAR(64), unique                                                  | Us                 | SHA-256 of the private link token (section 8)                    |
| state                                           | ENUM(SENDING, PLACED, UNCLEAR, FAILED), index                     | Us                 | See 6.5                                                          |
| request_body                                    | TEXT, null                                                        | Us                 | Exact JSON sent to POST /holds. Cleared once the answer is known |
| stockline_hold_id                               | INT UNSIGNED, unique, null                                        | hold_id            |                                                                  |
| hold_no                                         | VARCHAR(20), null                                                 | hold_no            | H-26-00417                                                       |
| hold_status                                     | ENUM(OPEN, CONFIRMED, RELEASED, LAPSED), index, null              | status             |                                                                  |
| customer_id                                     | INT UNSIGNED, null                                                | customer_id        |                                                                  |
| contact_name, company, email, phone             | VARCHAR(80), (80) null, (120), (20)                               | Form               | As typed                                                         |
| production_name, production_type, job_no, notes | VARCHAR(60), ENUM of 7 codes, VARCHAR(30) null, VARCHAR(500) null | Form               |                                                                  |
| terms_accepted_at                               | DATETIME                                                          | Us                 |                                                                  |
| out_date, due_date                              | DATE, index on due_date                                           | out_date, due_date | Follow StockLine if the desk changes them                        |
| web_estimate_cents                              | INT UNSIGNED                                                      | Us                 | As shown to the customer. Never changes later                    |
| sent_at                                         | DATETIME                                                          | Us                 | Moment Send reached us. Used for D-2                             |
| stockline_updated_at                            | DATETIME, null                                                    | updated_at         | To spot stale news                                               |

##### 5.3 Lines

| **Column in wp_hph_hold_lines** | **Type**                                                 | **Source**   | **Notes**                                                                                   |
|---------------------------------|----------------------------------------------------------|--------------|---------------------------------------------------------------------------------------------|
| request_id, line_no             | BIGINT UNSIGNED, SMALLINT UNSIGNED, primary key together | Us, line_no  |                                                                                             |
| item_id                         | INT UNSIGNED                                             | item_id      |                                                                                             |
| sku, item_name                  | VARCHAR(16), VARCHAR(160)                                | wp_hph_items | Copied, so the page still works if the item leaves the catalog                              |
| qty                             | SMALLINT UNSIGNED                                        | qty          |                                                                                             |
| position                        | TINYINT UNSIGNED                                         | position     | 1 or 2                                                                                      |
| status                          | ENUM(ACTIVE, CONFIRMED, RELEASED, LAPSED)                | status       |                                                                                             |
| expires_at                      | DATETIME                                                 | expires_at   | The deadline StockLine holds now                                                            |
| pending_expires_at              | DATETIME, null                                           | Us           | New deadline after moving up, until StockLine has taken it                                  |
| promoted_at                     | DATETIME, null                                           | occurred_at  | Moment it moved up                                                                          |
| remind_at                       | DATETIME, index, null                                    | Us           | 9:00 AM New York on the day of the deadline, in UTC. Null when D-7 says skip, and once sent |

##### 5.4 Events and emails

| **Column in wp_hph_stockline_events** | **Type**                            | **Notes**                                               |
|---------------------------------------|-------------------------------------|---------------------------------------------------------|
| event_id                              | CHAR(36), primary key               | From StockLine. A repeat fails to insert and is ignored |
| type, stockline_hold_id, occurred_at  | VARCHAR(20), INT UNSIGNED, DATETIME |                                                         |
| body                                  | TEXT                                | Raw JSON                                                |
| received_at, processed_at             | DATETIME, DATETIME null with index  | Null until done                                         |
| attempts, last_error                  | TINYINT UNSIGNED, VARCHAR(255) null |                                                         |

| **Column in wp_hph_hold_mail** | **Type**                                                  | **Notes**                                          |
|--------------------------------|-----------------------------------------------------------|----------------------------------------------------|
| id                             | BIGINT UNSIGNED, primary key, auto                        |                                                    |
| request_id                     | BIGINT UNSIGNED, index                                    |                                                    |
| kind                           | ENUM(placed, desk, ends_today, moved_up, ended, released) | The six in 4.6                                     |
| line_nos                       | VARCHAR(400), null                                        | The lines it is about                              |

… (the rest is in the original file)
