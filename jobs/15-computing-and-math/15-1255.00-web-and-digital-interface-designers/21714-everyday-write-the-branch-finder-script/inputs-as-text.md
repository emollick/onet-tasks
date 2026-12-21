# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## branch-card-states.png

[Open the file](inputs/branch-card-states.png) · picture, 272 KB

Picture, 2280 x 1245 pixels (272 KB).

## branch-finder-spec.docx

[Open the file](inputs/branch-finder-spec.docx) · Word document, 39 KB

www.hollinsreade.com/locations, Southeast region \| Rev 3, November 9, 2026 \| Theresa Reed, Digital Product

#### 1. Page

The finder lists every Southeast branch as a card and lets the visitor narrow the list. Markup, styles and the card layout are done (locations.html, site.css, branch-card-states.png). This spec covers what the script does.

- Plain JavaScript in one external file. No libraries and no build step.

- Current and previous major versions of Chrome, Edge, Firefox, Safari (Mac and iPhone) and Samsung Internet.

- The site's security policy blocks inline scripts and inline styles. JSON data blocks are fine.

- WCAG 2.2 AA. Everything works from the keyboard, and the branch count is announced when the list changes.

#### 2. Branch feed

The CMS writes the feed into the page at publish, in the branch-data block. It refreshes every morning, so branches, hours and services can change without a script release.

| **Field** | **Meaning**                                                                                                                                                                                                                                                                               |
|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| status    | ACTIVE: show. TEMP: show as temporarily closed. PLANNED and CLOSED: never show or count.                                                                                                                                                                                                  |
| note      | Show on TEMP cards only. Notes on other records are internal.                                                                                                                                                                                                                             |
| phone     | Ten digits. Show as (404) 555-0101 and link it to dial.                                                                                                                                                                                                                                   |
| tz        | Time zone of the branch.                                                                                                                                                                                                                                                                  |
| hours     | Regular hours by day, 24-hour clock, branch local time. Blank is closed. Two ranges with a comma means the counter closes for lunch. 0000 is the start of the day and 2400 is the end of it; a day that ends at 2400 followed by a day that starts at 0000 is one continuous open period. |
| services  | Codes as in the filter panel. PU is the old code for will call; treat it as WC.                                                                                                                                                                                                           |
| url       | Link for the branch name.                                                                                                                                                                                                                                                                 |

#### 3. Cards

- Sort by state name, then city, then branch name.

- City line: Atlanta, GA 30336.

- Services: use the labels from the filter panel, in the same order.

- Regular hours: Monday to Sunday, one row a day, with today's row marked (class is-today). Write 7:00 AM – 5:00 PM, with lunch breaks as two ranges separated by a comma. Write midnight for 0000 and 2400, Open 24 hours for 0000-2400, and Closed for a blank day.

- TEMP cards show the note and leave out holiday hours and regular hours.

#### 4. Status line

Worked out from the branch's own clock, with holiday hours applied. A branch is open from its opening minute and closed from its closing minute. Update it every minute while the page is open.

| **When**                              | **Text**                            | **Class**             |
|---------------------------------------|-------------------------------------|-----------------------|
| Open, more than 60 minutes to closing | Open until 5:00 PM ET               | branch-status--open   |
| Open, 60 minutes or less to closing   | Closing soon: open until 5:00 PM ET | branch-status--soon   |
| Closed                                | Closed until 7:00 AM CT             | branch-status--closed |
| TEMP                                  | Temporarily closed                  | branch-status--temp   |

If the next closing or opening is not today, put the day before the time: “Closed until tomorrow at 7:00 AM ET”, “Closed until Monday at 7:00 AM ET”, “Open until Saturday at 5:00 PM ET”. A lunch break counts as closed. Time zones are always ET or CT, summer and winter. Write times the same way as in the hours table, with midnight for 12:00 AM and 12:00 PM for noon.

#### 5. Holiday hours

Dates and times come from Branch Operations (holiday-hours-2026-27.xlsx) and go in the holiday-data block in locations.html. Cynthia Murphy in Web Content will edit that block by hand for later holidays, so dates and hours belong there and not in the script.

- For a listed date, the holiday hours replace the regular hours everywhere the script works out open, closed, next opening or next closing.

- The Holiday hours box on a card lists dates from today through seven days from today on which that branch's hours differ from its regular hours. If there are none, leave the box out.

- Format: “Wed, Nov 25: 7:00 AM – 3:00 PM” and “Thu, Nov 26: Closed”.

#### 6. Filters

Filters apply as the visitor changes them, and they all combine.

| **Filter** | **Behavior**                                                                                                                  | **In the URL** |
|------------|-------------------------------------------------------------------------------------------------------------------------------|----------------|
| Search box | Matches any part of the branch name or city, or the start of the ZIP or branch number. Ignores case and spaces at either end. | q=savannah     |
| State      | All states, plus each state that has a branch showing, by full name.                                                          | state=GA       |
| Services   | Branch must offer every service checked.                                                                                      | services=HV,LK |
| Open now   | Open or closing soon.                                                                                                         | open=1         |

- The address bar always matches the filters, so a filtered page can be bookmarked or emailed, and opening that link restores the filters. Leave out filters that are not set. Leave other parameters in the URL (campaign tags, the preview time below) alone. Changing a filter does not add to the Back button history.

- Ignore filter values in the URL that are not valid.

- Count: “Showing 12 of 40 branches”, where the second number is every branch that can be shown.

- No matches: hide the list and show the finder-empty block.

- Both Clear filters buttons reset everything and move focus to the search box.

#### 7. Preview time

Adding at= to the URL makes the page behave as if it were that moment, so we can review holiday weeks ahead of time. It takes a date and time with an offset, for example locations.html?at=2026-11-25T14:30-05:00. The clock stays fixed at that moment. If the value is missing or unreadable, use the real time. This ships to production as is.

I will review at these times (all Eastern):

| **Review time**                 | **at value**           |
|---------------------------------|------------------------|
| Tuesday, November 17, 10:00 AM  | 2026-11-17T10:00-05:00 |
| Wednesday, November 25, 2:30 PM | 2026-11-25T14:30-05:00 |
| Thursday, November 26, 11:00 AM | 2026-11-26T11:00-05:00 |
| Friday, November 27, 7:30 AM    | 2026-11-27T07:30-05:00 |
| Thursday, December 31, 3:15 PM  | 2026-12-31T15:15-05:00 |

## holiday-hours-2026-27.xlsx

[Open the file](inputs/holiday-hours-2026-27.xlsx) · Excel workbook, 7 KB

**Sheet: All branches**

| Holiday counter hours, Southeast region, 2026-27 season |   |   |   |   |
|---|---|---|---|---|
| Branch Operations. Final 11/6/2026, A. Hunt. All times are local to the branch. |   |   |   |   |
| Early close: branch opens at its regular time and closes at the time shown. If it already closes earlier than that, no change. |   |   |   |   |
| Date | Day | Holiday | Counter | Close at |
| 2026-11-25 | Wednesday | Day before Thanksgiving | Early close | 15:00 |
| 2026-11-26 | Thursday | Thanksgiving Day | Closed |   |
| 2026-11-27 | Friday | Day after Thanksgiving | Closed |   |
| 2026-12-24 | Thursday | Christmas Eve | Early close | 12:00 |
| 2026-12-25 | Friday | Christmas Day | Closed |   |
| 2026-12-31 | Thursday | New Year's Eve | Early close | 15:00 |
| 2027-01-01 | Friday | New Year's Day | Closed |   |

**Sheet: Branch exceptions**

| Branches that do something different |   |   |   |   |   |
|---|---|---|---|---|---|
| For the branch and date shown, use these hours. They replace the All branches tab and the regular hours. |   |   |   |   |   |
| Date | Branch no. | Branch | Open | Close | OK'd by |
| 2026-11-27 | 101 | Atlanta – Fulton Industrial, GA | 05:00 | Midnight | T. Henry |
| 2026-11-27 | 102 | Atlanta – Chamblee, GA | 07:00 | 12:00 | T. Henry |
| 2026-11-27 | 112 | Savannah, GA | 07:00 | 12:00 | T. Henry |
| 2026-11-27 | 201 | Birmingham – Oxmoor, AL | 07:00 | 12:00 | L. Miller |
| 2026-11-27 | 204 | Mobile, AL | 07:00 | 12:00 | L. Miller |
| 2026-11-27 | 301 | Jacksonville – Westside, FL | 07:00 | 12:00 | H. Washington |
| 2026-11-27 | 309 | Orlando, FL | 06:00 | 15:00 | H. Washington |
| 2026-11-27 | 310 | Tampa, FL | 06:00 | 15:00 | H. Washington |
| 2026-11-27 | 313 | Fort Myers, FL | 08:00 | 12:00 | H. Washington |
| 2026-11-27 | 316 | Pompano Beach, FL | 07:00 | 12:00 | H. Washington |
| 2026-11-27 | 401 | Columbia, SC | 07:00 | 12:00 | L. Miller |
| 2026-11-27 | 404 | North Charleston, SC | 08:00 | 12:00 | L. Miller |
| 2026-11-27 | 501 | Nashville – Elm Hill &amp; Fesslers, TN | 07:00 | 12:00 | T. Henry |
| 2026-11-27 | 503 | Memphis, TN | 07:00 | 12:00 | T. Henry |
| 2026-12-24 | 117 | Dalton, GA | Closed | Closed | T. Henry |
| 2026-12-24 | 309 | Orlando, FL | 06:00 | 15:00 | H. Washington |
| 2026-12-24 | 310 | Tampa, FL | 06:00 | 15:00 | H. Washington |
| 2026-12-24 | 405 | Myrtle Beach, SC | Closed | Closed | L. Miller |
| 2026-12-24 | 409 | Bluffton, SC | Closed | Closed | L. Miller |
| 2026-12-26 | 101 | Atlanta – Fulton Industrial, GA | 05:00 | 17:00 | T. Henry |
| 2026-12-31 | 117 | Dalton, GA | Closed | Closed | T. Henry |
| 2026-12-31 | 309 | Orlando, FL | Regular hours | Regular hours | H. Washington |
| 2026-12-31 | 311 | St. Petersburg, FL | Regular hours | Regular hours | H. Washington |
| 2026-12-31 | 405 | Myrtle Beach, SC | Closed | Closed | L. Miller |
| 2027-01-02 | 101 | Atlanta – Fulton Industrial, GA | 05:00 | 17:00 | T. Henry |

## locations.html

[Open the file](inputs/locations.html) · web page, 32 KB

```
Branch Locations | Hollins-Reade Supply Company 

 Skip to main content 

     Hollins-Reade Supply 

          Products 

          Services 

          Locations 

          Open an Account 

          My Account 

    Home  / Locations 
   
     Branch locations

     Counter hours, holiday hours and services for our branches in Alabama, Florida, Georgia, South Carolina and Tennessee. All times are local to the branch.

     The branch finder needs JavaScript. Call customer service at  (800) 555-0142  and we will find the nearest branch for you.

         City, ZIP or branch number 

         State 
         
           All states 

         Services 
             Will call pickup 
             Jobsite delivery 
             HVAC parts counter 
             Water heaters 
             Pipe cutting and threading 
             Fixture showroom 
             Waterworks 
             After-hours lockers 

           Open now 

       Clear filters 

       Branches

         No branches match those filters.

         Clear filters 

   © 2026 Hollins-Reade Supply Company, Atlanta, Georgia

     Branch   

       Holiday hours

       Regular hours
```

## site.css

[Open the file](inputs/site.css) · style sheet, 6 KB

```
/* ==========================================================================
   hollinsreade.com  |  site.css  |  build 2026.10.2
   Components used on /locations are at the bottom of the file.
   ========================================================================== */
:root {
  --navy: #14304d;
  --navy-dark: #0c2036;
  --rust: #a8431a;
  --ink: #22282e;
  --muted: #55606b;
  --line: #cfd6dd;
  --wash: #f3f5f7;
  --green: #17633a;
  --amber: #7a4b00;
  --red: #98211d;
  --radius: 4px;
  --font: "Open Sans", "Segoe UI", Arial, sans-serif;
}

*, *::before, *::after { box-sizing: border-box; }
[hidden] { display: none !important; }

body { margin: 0; font: 400 1rem/1.5 var(--font); color: var(--ink); background: #fff; }
a { color: var(--navy); }
a:hover { color: var(--rust); }
:focus-visible { outline: 3px solid var(--rust); outline-offset: 2px; }
h1, h2, h3 { line-height: 1.2; color: var(--navy-dark); margin: 0 0 .5rem; }
h1 { font-size: 2rem; }
h2 { font-size: 1.375rem; }

.wrap { max-width: 1180px; margin: 0 auto; padding: 0 1.25rem; }
.visually-hidden { position: absolute; width: 1px; height: 1px; margin: -1px; padding: 0; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; border: 0; }
.skip-link { position: absolute; left: -999px; top: 0; background: #fff; padding: .5rem 1rem; z-index: 10; }
.skip-link:focus { left: 0; }

/* Masthead ---------------------------------------------------------------- */
.masthead { background: var(--navy); color: #fff; }
.masthead .wrap { display: flex; flex-wrap: wrap; align-items: center; gap: .5rem 2rem; padding-top: .875rem; padding-bottom: .875rem; }
.masthead a { color: #fff; text-decoration: none; }
.masthead a:hover { text-decoration: underline; }
.masthead :focus-visible { outline-color: #fff; }
.masthead__logo { font-weight: 700; font-size: 1.25rem; }
.masthead nav ul { display: flex; flex-wrap: wrap; gap: .25rem 1.5rem; list-style: none; margin: 0; padding: 0; }
.masthead nav a[aria-current] { border-bottom: 3px solid #f0a27f; padding-bottom: 2px; }

.breadcrumb { font-size: .875rem; padding: .75rem 0; color: var(--muted); }
.page-intro { max-width: 46rem; margin-bottom: 1.5rem; }

/* Buttons and fields ------------------------------------------------------ */
.btn { font: 600 1rem/1 var(--font); padding: .75rem 1.125rem; border-radius: var(--radius); border: 1px solid var(--navy); background: var(--navy); color: #fff; cursor: pointer; }
.btn:hover { background: var(--navy-dark); }
.btn--quiet { background: #fff; color: var(--navy); }
.btn--quiet:hover { background: var(--wash); }
.field label, .field legend { display: block; font-weight: 600; margin-bottom: .25rem; padding: 0; }
.field input[type="search"], .field select { width: 100%; font: inherit; padding: .5rem .625rem; min-height: 44px; border: 1px solid #7b8794; border-radius: var(--radius); background: #fff; color: inherit; }
.field__hint { font-size: .875rem; color: var(--muted); margin: .25rem 0 0; }
.check { display: flex; align-items: center; gap: .5rem; min-height: 32px; }
.field .check { display: flex; font-weight: 400; margin: 0; }
.check input { width: 1.25rem; height: 1.25rem; margin: 0; accent-color: var(--navy); }

/* Branch finder: filter panel --------------------------------------------- */
.finder { display: grid; gap: 1.5rem; padding-bottom: 3rem; }
.finder__filters { background: var(--wash); border: 1px solid var(--line); border-radius: var(--radius); padding: 1.25rem; display: grid; gap: 1.25rem; align-content: start; }
.finder__filters fieldset { border: 0; margin: 0; padding: 0; min-width: 0; }
.finder__bar { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: baseline; gap: .5rem; margin-bottom: 1rem; }
.finder__count { margin: 0; font-weight: 600; }
@media (min-width: 860px) {
  .finder { grid-template-columns: 290px 1fr; }
}

/* Branch finder: cards ----------------------------------------------------- */
.branch-list { list-style: none; margin: 0; padding: 0; display: grid; gap: 1rem; grid-template-columns: repeat(auto-fill, minmax(min(100%, 320px), 1fr)); align-items: start; }
.branch-card { border: 1px solid var(--line); border-radius: var(--radius); padding: 1.125rem; background: #fff; }
.branch-card__name { font-size: 1.125rem; margin: 0; }
.branch-card__number { margin: 0 0 .625rem; font-size: .875rem; color: var(--muted); }
.branch-card__address { font-style: normal; margin: .75rem 0 .25rem; }
.branch-card__address span { display: block; }
.branch-card__phone { display: inline-block; font-weight: 600; padding: .25rem 0; }
.branch-card__note { margin: .5rem 0 0; font-size: .9375rem; }

.branch-status { margin: 0; font-weight: 600; padding-left: .625rem; border-left: 5px solid var(--muted); }
.branch-status--open   { color: var(--green); border-color: var(--green); }
.branch-status--soon   { color: var(--amber); border-color: #d18a1b; }
.branch-status--closed { color: var(--red);   border-color: var(--red); }
.branch-status--temp   { color: var(--ink);   border-color: var(--ink); }

.branch-holiday { margin-top: .75rem; background: #fdf3ea; border: 1px solid #ecc9ae; border-radius: var(--radius); padding: .625rem .75rem; font-size: .9375rem; }
.branch-holiday__title { font-weight: 700; margin: 0; }
.branch-holiday ul { list-style: none; margin: .25rem 0 0; padding: 0; }

.branch-services { list-style: none; display: flex; flex-wrap: wrap; gap: .375rem; margin: .75rem 0; padding: 0; font-size: .8125rem; }
.branch-services li { border: 1px solid var(--line); border-radius: 999px; padding: .125rem .625rem; background: var(--wash); }

.branch-hours summary { cursor: pointer; font-weight: 600; color: var(--navy); padding: .25rem 0; }
.branch-hours table { border-collapse: collapse; width: 100%; font-size: .875rem; margin-top: .375rem; }
.branch-hours th, .branch-hours td { text-align: left; vertical-align: top; padding: .25rem .375rem; border-top: 1px solid var(--line); }
.branch-hours th { font-weight: 400; width: 6.5rem; }
.branch-hours .is-today th, .branch-hours .is-today td { font-weight: 700; background: var(--wash); }

.finder__empty { border: 1px dashed #7b8794; border-radius: var(--radius); padding: 1.5rem; text-align: center; }
.finder__empty p { margin: 0 0 1rem; }

/* Footer ------------------------------------------------------------------- */
.site-footer { background: var(--wash); border-top: 1px solid var(--line); padding: 1.5rem 0; font-size: .875rem; color: var(--muted); }
```
