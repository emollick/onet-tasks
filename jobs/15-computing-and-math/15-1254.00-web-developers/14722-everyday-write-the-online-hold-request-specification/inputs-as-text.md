# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SPEC-018\_catalog\_search.docx

[Open the file](inputs/SPEC-018_catalog_search.docx) · Word document, 42 KB

Halloran Prop House

**SPEC-018: Catalog search and filters**

| **Ticket** | **Author**   | **Builder**    | **Version** | **Status**                      |
|------------|--------------|----------------|-------------|---------------------------------|
| WEB-351    | Reggie Lewis | Terry Thompson | 1.1         | Approved, C. Cox, June 20, 2025 |

| **Version** | **Date**      | **Change**                                             |
|-------------|---------------|--------------------------------------------------------|
| 1.0         | June 13, 2025 | First issue                                            |
| 1.1         | June 20, 2025 | Width filter in inches only. F-6 page size fixed at 24 |

#### 1. Purpose and scope

This spec describes search and filtering for the prop catalog at www.halloranprophouse.com. Visitors can search the full catalog by word or SKU and narrow it by category, color, period and width. It replaces the category browse pages, which show 60 items each and cannot be searched.

In scope: the search page, the search route on our server, the search index and the nightly sync changes that feed it.

Out of scope: availability by date, saved searches, search by image, changes to item pages.

#### 2. Users and activities

| **User**                        | **What they do here**                                                        |
|---------------------------------|------------------------------------------------------------------------------|
| Set decorator, shopper, stylist | Searches by word or SKU, filters, opens items, sends the link to a colleague |
| Hold desk                       | Finds a SKU while on the phone with a customer                               |
| Search engine                   | Reads category and item pages. Filtered result pages are not indexed         |

#### 3. Features

Each requirement has a number. Use it in commits, tickets and test notes.

| **No.** | **Requirement**                                                                                                                                 |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| F-1     | One search box at the top of /props/. It searches item name, category and SKU. A full SKU such as HPH-04417 goes straight to the item page.     |
| F-2     | Words are matched from the start: "cred" finds "credenza". All words must match. Two letters or fewer are ignored.                              |
| F-3     | Filters: category (one), color (several), period (several), width in inches (from, to). Choices in one filter are OR, filters together are AND. |
| F-4     | Each filter choice shows how many items it would give. Choices with no items are hidden.                                                        |
| F-5     | Search, filters, sort and page number are all in the URL query string. Back, forward and shared links give the same results.                    |
| F-6     | 24 results a page. Sort by best match (with search words), name, or weekly rate. Default without search words is name.                          |
| F-7     | Each result card shows photo, name, SKU, weekly rate and quantity owned. Rate 0 shows as "Price on application".                                |
| F-8     | No results: show the search words, a "clear filters" link and the desk phone number.                                                            |

#### 4. Pages and screens

| **Page** | **URL**                  | **Notes**                                                                                    |
|----------|--------------------------|----------------------------------------------------------------------------------------------|
| Search   | /props/                  | Filters on the left at 900 px and wider. Below that, a Filters button opens them full screen |
| Category | /props/{category}/       | Same page with category set. This is the version search engines index                        |
| Item     | /props/{category}/{sku}/ | Adds a "Back to results" link. Nothing else changes                                          |

The page works without JavaScript: the form is sent with GET and the server draws the results. With JavaScript, results are fetched and replaced without a page load.

#### 5. Data

One new table, filled by the nightly sync from StockLine.

| **Column in wp_hph_items** | **Type**                            | **Source in StockLine** | **Notes**                        |
|----------------------------|-------------------------------------|-------------------------|----------------------------------|
| stockline_item_id          | INT UNSIGNED, primary key           | item_id                 |                                  |
| sku                        | VARCHAR(16), unique                 | sku                     | HPH- and five digits             |
| name                       | VARCHAR(160), full-text index       | name                    |                                  |
| category                   | VARCHAR(60), index, full-text index | category                |                                  |
| colour, period             | VARCHAR(40), index                  | WordPress item fields   | Blank allowed, entered by us     |
| width_in                   | DECIMAL(5,1)                        | WordPress item field    | Blank allowed, entered by us     |
| weekly_rate_cents          | INT UNSIGNED                        | weekly_rate             | Cents. 0 is price on application |
| qty_owned                  | SMALLINT UNSIGNED                   | qty_owned               |                                  |
| hold_mode                  | ENUM(ONLINE, DESK)                  | hold_mode               | Stored now, not used yet         |
| post_id                    | BIGINT UNSIGNED, unique             |                         | WordPress item post              |
| synced_at                  | DATETIME                            |                         | UTC                              |

An item that disappears from StockLine is removed from the table and its page is set to draft.

#### 6. Interfaces and protocols

##### 6.1 Search route (ours)

GET /wp-json/hph/v1/items over HTTPS. Public, read only, JSON.

| **Parameter**        | **Type**           | **Rule**               |
|----------------------|--------------------|------------------------|
| q                    | string             | Up to 80 characters    |
| category             | string             | Must exist             |
| colour, period       | string, comma list | Unknown values ignored |
| width_min, width_max | number             | 0 to 999.9             |
| sort                 | string             | match, name, rate      |
| page                 | integer            | 1 or more              |

| **Reply**              | **When**                          | **Page does**                                                   |
|------------------------|-----------------------------------|-----------------------------------------------------------------|
| 200                    | Results, also when there are none | Draw results                                                    |
| 400                    | A parameter breaks its rule       | Show "Check your filters", keep the old results                 |
| 500 or no reply in 8 s | Our fault                         | Show "Search is not working just now" and the desk phone number |

##### 6.2 StockLine catalog sync

GET /items, StockLine API v2, over HTTPS (TLS 1.2 or later) with an OAuth 2.0 client credentials token, scope items:read. Runs nightly from cron through WP-CLI. Uses updated_since with the start time of the last good run, then follows next_cursor. On an error the run stops, keeps what it has and tries again the next night. Two failures in a row send an email to Systems.

#### 7. Software, languages and servers

| **Part**         | **Used here**                                                                                   |
|------------------|-------------------------------------------------------------------------------------------------|
| Server           | web01: DigitalOcean, 4 vCPU, 8 GB RAM, 160 GB SSD. Staging web-stg: 2 vCPU, 4 GB RAM, 80 GB SSD |
| Operating system | Ubuntu 24.04 LTS                                                                                |
| Web server       | nginx 1.24, HTTP/2                                                                              |
| Server language  | PHP 8.3, in our plugin hph-catalog                                                              |
| CMS              | WordPress 6.8                                                                                   |
| Database         | MariaDB 10.11, InnoDB, full-text index                                                          |
| Cache            | Redis 7.0 object cache, nginx page cache 10 minutes                                             |
| Browser code     | JavaScript ES2020 modules, no framework, Sass. Built with @wordpress/scripts on Node 22         |
| Code and release | Git, GitHub repo hph-web, GitHub Actions                                                        |

Nothing new is installed on the server for this feature.

#### 8. Security and privacy

- All input is checked against the rules in 6.1 and used only in prepared SQL statements.

- All output is escaped for where it goes: HTML, attribute or URL.

- Search words are not stored against a person. No cookies are added.

- Route limited to 60 requests a minute per IP address in nginx.

#### 9. Accessibility, browsers and performance

These limits apply to all our specs unless the spec says otherwise.

| **Subject**   | **Limit**                                                                                                                                        |
|---------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| Accessibility | WCAG 2.2 level AA. Works by keyboard alone. Changes on the page are announced to screen readers                                                  |
| Browsers      | Current and previous version of Chrome, Edge, Firefox and Safari. Safari on iOS 17 and later, Chrome on Android                                  |
| Screen widths | 320 px and up, no sideways scrolling                                                                                                             |
| Page speed    | Largest Contentful Paint 2.5 s or less on a mid-range phone on 4G, Interaction to Next Paint 200 ms or less, Cumulative Layout Shift 0.1 or less |
| Our routes    | 95% of replies within 500 ms, not counting time spent waiting on another system                                                                  |

Size for this feature: about 19,000 items, 30 searches a minute at the busiest.

#### 10. Release and going back

- Order: database change, sync, route, page. The old browse pages stay until the new page is live.

- Switch: option hph_search_enabled. Off brings back the old browse pages.

- Full rollback: point "current" at the previous release. The new table can stay.

#### 11. Acceptance

The build is done when all of these are true on staging.

| **No.** | **Check**                                                                  | **Covers**    |
|---------|----------------------------------------------------------------------------|---------------|
| A-1     | "cred walnut" lists only items with both words, best match first           | F-1, F-2, F-6 |
| A-2     | HPH-04417 in the search box opens the bentwood chair                       | F-1           |
| A-3     | Two colors and one period give the same count as the same query run in SQL | F-3, F-4      |
| A-4     | A filtered URL pasted into another browser shows the same results          | F-5           |
| A-5     | An item at rate 0 shows "Price on application"                             | F-7           |
| A-6     | The page can be used from search to item by keyboard only                  | Section 9     |
| A-7     | With the switch off, the old browse pages are back                         | Section 10    |

#### 12. Open points

None.

## hold\_log\_2025\_Q4.xlsx

[Open the file](inputs/hold_log_2025_Q4.xlsx) · Excel workbook, 45 KB

**Sheet: Holds Q4 2025**

| Hold no. | Received | Came in by | Company | Production | Type | Lines | Of which 2nd holds | Pickup | Return | Outcome | Taken by |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H-25-02104 | 2025-10-01 11:34 | Walk-in | Greenpoint Short Film Co-op | Laundry Day | Film | 41 | 1 | 2025-10-13 | 2025-10-27 | Lapsed | MS |
| H-25-02105 | 2025-10-01 12:05 | Phone |   | Thesis film, untitled | Student | 5 | 0 | 2025-10-14 | 2025-10-21 | Confirmed | MS |
| H-25-02106 | 2025-10-01 12:20 | Phone |   | Thesis film | Student | 3 | 0 | 2025-10-09 | 2025-10-29 | Lapsed | MS |
| H-25-02107 | 2025-10-01 12:58 | Phone | Ninth Street Pictures | The Understudy | TV | 11 | 1 | 2025-10-13 | 2025-10-27 | Confirmed | KB |
| H-25-02108 | 2025-10-01 13:02 | Email | Harbor Light Television | Precinct 9, S2 | TV | 11 | 0 | 2025-10-13 | 2025-11-03 | Confirmed | MS |
| H-25-02109 | 2025-10-01 13:03 | Phone | Pell Street Theater Lab | Two Rooms | Theater | 7 | 0 | 2025-10-06 | 2025-10-13 | Confirmed | JW |
| H-25-02110 | 2025-10-01 13:11 | Phone | Barrow Street Players | The Cherry Orchard | Theater | 2 | 1 | 2025-10-06 | 2025-10-27 | Confirmed | KB |
| H-25-02111 | 2025-10-01 13:23 | Email |   | Test shoot | Photo shoot | 2 | 0 | 2025-10-06 | 2025-10-13 | Released | KB |
| H-25-02112 | 2025-10-01 15:17 | Phone | Harbor Light Television | Precinct 9, S2 | TV | 5 | 0 | 2025-10-08 | 2026-01-02 | Confirmed | MS |
| H-25-02113 | 2025-10-01 15:19 | Phone | Marlow &amp; Finch Studio | Spring lookbook | Photo shoot | 4 | 0 | 2025-10-10 | 2025-10-17 | Lapsed | MS |
| H-25-02114 | 2025-10-02 09:31 | Walk-in |   | Thesis film, untitled | Student | 2 | 1 | 2025-10-06 | 2025-10-13 | Confirmed | MS |
| H-25-02115 | 2025-10-02 10:05 | Phone |   | Thesis film | Student | 8 | 0 | 2025-10-13 | 2025-10-20 | Confirmed | MS |
| H-25-02116 | 2025-10-02 10:55 | Walk-in | Harbor Light Television | Precinct 9, S2 | TV | 43 | 0 | 2025-10-17 | 2025-10-24 | Confirmed | JW |
| H-25-02117 | 2025-10-02 11:03 | Email | Morrow Opera Workshop | La Boheme | Theater | 14 | 3 | 2025-10-06 | 2025-10-13 | Lapsed | MS |
| H-25-02118 | 2025-10-02 11:15 | Phone | Pell Street Theater Lab | Two Rooms | Theater | 7 | 0 | 2025-10-15 | 2025-10-22 | Confirmed | MS |
| H-25-02119 | 2025-10-02 11:40 | Email | Ninth Street Pictures | The Understudy | TV | 9 | 0 | 2025-10-09 | 2025-10-30 | Confirmed | KB |
| H-25-02120 | 2025-10-02 11:42 | Email | Barrow Street Players | The Cherry Orchard | Theater | 13 | 0 | 2025-10-10 | 2025-10-14 | Confirmed | MS |
| H-25-02121 | 2025-10-02 11:53 | Phone |   | Thesis film, untitled | Student | 2 | 0 | 2025-10-06 | 2025-10-27 | Confirmed | MS |
| H-25-02122 | 2025-10-02 12:25 | Walk-in | Kestrel Lane Productions | Low Tide | Film | 31 | 0 | 2025-10-20 | 2025-11-03 | Confirmed | MS |
| H-25-02123 | 2025-10-02 13:08 | Phone | Tandem Events NYC | Product launch | Event | 8 | 0 | 2025-10-17 | 2025-12-12 | Lapsed | KB |
| H-25-02124 | 2025-10-02 13:23 | Phone | Barrow Street Players | The Cherry Orchard | Theater | 4 | 0 | 2025-10-21 | 2025-11-04 | Confirmed | MS |
| H-25-02125 | 2025-10-02 13:55 | Email |   | Test shoot | Photo shoot | 4 | 0 | 2025-10-15 | 2026-01-06 | Confirmed | JW |
| H-25-02126 | 2025-10-02 14:36 | Phone | Saltbox Casting &amp; Film | Insurance spot | Commercial | 8 | 0 | 2025-10-13 | 2025-10-20 | Confirmed | JW |
| H-25-02127 | 2025-10-02 14:45 | Phone | Saltbox Casting &amp; Film | Insurance spot | Commercial | 6 | 0 | 2025-10-17 | 2025-12-01 | Lapsed | KB |
| H-25-02128 | 2025-10-02 15:14 | Email | Saltbox Casting &amp; Film | Insurance spot | Commercial | 5 | 1 | 2025-10-07 | 2025-10-28 | Confirmed | MS |
| H-25-02129 | 2025-10-02 15:15 | Email | Blue Awning Media | Morning set refresh | TV | 44 | 1 | 2025-10-17 | 2025-10-23 | Lapsed | KB |
| H-25-02130 | 2025-10-02 15:23 | Phone | Greenpoint Short Film Co-op | Laundry Day | Film | 18 | 0 | 2025-10-13 | 2025-10-27 | Confirmed | KB |
| H-25-02131 | 2025-10-03 09:56 | Phone | Tandem Events NYC | Product launch | Event | 8 | 0 | 2025-10-06 | 2025-10-13 | Lapsed | MS |
| H-25-02132 | 2025-10-03 10:13 | Email | Ninth Street Pictures | The Understudy | TV | 5 | 1 | 2025-10-09 | 2025-10-16 | Confirmed | JW |
| H-25-02133 | 2025-10-03 10:41 | Walk-in | Copperline Creative | Coffee spot, 30s | Commercial | 16 | 1 | 2025-10-16 | 2025-11-13 | Confirmed | JW |
| H-25-02134 | 2025-10-03 11:03 | Phone | Copperline Creative | Coffee spot, 30s | Commercial | 5 | 3 | 2025-10-06 | 2025-10-13 | Confirmed | MS |
| H-25-02135 | 2025-10-03 11:14 | Email | Okafor Stills | Furniture editorial | Photo shoot | 3 | 1 | 2025-10-21 | 2025-11-04 | Released | MS |
| H-25-02136 | 2025-10-03 12:13 | Phone | Copperline Creative | Coffee spot, 30s | Commercial | 4 | 0 | 2025-10-15 | 2025-10-21 | Lapsed | JW |
| H-25-02137 | 2025-10-03 12:14 | Email | Juniper Row Films | The Long Weekend | Film | 44 | 0 | 2025-11-11 | 2025-11-17 | Confirmed | JW |
| H-25-02138 | 2025-10-03 12:59 | Walk-in |   | Thesis film | Student | 5 | 0 | 2025-10-27 | 2025-11-03 | Confirmed | MS |
| H-25-02139 | 2025-10-03 14:06 | Email | Okafor Stills | Furniture editorial | Photo shoot | 18 | 0 | 2025-10-06 | 2025-10-20 | Confirmed | MS |
| H-25-02140 | 2025-10-03 15:30 | Email | Ninth Street Pictures | The Understudy | TV | 15 | 0 | 2025-10-20 | 2025-11-17 | Confirmed | JW |
| H-25-02141 | 2025-10-03 15:30 | Email | Harbor Light Television | Precinct 9, S2 | TV | 7 | 0 | 2025-10-16 | 2025-11-05 | Confirmed | KB |
| H-25-02142 | 2025-10-03 16:59 | Email |   | Thesis film, untitled | Student | 2 | 0 | 2025-10-06 | 2025-11-14 | Confirmed | JW |
| H-25-02143 | 2025-10-06 10:00 | Walk-in | Marlow &amp; Finch Studio | Spring lookbook | Photo shoot | 5 | 0 | 2025-10-09 | 2025-10-23 | Lapsed | KB |
| H-25-02144 | 2025-10-06 10:53 | Email | Harbor Light Television | Precinct 9, S2 | TV | 37 | 0 | 2025-10-13 | 2025-10-27 | Confirmed | MS |
| H-25-02145 | 2025-10-06 11:37 | Phone | Harbor Light Television | Precinct 9, S2 | TV | 12 | 0 | 2025-10-17 | 2025-10-28 | Lapsed | MS |
| H-25-02146 | 2025-10-06 11:54 | Walk-in | Copperline Creative | Bank campaign | Commercial | 7 | 0 | 2025-10-15 | 2025-10-29 | Lapsed | MS |
| H-25-02147 | 2025-10-06 12:35 | Email | Tandem Events NYC | Product launch | Event | 3 | 0 | 2025-10-10 | 2025-10-16 | Released | MS |
| H-25-02148 | 2025-10-06 12:41 | Email | Morrow Opera Workshop | La Boheme | Theater | 1 | 0 | 2025-10-20 | 2025-12-01 | Confirmed | MS |
| H-25-02149 | 2025-10-06 12:44 | Phone |   | Thesis film | Student | 1 | 0 | 2025-10-13 | 2025-10-20 | Confirmed | JW |
| H-25-02150 | 2025-10-06 14:12 | Email | Tandem Events NYC | Product launch | Event | 5 | 0 | 2025-10-27 | 2025-11-03 | Lapsed | MS |
| H-25-02151 | 2025-10-06 14:28 | Email | Harbor Light Television | Precinct 9, S2 | TV | 24 | 0 | 2025-10-17 | 2026-01-09 | Confirmed | MS |
| H-25-02152 | 2025-10-06 15:04 | Phone | Wexler Window Display | Holiday windows | Event | 41 | 2 | 2025-10-13 | 2025-10-20 | Confirmed | JW |
| H-25-02153 | 2025-10-06 15:25 | Email | Marlow &amp; Finch Studio | Spring lookbook | Photo shoot | 7 | 0 | 2025-10-16 | 2025-10-22 | Confirmed | MS |
| H-25-02154 | 2025-10-06 16:36 | Phone |   | Test shoot | Photo shoot | 15 | 0 | 2025-10-10 | 2025-11-21 | Confirmed | JW |
| H-25-02155 | 2025-10-07 10:23 | Phone | Blue Awning Media | Morning set refresh | TV | 3 | 1 | 2025-10-13 | 2025-10-27 | Confirmed | JW |
| H-25-02156 | 2025-10-07 11:40 | Phone | Barrow Street Players | The Cherry Orchard | Theater | 7 | 0 | 2025-10-17 | 2025-11-07 | Confirmed | MS |
| H-25-02157 | 2025-10-07 12:26 | Email |   | Thesis film, untitled | Student | 1 | 0 | 2025-11-24 | 2025-12-01 | Confirmed | MS |
| H-25-02158 | 2025-10-07 13:09 | Email |   | Thesis film | Student | 5 | 1 | 2025-10-10 | 2025-10-17 | Confirmed | JW |
| H-25-02159 | 2025-10-07 13:11 | Email | Blue Awning Media | Morning set refresh | TV | 4 | 0 | 2025-10-13 | 2025-10-27 | Confirmed | MS |
| H-25-02160 | 2025-10-07 13:45 | Phone | Tandem Events NYC | Winter gala | Event | 2 | 0 | 2025-10-16 | 2025-10-23 | Confirmed | JW |
| H-25-02161 | 2025-10-07 14:29 | Walk-in | Harbor Light Television | Precinct 9, S2 | TV | 1 | 0 | 2025-10-13 | 2025-10-27 | Confirmed | KB |
| H-25-02162 | 2025-10-07 15:07 | Phone | Harbor Light Television | Precinct 9, S2 | TV | 13 | 0 | 2025-10-16 | 2025-10-30 | Confirmed | JW |

… (600 more rows in the original file)

## hold\_request\_screens.pdf

[Open the file](inputs/hold_request_screens.pdf) · PDF, 13 KB

```
--- page 1 of 5 ---
Screen 1: item page and search card
Hold requests, screens, draft 3, Mei Sanchez, 9 Jan 2026. Not to scale.
www.halloranprophouse.com/props/seating/HPH-04417/
HALLORAN PROP HOUSE
Props    Terms    Contact
Pull list (3)
Bentwood cafe chair, black
HPH-04417    Seating
$18.00 a week each
We own 40
Quantity
12
Add to pull list
Added. 3 lines on your pull list.
Cards in search results
Banker's lamp, brass
HPH-10283
$35.00 a week
Add to pull list
Enamel pendant light, white
HPH-11862
$28.00 a week
Add to pull list
Upright piano, non-playing
HPH-15907
Price on application
Call to hold 212-555-0148

--- page 2 of 5 ---
Screen 2: pull list, ready to send
Hold requests, screens, draft 3, Mei Sanchez, 9 Jan 2026. Not to scale.
www.halloranprophouse.com/pull-list/
HALLORAN PROP HOUSE
Props    Terms    Contact
Pull list (3)
Your pull list
Pickup
Tue Mar 31, 2026
Return
Tue Apr 14, 2026
2 weeks
Item
Qty
Rate/wk
For these dates
Bentwood cafe chair, black
HPH-04417
12
$18.00
Available
Remove
Banker's lamp, brass, green shade
HPH-10283
2
$35.00
Available
Remove
Credenza, walnut, 1960s, 72 in
HPH-07750
1
$225.00
On hold, second hold possible
Take the second hold
Remove
Estimated rental
Week 1
$511.00
Week 2, half rate
$255.50
Total
$766.50
Leaves out tax, delivery and
damage charges.
Continue
A hold is free.
What the other two states look like
Enamel pendant light, white, 14 in
HPH-11862
6
Only 4 available
Lower the quantity or remove this line.
Remove
Wall phone, rotary, beige
HPH-02039
1
Not available for these dates
Remove this line to go on.
Remove

--- page 3 of 5 ---
Screen 3: request form
Hold requests, screens, draft 3, Mei Sanchez, 9 Jan 2026. Not to scale.
www.halloranprophouse.com/pull-list/request/
HALLORAN PROP HOUSE
Props    Terms    Contact
Pull list (3)
Send your hold request
Your name
Dana Whitlock
Company (optional)
Ninth Street Pictures
Email
dana@ninthstreetpictures.com
Phone
+1 917 555 0122
Production name
The Understudy
Production type
TV
Job number (optional)
NSP-2231
Notes for the desk (optional)
Chairs should match if you can.
Bot check
I have read the rental terms
Send hold request
Back to pull list
Your request
3 lines, 15 pieces
Pickup Tue Mar 31, 2026
Return Tue Apr 14, 2026
1 second hold
Estimated rental $766.50
Problem with a field: red text under it, plus a list of problems at the top that links to each field.

--- page 4 of 5 ---
Screen 4: your hold
Hold requests, screens, draft 3, Mei Sanchez, 9 Jan 2026. Not to scale.
www.halloranprophouse.com/hold/... (private link)
HALLORAN PROP HOUSE
Props    Terms    Contact
Pull list (3)
Hold H-26-00417
The Understudy    Pickup Tue Mar 31, 2026    Return Tue Apr 14, 2026    Sent Wed Mar 25, 10:12 AM
First holds run to Mon Mar 30, 5:00 PM New York time. Call or email the desk to confirm.
Item
Qty
Hold
Status
Runs to
Bentwood cafe chair, black
HPH-04417
12
First
On hold
Mon Mar 30, 5:00 PM
Banker's lamp, brass, green shade
HPH-10283
2
First
On hold
Mon Mar 30, 5:00 PM
Credenza, walnut, 1960s, 72 in
HPH-07750
1
Second
On hold
Mon Mar 30, 5:00 PM
Release this hold
Asks once: "Release all 3 lines? You cannot undo this."
Hold desk
212-555-0148
holds@halloranprophouse.com
Mon to Fri, 9:00 AM to 5:00 PM
Changes and extensions: call us.
Line status words: On hold, Confirmed, Released, Ended.
People also land here right after sending, with "Your hold is placed. We emailed you this link." at the top.

--- page 5 of 5 ---
Screen 5: phone
Hold requests, screens, draft 3, Mei Sanchez, 9 Jan 2026. Not to scale.
HALLORAN PROP HOUSE
List (3)
Your pull list
Pickup
Mar 31, 2026
Return
Apr 14, 2026
Bentwood cafe chair, black
HPH-04417   $18.00
Available
12
Remove
Banker's lamp, brass
HPH-10283   $35.00
Available
2
Remove
Credenza, walnut, 72 in
HPH-07750   $225.00
On hold, second hold possible
1
Remove
Take the second hold
Estimated rental
$766.50
Continue
HALLORAN PROP HOUSE
List (3)
Send your hold
Your name
Dana Whitlock
Company (optional)
Ninth Street Pictures
Email
dana@ninthstreetpictures.com
Phone
+1 917 555 0122
Production name
The Understudy
Production type
TV
Job number (optional)
NSP-2231
Notes, bot check and terms follow.
Send hold request
One column under 700 px.
Estimate and Continue stay at the
bottom of the screen on the list.
Date fields open the phone's own
date picker.
```

## hold\_requests\_decisions\_2026-01-08.docx

[Open the file](inputs/hold_requests_decisions_2026-01-08.docx) · Word document, 40 KB

#### Online hold requests: what we decided

Meeting: Thursday, January 8, 2026, 2:00 PM, showroom office  
There: Carolyn Cox (operations), Mei Sanchez (hold desk), Agnieszka Estrada (warehouse), Thuy Russell (systems), Reggie Lewis (web)  
Notes: Mei Sanchez. Approved by Graciela Moretti, January 9, 2026.

##### The idea

Today a decorator finds pieces on our site, then phones or emails the hold desk with a list of SKUs. We type it into StockLine. From March they build a pull list on the site, pick dates, see what is free and send the hold themselves. It goes straight into StockLine. The desk still does everything after that: insurance, contract, pickup.

##### Pull list and dates

1.  Every item page and every card in search results gets an "Add to pull list" button. Items StockLine marks DESK show "Call to hold" with the desk phone number instead. These are the very large pieces and anything priced on application.

2.  A pull list takes up to 100 lines. One line is one SKU and a quantity, and the quantity cannot be more than we own.

3.  No login. The list stays in that browser for 30 days after the last change.

4.  One pickup date and one return date for the whole list. Both must be days we are open: Monday to Friday, not a closed day.

5.  Earliest pickup is two business days after the request. Latest pickup is 180 days out. Longest online rental is 8 weeks. Outside those limits the page says to call the desk.

##### What is free

6.  Check with StockLine as soon as both dates are in, again when the customer changes a date or a quantity, and once more when they press Send.

7.  Customers see four things: "Available"; "Only N available" (they lower the number or remove the line); "On hold, second hold possible" (they tick a box to take the second hold, or remove the line); "Not available for these dates" (they remove the line). Never show who has the piece or why it is out.

8.  Send stays off until every line is either Available or a ticked second hold.

9.  If something gets taken between the last check and Send, nothing is held. Take the customer back to the list and show what changed.

##### How long a hold lasts

10. A first hold runs to 5:00 PM New York time on the third business day after the request. It never runs past 5:00 PM on the last business day before pickup. Whichever comes first.

11. A request sent at 5:00 PM or later, or on a weekend or closed day, counts as sent on the next business day.

12. A second hold does not run down while it is second. It waits until 5:00 PM on the last business day before pickup, then lapses. If it moves up to first before that, it gets three business days from the moment it moved up, same rules as above.

13. StockLine lapses holds by itself at the time we give it. The desk can extend a hold or change lines in StockLine when a customer calls, and the site has to follow along. No email from the site when the desk does this.

##### Estimate

14. The weekly rate covers the first week. Each week after that is half the weekly rate. A week is seven days counted from pickup, and part of a week counts as a full week. Pick up Tuesday, return the next Tuesday: one week.

15. Show it as "Estimated rental", with second-hold lines included, and say it leaves out tax, delivery and damage charges. Send the same figure to StockLine so the desk sees what the customer saw.

##### The request form

| **Field**                    | **Needed?** | **Notes**                                                            |
|------------------------------|-------------|----------------------------------------------------------------------|
| Your name                    | Yes         |                                                                      |
| Company                      | No          | Students and small shoots often have none                            |
| Email                        | Yes         | Where the link goes                                                  |
| Phone                        | Yes         | Outside the US too                                                   |
| Production name              | Yes         |                                                                      |
| Production type              | Yes         | Film, TV, Commercial, Theater, Photo shoot, Event, Student. Pick one |
| Job number                   | No          |                                                                      |
| Notes for the desk           | No          |                                                                      |
| I have read the rental terms | Yes         | Tick box, links to /rental-terms/                                    |

16. If the email already belongs to a customer in StockLine, use that customer. If it belongs to more than one, use the one who rented most recently. If nobody, make a new one. Do not tell the visitor which of these happened.

17. Same bot check as the contact form.

##### After they send it

18. The customer sees the hold number and the date and time it runs to. They get an email with a private link to a "Your hold" page. The page shows each line, its first or second hold, its status and its deadline.

19. From that page the customer can release the whole hold, after one "Are you sure?". They cannot release single lines, change lines, extend or confirm there. For those they call or email the desk.

20. The link works until 30 days after the return date.

21. If StockLine is down or slow, keep the pull list as it is, say the hold was not placed, and give the desk phone and email. We do not want the site to save requests and send them later.

##### Emails

| **Email**            | **To**                      | **When**                                                 |
|----------------------|-----------------------------|----------------------------------------------------------|
| Hold placed          | Customer                    | Straight after the hold is made                          |
| New web hold         | holds@halloranprophouse.com | Straight after the hold is made                          |
| Your hold ends today | Customer                    | 9:00 AM on the day a first hold runs out                 |
| You moved up         | Customer                    | When a second hold becomes first. Gives the new deadline |
| Your hold has ended  | Customer                    | When lines lapse                                         |
| Hold released        | Customer                    | When the hold is released, by them or by the desk        |

All from holds@halloranprophouse.com, with replies going to the desk. If 9:00 AM has already passed when a deadline is set for that same day, skip the "ends today" email. No email when the desk confirms. They send the contract themselves.

##### Not in this round

Customer accounts and logins. Online payment or deposits. Uploading insurance certificates. Booking delivery. Changing a hold on the site. Saving requests while StockLine is down.

##### Other points

22. StockLine is the record. The site keeps its own copy of a request for 24 months after the return date, then deletes it.

23. Desk hours are 9:00 AM to 5:00 PM, Monday to Friday. Phone 212-555-0148.

24. Dates: Terry starts building Monday, February 2. On staging Monday, March 2. The desk tries it through Friday, March 13. Live Tuesday, March 24. If it goes wrong we want one switch that takes the buttons and pages away and leaves the catalog alone. Holds already made must keep working.

##### Closed days 2026

Jan 1, Jan 19, Feb 16, May 25, Jun 19, Jul 3, Sep 7, Nov 26, Nov 27, Dec 24, Dec 25, Dec 31. Also Jan 1, 2027. StockLine has the same list.

##### Cases to work through in the spec

Dates are what the desk gets asked about most. Please put these five in the spec with the answers: the deadline in New York time and as sent to StockLine, when the "ends today" email goes, and the estimate.

| **Case** | **Sent**             | **Pickup**      | **Return**      | **Week-one total** | **Note**                                                                                         |
|----------|----------------------|-----------------|-----------------|--------------------|--------------------------------------------------------------------------------------------------|
| A        | Fri May 22, 4:40 PM  | Mon Jun 8       | Thu Jun 18      | \$840.00           | First hold                                                                                       |
| B        | Fri Jul 10, 5:20 PM  | Wed Jul 22      | Wed Jul 29      | \$365.00           | First hold                                                                                       |
| C        | Mon Apr 6, 10:15 AM  | Wed Apr 8       | Wed Apr 29      | \$511.00           | First hold                                                                                       |
| D        | Mon Jun 15, 3:00 PM  | Mon Jun 29      | Fri Aug 14      | \$225.00           | One line, second hold. Moves up to first Thu Jun 18, 2:10 PM. Give the deadline before and after |
| E        | Tue Dec 22, 11:00 AM | Mon Jan 4, 2027 | Mon Mar 1, 2027 | \$1,150.00         | First hold                                                                                       |

## stockline\_api\_v2.yaml

[Open the file](inputs/stockline_api_v2.yaml) · YAML, 16 KB

```
openapi: 3.0.3
info:
  title: StockLine Rental API
  version: "2.8"
  description: |
    REST API for StockLine Rental, cloud edition.

    Transport
      HTTPS only, TLS 1.2 or 1.3. JSON request and response bodies, UTF-8.

    Authentication
      OAuth 2.0 client credentials. Request a token from /oauth/token and send it
      as "Authorization: Bearer <token>". Tokens last 3600 seconds. There is no
      refresh token; ask for a new one. Scopes are set on the client record.

    Dates and times
      Rental dates (out_date, due_date) are plain calendar dates, YYYY-MM-DD, in
      the account's local time zone. All timestamps are UTC, ISO 8601, with a
      trailing Z, e.g. 2026-04-02T21:00:00Z.

    Money
      Integers, US cents.

    Rate limit
      60 requests per minute per client. Over the limit you get 429 with a
      Retry-After header in seconds.

    Sandbox
      Same API, separate data, reset every Sunday at 04:00 UTC. Sandbox and live
      use different client IDs, secrets and webhook signing keys.
  contact:
    name: StockLine Integrations
    email: integrations@stocklinerental.com
servers:
  - url: https://halloran.api.stocklinerental.com/v2
    description: Live
  - url: https://halloran-sandbox.api.stocklinerental.com/v2
    description: Sandbox
security:
  - oauth: []

paths:
  /oauth/token:
    post:
      summary: Get an access token
      security: []
      requestBody:
        required: true
        content:
          application/x-www-form-urlencoded:
            schema:
              type: object
              required: [grant_type, client_id, client_secret]
              properties:
                grant_type: {type: string, enum: [client_credentials]}
                client_id: {type: string}
                client_secret: {type: string}
                scope: {type: string, example: "items:read holds:write customers:write"}
      responses:
        "200":
          description: Token issued
          content:
            application/json:
              example: {access_token: "eyJhbGciOi...", token_type: Bearer, expires_in: 3600}
        "401": {$ref: "#/components/responses/Error"}

  /items:
    get:
      summary: List items, for catalog sync
      description: Scope items:read. Cursor paging, 500 items per page.
      parameters:
        - {name: updated_since, in: query, schema: {type: string, format: date-time}}
        - {name: cursor, in: query, schema: {type: string}}
      responses:
        "200":
          description: A page of items
          content:
            application/json:
              schema:
                type: object
                properties:
                  items: {type: array, items: {$ref: "#/components/schemas/Item"}}
                  next_cursor: {type: string, nullable: true}

  /availability:
    post:
      summary: Check availability for a set of items on one pair of dates
      description: |
        Scope items:read. Read only, nothing is reserved. Up to 50 items per call.
        Results come back in the order sent.
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [out_date, due_date, items]
              properties:
                out_date: {type: string, format: date}
                due_date: {type: string, format: date}
                items:
                  type: array
                  minItems: 1
                  maxItems: 50
                  items:
                    type: object
                    required: [item_id, qty]
                    properties:
                      item_id: {type: integer}
                      qty: {type: integer, minimum: 1}
            example:
              out_date: "2026-04-14"
              due_date: "2026-04-28"
              items: [{item_id: 884120, qty: 10}, {item_id: 771034, qty: 1}]
      responses:
        "200":
          description: One result per item
          content:
            application/json:
              schema:
                type: object
                properties:
                  results:
                    type: array
                    items: {$ref: "#/components/schemas/AvailabilityResult"}
              example:
                results:
                  - {item_id: 884120, qty: 10, state: PARTIAL, qty_free: 6}
                  - {item_id: 771034, qty: 1, state: HELD, qty_free: 0}
        "422": {$ref: "#/components/responses/Error"}
        "429": {$ref: "#/components/responses/Error"}

  /calendar:
    get:
      summary: Closed days for the account
      description: Scope items:read. Weekdays the house is closed. Weekends are not listed.
      parameters:
        - {name: from, in: query, required: true, schema: {type: string, format: date}}
        - {name: to, in: query, required: true, schema: {type: string, format: date}}
      responses:
        "200":
          description: Closed days in the range
          content:
            application/json:
              example:
                closed:
                  - {date: "2026-05-25", name: Memorial Day}
                  - {date: "2026-06-19", name: Juneteenth}

  /customers:
    get:
      summary: Find customers by email
      description: |
        Scope customers:write. Exact match, not case sensitive. Returns an empty
        list if there is no match. More than one customer record can share an email.
      parameters:
        - {name: email, in: query, required: true, schema: {type: string, format: email}}
      responses:
        "200":
          description: Matching customers
          content:
            application/json:
              schema:
                type: object
                properties:
                  customers: {type: array, items: {$ref: "#/components/schemas/Customer"}}
    post:
      summary: Create a customer
      description: Scope customers:write. Customers made through the API are always type PROSPECT.
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [contact_name, email, phone]
              properties:
                company: {type: string, maxLength: 80}
                contact_name: {type: string, maxLength: 80}
                email: {type: string, format: email, maxLength: 120}
                phone: {type: string, maxLength: 20}
      responses:
        "201":
          description: Created
          content:
            application/json:
              schema: {$ref: "#/components/schemas/Customer"}
        "422": {$ref: "#/components/responses/Error"}

  /holds:
    post:
      summary: Create a hold
      description: |
        Scope holds:write. All or nothing: if any line cannot be placed at the
        position asked for, the call returns 409, no hold is made, and the body
        gives the current state of the lines that failed.

        Send an Idempotency-Key header (a UUID). Repeating a call with the same
        key within 24 hours returns the first result and does not make a second
        hold.
      parameters:
        - {name: Idempotency-Key, in: header, required: true, schema: {type: string, format: uuid}}
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: "#/components/schemas/HoldCreate"}
      responses:
        "201":
          description: Hold created
          content:
            application/json:
              schema: {$ref: "#/components/schemas/Hold"}
        "409":
          description: One or more lines cannot be placed
          content:
            application/json:
              example:
                error: {code: LINES_UNAVAILABLE, message: "1 line could not be placed"}
                lines:
                  - {item_id: 771034, qty: 1, state: BLOCKED, qty_free: 0}
        "422": {$ref: "#/components/responses/Error"}
        "429": {$ref: "#/components/responses/Error"}

  /holds/{hold_id}:
    get:
      summary: Get a hold
      description: Scope holds:write.
      parameters:
        - {$ref: "#/components/parameters/HoldId"}
      responses:
        "200":
          description: The hold
          content:
            application/json:
              schema: {$ref: "#/components/schemas/Hold"}
        "404": {$ref: "#/components/responses/Error"}

  /holds/{hold_id}/lines/{line_no}:
    patch:
      summary: Change the expiry of one line
      description: |
        Scope holds:write. StockLine lapses a line by itself when expires_at
        passes. A line keeps its old expires_at when it is promoted; the caller
        sets a new one if it wants one.
      parameters:
        - {$ref: "#/components/parameters/HoldId"}
        - {name: line_no, in: path, required: true, schema: {type: integer}}
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [expires_at]
              properties:
                expires_at: {type: string, format: date-time}
      responses:
        "200":
          description: The hold after the change
          content:
            application/json:
              schema: {$ref: "#/components/schemas/Hold"}
        "409": {$ref: "#/components/responses/Error"}

  /holds/{hold_id}/release:
    post:
      summary: Release every active line on a hold
      description: Scope holds:write. Safe to repeat. Confirmed lines cannot be released here (409).
      parameters:
        - {$ref: "#/components/parameters/HoldId"}
      responses:
        "200":
          description: The hold after release
          content:
            application/json:
              schema: {$ref: "#/components/schemas/Hold"}
        "409": {$ref: "#/components/responses/Error"}

# ---------------------------------------------------------------------------
# WEBHOOKS
# StockLine posts JSON to one HTTPS URL per account (Settings > Integrations).
#
#   hold.promoted    one or more lines moved from position 2 to position 1
#   hold.lapsed      one or more lines passed expires_at
#   hold.confirmed   the desk turned the hold into a rental contract
#   hold.released    the active lines were released
#   hold.updated     anything else on the hold changed (lines, dates, expiry)
#
# Headers
#   X-StockLine-Timestamp   Unix seconds when the call was sent
#   X-StockLine-Signature   hex HMAC-SHA256 of "<timestamp>.<raw body>" using
#                           the webhook signing key
#
# Delivery
#   Answer with any 2xx within 10 seconds. Otherwise StockLine tries again after
#   1 min, 5 min, 30 min, 3 h and 12 h, then stops. The same event can arrive
#   more than once, and events can arrive out of order. Use event_id to spot
#   repeats and hold.updated_at to spot stale ones. No client certificate.
#   See components/schemas/WebhookEvent for the body.
# ---------------------------------------------------------------------------

components:
  securitySchemes:
    oauth:
      type: oauth2
      flows:
        clientCredentials:
          tokenUrl: https://halloran.api.stocklinerental.com/v2/oauth/token
          scopes:
            items:read: Items, availability and calendar
            holds:write: Read, create, change and release holds
            customers:write: Find and create customers
  parameters:
    HoldId:
      name: hold_id
      in: path
      required: true
      schema: {type: integer}
  responses:
    Error:
      description: Error
      content:
        application/json:
          example: {error: {code: VALIDATION, message: "phone is too long", field: phone}}
  schemas:
    Item:
      type: object
      properties:
        item_id: {type: integer}
        sku: {type: string}
        name: {type: string}
        category: {type: string}
        weekly_rate: {type: integer, description: Cents. 0 means price on application.}
        qty_owned: {type: integer}
        hold_mode: {type: string, enum: [ONLINE, DESK]}
        updated_at: {type: string, format: date-time}
    AvailabilityResult:
      type: object
      properties:
        item_id: {type: integer}
        qty: {type: integer}
        qty_free: {type: integer}
        state:
          type: string
          enum: [FREE, PARTIAL, HELD, BLOCKED]
          description: |
            FREE     the full quantity is free on these dates
            PARTIAL  some are free but fewer than asked for, see qty_free
            HELD     none free, but the full quantity can take a second hold
            BLOCKED  none free and no second hold possible (on contract, already
                     has a second hold, or out for repair)
    Customer:
      type: object
      properties:
        customer_id: {type: integer}
        type: {type: string, enum: [ACCOUNT, PROSPECT]}
        company: {type: string, nullable: true}
        contact_name: {type: string}
        email: {type: string}
        phone: {type: string}
        last_rental_on: {type: string, format: date, nullable: true}
    HoldCreate:
      type: object
      required: [customer_id, production_name, production_type, out_date, due_date, lines]
      properties:
        customer_id: {type: integer}
        production_name: {type: string, maxLength: 60}
        production_type: {type: string, enum: [FILM, TV, COMM, THTR, PHOTO, EVENT, EDU]}
        job_no: {type: string, maxLength: 30}
        notes: {type: string, maxLength: 500}
        source_ref: {type: string, maxLength: 40, description: Your own reference for the request}
        web_estimate: {type: integer, description: "Cents. Shown to the desk, not used in billing."}
        out_date: {type: string, format: date}
        due_date: {type: string, format: date}
        lines:
          type: array
          minItems: 1
          maxItems: 100
          items:
            type: object
            required: [item_id, qty, position, expires_at]
            properties:
              item_id: {type: integer}
              qty: {type: integer, minimum: 1}
              position: {type: integer, enum: [1, 2]}
              expires_at: {type: string, format: date-time}
    Hold:
      type: object
      properties:
        hold_id: {type: integer}
        hold_no: {type: string, example: H-26-00417}
        status: {type: string, enum: [OPEN, CONFIRMED, RELEASED, LAPSED]}
        customer_id: {type: integer}
        production_name: {type: string}
        out_date: {type: string, format: date}
        due_date: {type: string, format: date}
        source_ref: {type: string, nullable: true}
        created_at: {type: string, format: date-time}
        updated_at: {type: string, format: date-time}
        lines:
          type: array
          items:
            type: object
            properties:
              line_no: {type: integer}
              item_id: {type: integer}
              qty: {type: integer}
              position: {type: integer, enum: [1, 2]}
              status: {type: string, enum: [ACTIVE, CONFIRMED, RELEASED, LAPSED]}
              expires_at: {type: string, format: date-time}
      description: A hold is OPEN while any line is ACTIVE.
    WebhookEvent:
      type: object
      properties:
        event_id: {type: string, format: uuid}
        type: {type: string, enum: [hold.promoted, hold.lapsed, hold.confirmed, hold.released, hold.updated]}
        occurred_at: {type: string, format: date-time}
        source:
          type: string
          enum: [desk, api, system]
          description: Who caused it. "api" means your own call.
        line_nos:
          type: array
          items: {type: integer}
          description: The lines this event is about
        hold: {$ref: "#/components/schemas/Hold"}
      example:
        event_id: 6f0d2c0e-52b1-4b0f-9a35-0f7d7f1f2a11
        type: hold.promoted
        occurred_at: "2026-04-09T18:22:41Z"
        source: system
        line_nos: [2]
        hold:
          hold_id: 90417
          hold_no: H-26-00417
          status: OPEN
          customer_id: 20816
          production_name: The Understudy
          out_date: "2026-04-21"
          due_date: "2026-04-28"
          source_ref: 3d1c9b7e-8a44-4f6b-b1ce-2c6a0a9e5f10
          created_at: "2026-04-07T15:03:12Z"
          updated_at: "2026-04-09T18:22:41Z"
          lines:
            - {line_no: 1, item_id: 884120, qty: 6, position: 1, status: ACTIVE, expires_at: "2026-04-10T21:00:00Z"}
            - {line_no: 2, item_id: 771034, qty: 1, position: 1, status: ACTIVE, expires_at: "2026-04-20T21:00:00Z"}
```

## web\_server\_inventory\_2026-01-09.txt

[Open the file](inputs/web_server_inventory_2026-01-09.txt) · text, 9 KB

```
HALLORAN PROP HOUSE - WEB SERVER INVENTORY
Pulled by: Thuy Russell, Systems        Date: Fri 9 Jan 2026
Covers: web01 (live) and web-stg (staging). Secrets removed.
======================================================================

1. MACHINES
----------------------------------------------------------------------
              web01 (live)                 web-stg (staging)
Address       www.halloranprophouse.com    staging.halloranprophouse.com
IPv4          203.0.113.24                 203.0.113.61
Host          DigitalOcean droplet, NYC3   DigitalOcean droplet, NYC3
CPU           4 vCPU (x86_64)              2 vCPU (x86_64)
RAM           8 GB                         4 GB
Disk          160 GB SSD, 61 GB used       80 GB SSD, 47 GB used
OS            Ubuntu 24.04.3 LTS           Ubuntu 24.04.3 LTS
Kernel        6.8.0-90-generic             6.8.0-90-generic
Server clock  UTC                          UTC
Access        public                       HTTP basic auth, office + VPN only

thuy@web01:~$ uptime
 14:06:51 up 23 days,  4:11,  1 user,  load average: 0.42, 0.38, 0.35
thuy@web01:~$ free -h
               total        used        free      shared  buff/cache   available
Mem:           7.8Gi       3.1Gi       0.6Gi       0.2Gi       4.4Gi       4.7Gi
Swap:          2.0Gi       0.1Gi       1.9Gi


2. SOFTWARE  (same versions on both machines)
----------------------------------------------------------------------
nginx        1.24.0      web server, HTTP/2 on
PHP-FPM      8.3.6       pool "www", pm.max_children = 24
MariaDB      10.11.13    local socket only, not open to the network
Redis        7.0.15      WordPress object cache, 127.0.0.1:6379
OpenSSL      3.0.13
WP-CLI       2.12.0
certbot      2.9.0

php.ini:  memory_limit 256M | max_execution_time 60 | post_max_size 12M
          upload_max_filesize 8M | date.timezone UTC
php -m :  curl intl json mbstring mysqli openssl redis sodium (and defaults)


3. WORDPRESS
----------------------------------------------------------------------
thuy@web01:/srv/www/hph/current$ wp core version
6.9
thuy@web01:/srv/www/hph/current$ wp option get timezone_string
America/New_York
thuy@web01:/srv/www/hph/current$ wp theme list --status=active
name            status   version
halloran        active   3.4.2
thuy@web01:/srv/www/hph/current$ wp plugin list --status=active
name                        version   note
hph-catalog                 2.6.1     ours. Catalog, search, nightly sync
redis-cache                 2.6.5
wp-mail-smtp                4.7.1     sends through Postmark
simple-cloudflare-turnstile 1.34.0    on the contact form now
wordpress-seo               26.6

Front end: theme templates are PHP, scripts are plain JavaScript (ES2020
modules), styles are Sass. Both built with @wordpress/scripts 30 on Node 22.
No jQuery in our own code.

Code: git, GitHub private repo "hph-web". Push to "develop" deploys to
staging, tag on "main" deploys to live (GitHub Actions, rsync over SSH).
Last 5 releases are kept in /srv/www/hph/releases; rollback = repoint
the "current" symlink.


4. NGINX  /etc/nginx/sites-enabled/hph.conf  (parts)
----------------------------------------------------------------------
listen 443 ssl http2;
ssl_protocols TLSv1.2 TLSv1.3;
add_header Strict-Transport-Security "max-age=31536000" always;
add_header X-Content-Type-Options nosniff always;
add_header Content-Security-Policy "default-src 'self';
    img-src 'self' data:; style-src 'self' 'unsafe-inline';
    script-src 'self' https://challenges.cloudflare.com;
    frame-src https://challenges.cloudflare.com" always;

# port 80 redirects to 443

fastcgi_cache_path /var/cache/nginx/hph levels=1:2 keys_zone=hph:50m;
fastcgi_cache_valid 200 10m;          # full page cache, 10 minutes
# not cached: /wp-admin, /wp-login.php, /wp-json/, /contact/,
#             any POST, any request with a wordpress_logged_in cookie

limit_req_zone $binary_remote_addr zone=forms:10m rate=10r/m;
location = /wp-json/hph/v1/contact { limit_req zone=forms burst=5 nodelay; ... }

Access log: /var/log/nginx/hph.access.log, full URL, kept 14 days


5. NETWORK
----------------------------------------------------------------------
Firewall in   22/tcp office + VPN only | 80/tcp any | 443/tcp any
              everything else closed
Firewall out  open
DNS           at Cloudflare, DNS only (no proxy)
Certificate   Let's Encrypt, auto renew, expires 28 Mar 2026
Mail out      Postmark SMTP, smtp.postmarkapp.com:587, STARTTLS.
              SPF, DKIM and DMARC set for halloranprophouse.com.
              From address in use: web@halloranprophouse.com. Any address
              at our domain can send.


6. SCHEDULED JOBS  (cron, server time = UTC)
----------------------------------------------------------------------
*/5 * * * *   www-data  wp cron event run --due-now
                        (DISABLE_WP_CRON is true, so this is the only trigger)
15 7 * * *    www-data  wp hph sync-catalog
                        StockLine GET /items, changed items only, 2-6 min
40 7 * * *    root      /usr/local/bin/backup-hph.sh   DB + uploads, 30 days


7. SECRETS
----------------------------------------------------------------------
In /etc/hph/env, readable by www-data, loaded as environment variables:
STOCKLINE_BASE_URL, STOCKLINE_CLIENT_ID, STOCKLINE_CLIENT_SECRET
(scope items:read only today), TURNSTILE_SITE_KEY, TURNSTILE_SECRET_KEY,
POSTMARK_TOKEN. Staging has its own file and points at the StockLine
sandbox. StockLine will widen the scope when we ask, same day.


8. DATABASE
----------------------------------------------------------------------
Database hph_live, 2.3 GB, InnoDB, utf8mb4_unicode_520_ci, prefix wp_

MariaDB [hph_live]> DESCRIBE wp_hph_items;
+-------------------+---------------------------+------+-----+---------+
| Field             | Type                      | Null | Key | Default |
+-------------------+---------------------------+------+-----+---------+
| stockline_item_id | int(10) unsigned          | NO   | PRI | NULL    |
| sku               | varchar(16)               | NO   | UNI | NULL    |
| name              | varchar(160)              | NO   | MUL | NULL    |
| category          | varchar(60)               | NO   | MUL | NULL    |
| colour            | varchar(40)               | YES  | MUL | NULL    |
| period            | varchar(40)               | YES  | MUL | NULL    |
| width_in          | decimal(5,1)              | YES  |     | NULL    |
| weekly_rate_cents | int(10) unsigned          | NO   |     | 0       |
| qty_owned         | smallint(5) unsigned      | NO   |     | 1       |
| hold_mode         | enum('ONLINE','DESK')     | NO   | MUL | DESK    |
| post_id           | bigint(20) unsigned       | NO   | UNI | NULL    |
| synced_at         | datetime                  | NO   |     | NULL    |
+-------------------+---------------------------+------+-----+---------+

MariaDB [hph_live]> SELECT stockline_item_id AS id, sku, name,
    weekly_rate_cents AS rate, qty_owned AS qty, hold_mode
    FROM wp_hph_items WHERE ... LIMIT 8;
+--------+-----------+--------------------------------------+-------+-----+-----------+
| id     | sku       | name                                 | rate  | qty | hold_mode |
+--------+-----------+--------------------------------------+-------+-----+-----------+
| 884120 | HPH-04417 | Bentwood cafe chair, black           |  1800 |  40 | ONLINE    |
| 802266 | HPH-10283 | Banker's lamp, brass, green shade    |  3500 |   6 | ONLINE    |
| 771034 | HPH-07750 | Credenza, walnut, 1960s, 72 in       | 22500 |   1 | ONLINE    |
| 815907 | HPH-11862 | Enamel pendant light, white, 14 in   |  2800 |  10 | ONLINE    |
| 760418 | HPH-02039 | Wall phone, rotary, beige            |  4000 |   3 | ONLINE    |
| 903351 | HPH-15520 | Hotel reception desk, 3 sections     | 85000 |   1 | DESK      |
| 911274 | HPH-15907 | Upright piano, non-playing           |     0 |   1 | DESK      |
| 845560 | HPH-13104 | Persian-style rug, red, 9 x 12 ft    | 16000 |   2 | ONLINE    |
+--------+-----------+--------------------------------------+-------+-----+-----------+

MariaDB [hph_live]> SELECT hold_mode, COUNT(*), SUM(weekly_rate_cents=0)
    FROM wp_hph_items GROUP BY hold_mode;
+-----------+----------+--------------------------+
| ONLINE    |    17862 |                        0 |
| DESK      |     1204 |                      377 |
+-----------+----------+--------------------------+


9. TRAFFIC  (Nov 2025)
----------------------------------------------------------------------
Visits 21,400 | page views 168,900 | phone + tablet 46% of visits
Busiest hour 1,310 page views (Tue 4 Nov, 11:00)
Browsers: Safari 48%, Chrome 41%, Edge 6%, Firefox 4%, other 1%
```
