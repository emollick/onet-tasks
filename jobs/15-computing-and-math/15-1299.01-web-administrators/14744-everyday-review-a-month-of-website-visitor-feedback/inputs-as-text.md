# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Larkspur\_Release\_Notes\_R26.01.pdf

[Open the file](inputs/Larkspur_Release_Notes_R26.01.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Larkspur Digital  |  PPPA release notes R26.01
Page 1
Release notes: R26.01 and R26.01.1
Client: Painted Plateau Parks Association (PPPA), Flagstaff  |  Site: www.paintedplateauparks.org  |  Prepared by
Patrick Bradley, Larkspur Digital  |  Issued February 11, 2026
R26.01, live Tuesday, January 27, 2026, 21:00 MST
New site theme, new Field Institute registration, and changes to the store and membership. Platform: WordPress
with WooCommerce.
Supported browsers: current and previous versions of Chrome, Edge and Firefox; Safari on Mac, iPhone and
iPad from version 15.6.
1. Theme (ppa-2026)
Item
Change
1.1 Colors
Page background #F7F2E9. Headings #3B342B. Body text, class details and prices #9A8F7F
(was #333333). Body text 16 px.
1.2 Main menu
main-nav.js 3.0. Panels under Visit, Classes and Store open when the pointer rests on the item
(CSS :hover). The item itself links to its landing page. Replaces the click-to-open menu.
Screens under 1024 px wide keep the slide-out menu.
1.3 Print styles
Menu and footer no longer print. Answers WEB-132.
2. Store and membership
Item
Change
2.1 Member
number
member-lookup.js 1.2. Checked against the membership system as soon as it is entered, at
cart, checkout, class registration and renewal. Field type is now number, so phones show the
number keypad. Value is held and sent as an integer (was text).
2.2 Checkout
New single-page checkout. Payment now confirmed in the background before the thank-you page
shows.
2.3 Shipping zones
Entered from PPPA Retail's rate sheet of January 9. Zone 1, Contiguous US (48 states and DC).
Zone 2, Canada. Earlier zones removed. Zones and rates are PPPA settings: WooCommerce >
Settings > Shipping.
2.4 Give form
Once and Monthly now share one form. Monthly is selected when the form opens, as requested
by S. Daniels, Development, January 12.
3. Field Institute registration (ppa-field-registration 1.0)
Item
Change
3.1 Form
class-registration.js 2.3.0. Name, phone and email are checked as they are typed, using
new patterns. The Register button starts disabled. The script turns it on once every field passes.
3.2 Opening and
closing
Registration opens and closes by scheduled job. Staff enter a date and time in the Opens and
Closes fields on the class record. Until now staff published the form by hand. Notify Me messages
go out when the job runs. The scheduler runs on server time (UTC).
3.3 Confirmation
email
Sent by the plug-in through its own relay, fieldreg-relay, from
classes@paintedplateauparks.org. PPPA Systems to add the relay to the domain's SPF
record and publish its DKIM key before launch; values sent to A. Contreras January 14. Store and
membership receipts still use the primary sender.

--- page 2 of 2 ---
Larkspur Digital  |  PPPA release notes R26.01
Page 2
4. Retired
Item
Change
4.1 2025 theme
Folder ppa-2025 removed from the server with everything in it: templates, styles,
legacy-redirects.php and the old menu script.
4.2 Calendar view
Monthly calendar on Classes replaced by the list view, as agreed with the Field Institute.
R26.01.1, live Tuesday, February 10, 2026, 20:30 MST
Item
Change
5.1 Place Order
Button is disabled after the first press and shows a progress message while payment is
confirmed. Before this, a second press during the wait created a second order. Raised by PPPA
Accounts February 6.
5.2 Cart icon
Item count updates without a page reload.
5.3 Footer
Columns line up on tablets.
Not in this release, still open with Larkspur: WEB-122 (calendar file), WEB-127 (password reset link), WEB-131
(ISBN search), WEB-135 (store picture sizes).
```

## WS-07\_Web\_Feedback\_Review.docx

[Open the file](inputs/WS-07_Web_Feedback_Review.docx) · Word document, 39 KB

Painted Plateau Parks Association \| WS-07, version 3 \| In force from September 1, 2025 \| Approved by Evelyn Peters, Director of Digital Services

#### 1. What is reviewed

Everything visitors told us about the website in one four-week cycle, Monday to Sunday. There are three sources: the comment box on each page (FW numbers), help desk tickets tagged Website (HD) and the Member Services phone log (PH). All items go into the Web Issue Register, which has one sheet for issues, one for feedback and one for cycles.

#### 2. Feedback sheet

Each item received gets one line, added below earlier cycles, with the visitor's comment as written. If one item raises two separate problems, it gets a second line with the same number followed by b. Every line gets one code:

| **Code** | **Use for**                                                                                                                                                                                   |
|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| WEB-nnn  | A problem that belongs to an issue in the register, old or new                                                                                                                                |
| PRAISE   | Thanks or compliments only                                                                                                                                                                    |
| IDEA     | A wish for something new or different, where nothing is broken                                                                                                                                |
| NOTWEB   | About stores, merchandise, classes or the parks, not the site. Name who it was passed to: Stephen Crabtree (stores and orders), Thuy Price (Field Institute), Frances Adams (everything else) |
| SETTLED  | One visitor's own matter, already put right by staff, with nothing wrong on the site                                                                                                          |
| UNCLEAR  | Something is wrong, but the item and the events log together do not show what                                                                                                                 |
| NONE     | Blank, test or junk                                                                                                                                                                           |

A short comment is often clear once its session is looked up. The session reference in the comment box export is the sid in the site events log.

#### 3. Issues

- One issue is one source, however many ways visitors describe it. The same complaint with two different sources is two issues.

- New issues take the next free number, in the order each was first reported in the cycle.

- If a closed issue comes back, reopen it under its old number. Keep the old history in Notes.

- Source of the problem names the page, script, setting, text or outside item where the fault lies, and when it began. Where the evidence does not settle it, write Not determined and say what is known.

#### 4. Counting

- **Reports:** every feedback line with that code in the cycle.

- **People:** different visitors. The same contact reference is one person, whichever source it comes from. With no contact reference, the same session is one person. With neither, count each line as one person.

- **Reports to date:** the earlier total plus this cycle.

#### 5. Severity and priority

| **Severity** | **Meaning**                                                                                                                                                          |
|--------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| S1           | Stops a visitor finishing a purchase, registration, renewal or gift on the device they are using, or takes money they did not mean to pay                            |
| S2           | The visitor can finish, but only by another route or with our help, or is given wrong information. Anything that shuts out visitors with a disability is S2 at least |
| S3           | A nuisance. Nobody is stopped or misled                                                                                                                              |

|     | **5 or more people this cycle** | **1 to 4 people this cycle** |
|-----|---------------------------------|------------------------------|
| S1  | P1                              | P2                           |
| S2  | P2                              | P3                           |
| S3  | P3                              | P4                           |

Priority is set again each cycle. An issue with no reports this cycle keeps the priority it had.

#### 6. Cause type and owner

| **Cause type**                                      | **Owner**                                                           |
|-----------------------------------------------------|---------------------------------------------------------------------|
| Code: theme, scripts and plug-ins built by Larkspur | Larkspur Digital (Patrick Bradley)                                  |
| Configuration: settings we control                  | Web Administrator. Domain records and mail: Systems (Ann Contreras) |
| Content: text and files on a page                   | Content owner in the page inventory                                 |
| Design: working as requested, but misleads visitors | Head of the department that asked for it                            |
| External: fault lies outside the website            | Whoever runs the outside item                                       |
| Not determined                                      | Web Administrator                                                   |

#### 7. Status

| **Status**            | **Meaning**                                                                                              |
|-----------------------|----------------------------------------------------------------------------------------------------------|
| New / Reopened        | Entered, or opened again, in this cycle's review                                                         |
| With vendor / In hand | Being worked on by Larkspur, or by us                                                                    |
| Watch                 | An open issue with no reports for two full cycles in a row                                               |
| Fixed                 | A fix is live. Give the date in Notes. This applies to new issues too, if the fix came before the review |
| Closed                | Fixed, and then one full cycle without a report                                                          |

#### 8. Defect reports to Larkspur

A defect report is sent for each new or reopened Code issue that is not yet fixed. Larkspur's developers work from the report alone, so each one gives: issue number and title; priority; pages; browsers and devices affected, and those known to work; steps to reproduce; what should happen; what does happen; number of reports and people with first and last dates; evidence, including log lines; and the source as far as we can place it. How to mend it is Larkspur's decision and is left out.

#### 9. Privacy

The register stays inside the Association. Contact references, member numbers, order numbers and session references are removed from anything that leaves it. Visitors' words may be quoted if they do not identify anyone.

## Web\_Issue\_Register.xlsx

[Open the file](inputs/Web_Issue_Register.xlsx) · Excel workbook, 14 KB

**Sheet: Issues**

| Issue | Title | Pages | What visitors report | Source of the problem | Cause type | Severity | Priority | Owner | Status | First reported | Last reported | Reports this cycle | People this cycle | Reports to date | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WEB-107 | Contact form rejects hyphenated last names | /about/contact/ | Form says name is not valid | Name check in contact-form.js allowed letters only | Code | S2 | P3 | Larkspur Digital (P. Bradley) | Closed | 2025-09-29 | 2025-10-09 | 0 | 0 | 4 | Fixed R25.10 |
| WEB-108 | Store hours missing for Red Mesa | /visit/red-mesa/ | No hours on the page | Hours block left empty when page was created | Content | S2 | P3 | Stephen Crabtree | Closed | 2025-10-01 | 2025-10-06 | 0 | 0 | 2 |   |
| WEB-109 | Map and booklet PDFs open Page Not Found | /plan/maps/; /plan/junior-ranger/ | PDF links give Page Not Found | Download block stores the full old file address (/wp-content/uploads/...). Files moved to a new folder 10/6. Larkspur added redirects from the old addresses in the theme file legacy-redirects.php | Code | S2 | P2 | Larkspur Digital (P. Bradley) | Closed | 2025-10-07 | 2025-10-21 | 0 | 0 | 13 | Redirects live 10/22. Closed 12/1, no reports for a full cycle |
| WEB-110 | Cart empties after sign-in | /store/cart/ | Items disappear when visitor signs in at checkout | Guest cart not merged with account cart | Code | S1 | P1 | Larkspur Digital (P. Bradley) | Closed | 2025-10-08 | 2025-10-19 | 0 | 0 | 9 | Fixed R25.10.2 |
| WEB-111 | Fall class list shows past classes | /classes/ | Old classes at top of list | List sorted by publish date | Configuration | S3 | P4 | Web Administrator (S. Mendoza) | Closed | 2025-10-10 | 2025-10-15 | 0 | 0 | 3 |   |
| WEB-112 | Wrong fee on entrance fee page | /plan/fees/ | Fee does not match the sign at the gate | Page not updated after October change | Content | S2 | P3 | Bonnie Sanders | Closed | 2025-10-13 | 2025-10-14 | 0 | 0 | 2 |   |
| WEB-113 | Sales tax added to memberships | /membership/join/ | Charged tax on membership | Tax class on membership product set to Standard | Configuration | S1 | P2 | Web Administrator (S. Mendoza) | Closed | 2025-10-16 | 2025-10-20 | 0 | 0 | 4 | Refunds done by Accounts |
| WEB-114 | Directions map does not load | /plan/directions/ | Grey box where the map should be | Map key expired | Configuration | S2 | P3 | Web Administrator (S. Mendoza) | Closed | 2025-10-20 | 2025-10-22 | 0 | 0 | 3 |   |
| WEB-115 | Kids' products missing from menu | /store/kids/ | Could not find the page | Menu item removed by mistake in page edit | Content | S3 | P4 | Stephen Crabtree | Closed | 2025-10-27 | 2025-10-27 | 0 | 0 | 1 |   |
| WEB-116 | Member receipts go to junk in Outlook | /membership/join/ | Receipt found in junk | DKIM record for primary mail sender had expired | Configuration | S2 | P3 | Systems (A. Contreras) | Closed | 2025-10-29 | 2025-11-06 | 0 | 0 | 4 | Record renewed 11/7 |
| WEB-117 | Image captions cover photos on phones | /news/ | Text on top of the pictures | Caption style in 2025 theme | Code | S3 | P4 | Larkspur Digital (P. Bradley) | Closed | 2025-11-03 | 2025-11-12 | 0 | 0 | 3 | Fixed R25.11 |
| WEB-118 | Holiday shipping dates out of date | /store/shipping/ | Cut-off dates from last year | Page not updated | Content | S2 | P3 | Stephen Crabtree | Closed | 2025-11-10 | 2025-11-11 | 0 | 0 | 2 |   |
| WEB-119 | Gift membership has no field for recipient | /membership/gift/ | Nowhere to put the name of the person | Recipient field hidden by template change | Code | S1 | P2 | Larkspur Digital (P. Bradley) | Closed | 2025-11-12 | 2025-11-19 | 0 | 0 | 4 | Fixed R25.11 |
| WEB-120 | Coupon from catalog refused | /store/checkout/ | FALL10 not valid | Printed catalog gave the wrong code | External | S2 | P3 | Retail, printed catalog (S. Crabtree) | Closed | 2025-11-14 | 2025-11-18 | 0 | 0 | 4 | Second code set up to match |
| WEB-121 | Giving Tuesday banner hides menu | / | Could not close the banner | Banner set to full height on small screens | Design | S2 | P2 | Susan Daniels | Closed | 2025-12-01 | 2025-12-02 | 0 | 0 | 6 | Banner removed 12/2 |
| WEB-122 | Add to Calendar file has no location | /classes/ | Class opens in phone calendar without an address | Location field not written to the .ics file | Code | S3 | P4 | Larkspur Digital (P. Bradley) | With vendor | 2025-11-20 | 2025-12-19 | 0 | 0 | 3 | Sent to Larkspur 12/8 |
| WEB-123 | 2026 calendar shows out of stock | /store/calendars/ | Calendar sold out, but store has it | Stock count not entered for web location | Configuration | S1 | P2 | Web Administrator (S. Mendoza) | Closed | 2025-12-02 | 2025-12-03 | 0 | 0 | 3 |   |
| WEB-124 | Donation receipt missing tax ID | /give/ | No EIN on receipt | Receipt template | Content | S2 | P3 | Susan Daniels | Closed | 2025-12-03 | 2025-12-09 | 0 | 0 | 3 |   |
| WEB-125 | Order status email in wrong order | /account/ | Shipped email before receipt | Mail queue delay on 12/8 | Configuration | S3 | P4 | Systems (A. Contreras) | Closed | 2025-12-08 | 2025-12-09 | 0 | 0 | 2 |   |
| WEB-126 | Gift wrap box cannot be unticked | /store/cart/ | Charged for gift wrap | Cart script did not clear the option | Code | S1 | P2 | Larkspur Digital (P. Bradley) | Closed | 2025-12-10 | 2025-12-14 | 0 | 0 | 4 | Fixed 12/15 |
| WEB-127 | Password reset link already used on first click | /account/reset-password/ | Link says used or expired, often on work email | Mail filters that check links open the one-time link before the visitor does | Code | S2 | P3 | Larkspur Digital (P. Bradley) | With vendor | 2025-12-11 | 2026-01-14 | 2 | 2 | 5 | Sent to Larkspur 12/17 |
| WEB-128 | Trail conditions page shows 2024 date | /plan/trail-conditions/ | Not sure if page is current | Date typed by hand in page | Content | S3 | P4 | Bonnie Sanders | Closed | 2025-12-15 | 2025-12-16 | 0 | 0 | 2 |   |
| WEB-129 | Renewal receipt shows wrong expiration year | /membership/renew/ | Receipt gives last year as expiration | Receipt read the old expiration date before renewal was saved | Code | S2 | P3 | Larkspur Digital (P. Bradley) | Fixed | 2025-12-18 | 2026-01-06 | 2 | 2 | 4 | Fix live 1/8 |
| WEB-130 | Closed for holidays notice missing | /visit/ | Drove to a closed store on 12/25 | Notice not posted | Content | S2 | P3 | Stephen Crabtree | Closed | 2025-12-25 | 2025-12-26 | 0 | 0 | 2 |   |
| WEB-131 | Store search does not find ISBNs | /store/ | Search by ISBN gives no results | Store search index covers title, author and description only | Code | S2 | P3 | Larkspur Digital (P. Bradley) | With vendor | 2025-12-17 | 2026-01-16 | 4 | 3 | 6 | Sent to Larkspur 1/5 |
| WEB-132 | Print button prints menu on every page | /plan/maps/ | Wasted paper | No print style in 2025 theme | Code | S3 | P4 | Larkspur Digital (P. Bradley) | Closed | 2025-12-19 | 2025-12-19 | 0 | 0 | 1 | Closed 1/26, new theme has print styles |
| WEB-133 | Contact form thank-you page blank | /about/contact/ | Blank page after Send | Thank-you page content deleted in page edit. Messages do arrive | Content | S3 | P4 | Bonnie Sanders | In hand | 2026-01-09 | 2026-01-14 | 2 | 2 | 2 |   |
| WEB-134 | Duplicate of WEB-131 | /store/ |   |   |   |   |   |   | Closed | 2025-12-29 | 2025-12-29 | 0 | 0 | 0 | Number used in error |
| WEB-135 | Store picture pages slow to load | /store/prints-posters/; /store/apparel/; /store/books/ | Pages slow, pictures arrive one at a time | Full-size images sent to every screen | Code | S3 | P4 | Larkspur Digital (P. Bradley) | With vendor | 2025-12-12 | 2026-01-20 | 4 | 4 | 7 | Sent to Larkspur 1/5 |
| WEB-136 | Walnut Rim phone number wrong | /visit/walnut-rim/ | Number reaches a private home | Two digits swapped | Content | S2 | P3 | Stephen Crabtree | Closed | 2025-12-22 | 2025-12-22 | 0 | 0 | 1 |   |
| WEB-137 | Year in page footer says 2025 | / | Footer out of date | Year typed by hand in footer | Content | S3 | P4 | Bonnie Sanders | Closed | 2026-01-02 | 2026-01-02 | 0 | 0 | 0 | Noted by staff, no visitor reports |
| WEB-138 | Gift card balance shows zero | /store/gift-cards/ | Balance page shows \$0.00 for a card with money on it | Not known yet. Cards sold at the store registers may not be reaching the website | Not determined | S2 | P3 | Web Administrator (S. Mendoza) | In hand | 2026-01-20 | 2026-01-22 | 2 | 2 | 2 | Asked register supplier 1/23 |

**Sheet: Feedback**

| Cycle | Item | Channel | Date | Page | Comment | Contact or session | Code | Passed to | Note |
|---|---|---|---|---|---|---|---|---|---|
| 2026-01 | FW-5144 | Widget | 2025-12-29 | /store/ | search for isbn 9780938216049 = 0 results | 68fec101 | WEB-131 |   |   |
| 2026-01 | FW-5145 | Widget | 2025-12-30 | /store/prints-posters/ | Photos load very slowly | 5d0a684d | WEB-135 |   |   |
| 2026-01 | HD-2202 | Ticket | 2025-12-30 |   | Calendar arrived bent, would like another | CT-23248 | NOTWEB | Stephen Crabtree | Replacement sent |
| 2026-01 | PH-026 | Phone | 2025-12-31 | /account/reset-password/ | Reset link "already used". Work email | CT-30503 | WEB-127 |   |   |
| 2026-01 | FW-5146 | Widget | 2026-01-02 | /visit/elden-station/ |   | 9236c467 | NONE |   |   |
| 2026-01 | FW-5147 | Widget | 2026-01-02 | /store/gift-cards/ | Gift card came through within a minute, perfect | 154fe717 | PRAISE |   |   |
| 2026-01 | HD-2212 | Ticket | 2026-01-05 | /membership/renew/ | Renewal receipt shows 2025 as the expiration year. It should be 2027. | CT-46114 | WEB-129 |   |   |
| 2026-01 | PH-027 | Phone | 2026-01-06 | /membership/renew/ | receipt says membership expired 2025, he renewed yesterday | CT-45783 | WEB-129 |   |   |
| 2026-01 | FW-5148 | Widget | 2026-01-06 | /store/apparel/ | Page crawls on my phone | c6db686a | WEB-135 |   |   |
| 2026-01 | FW-5149 | Widget | 2026-01-07 | /classes/ | Will there be a pottery class again? | 8cede114 | NOTWEB | Thuy Price | Spring list goes up 1/27 |
| 2026-01 | FW-5150 | Widget | 2026-01-08 | / |   | a62553bb | NONE |   |   |
| 2026-01 | HD-2218 | Ticket | 2026-01-09 | /about/contact/ | I filled in the contact form and the thank you page was blank. Did you get my message? | CT-35276 | WEB-133 |   |   |
| 2026-01 | FW-5151 | Widget | 2026-01-10 | /store/books/ | why can't I search by author or isbn | a4d313f9 | WEB-131 |   | Author search works. Coded for the ISBN part |
| 2026-01 | FW-5152 | Widget | 2026-01-11 | /plan/fees/ | Clear and simple | fd265a01 | PRAISE |   |   |
| 2026-01 | PH-028 | Phone | 2026-01-12 |   | lost glasses, Red Mesa store | CT-44558 | NOTWEB | Stephen Crabtree |   |
| 2026-01 | FW-5153 | Widget | 2026-01-13 | /store/prints-posters/ | Too slow, left | f19bd77d | WEB-135 |   |   |
| 2026-01 | FW-5154 | Widget | 2026-01-14 | /about/contact/ | blank page after I pressed send | 97a7bcba | WEB-133 |   |   |
| 2026-01 | HD-2227 | Ticket | 2026-01-14 | /account/reset-password/ | The reset link has expired every time, I click within a minute of it arriving. | CT-46092 | WEB-127 |   |   |
| 2026-01 | FW-5155 | Widget | 2026-01-15 | /news/ | hi | ef5d6f35 | NONE |   |   |
| 2026-01 | FW-5156 | Widget | 2026-01-16 | /store/ | Sort by price please | 8550cb46 | IDEA |   |   |
| 2026-01 | HD-2237 | Ticket | 2026-01-16 | /store/ | ISBN search returned nothing, so I have attached my list of titles. I also left a comment on the site. | CT-30718 | WEB-131 |   | Same contact as FW-5157. One person |
| 2026-01 | FW-5157 | Widget | 2026-01-16 | /store/books/ | Searched five ISBNs with no luck | CT-30718 | WEB-131 |   |   |
| 2026-01 | FW-5158 | Widget | 2026-01-18 | /store/kids/ | It's broken | 5531a5c0 | UNCLEAR |   | Nothing in the events log for the session |
| 2026-01 | FW-5159 | Widget | 2026-01-19 | /visit/cinder-basin/ |   | fbf78a6f | NONE |   |   |
| 2026-01 | PH-029 | Phone | 2026-01-20 | /store/prints-posters/ | site slow on the poster pages, gave up and called | CT-28259 | WEB-135 |   |   |
| 2026-01 | HD-2245 | Ticket | 2026-01-20 | /store/gift-cards/ | The balance page shows my gift card as \$0.00, but the store in Elden Station says there is \$25 on it. | CT-16671 | WEB-138 |   |   |
| 2026-01 | FW-5160 | Widget | 2026-01-21 | /plan/trail-conditions/ | Glad this is kept current | d62b4e6f | PRAISE |   |   |
| 2026-01 | FW-5161 | Widget | 2026-01-22 | /store/gift-cards/ | balance says zero, card is new | 02872c0e | WEB-138 |   |   |
| 2026-01 | FW-5162 | Widget | 2026-01-24 | /store/ |   | 1aa31372 | NONE |   |   |
| 2026-01 | PH-030 | Phone | 2026-01-24 |   | price of senior pass | not given | NOTWEB | Frances Adams | Park number given |

**Sheet: Cycles**

| Cycle | From | To | Items received | Review completed | Completed by |
|---|---|---|---|---|---|
| 2025-12 | 2025-11-03 | 2025-11-30 | 48 | 2025-12-02 | S. Mendoza |
| 2025-13 | 2025-12-01 | 2025-12-28 | 57 | 2025-12-30 | S. Mendoza |
| 2026-01 | 2025-12-29 | 2026-01-25 | 30 | 2026-01-27 | S. Mendoza |
| 2026-02 | 2026-01-26 | 2026-02-22 |   |   |   |

## helpdesk\_website\_tickets\_2026-02.xlsx

[Open the file](inputs/helpdesk_website_tickets_2026-02.xlsx) · Excel workbook, 11 KB

**Sheet: Tickets**

| Ticket | Created | Channel | Status | Contact ref | Mail domain | Subject | Message | Agent notes | Agent | Order / class |
|---|---|---|---|---|---|---|---|---|---|---|
| HD-2265 | 2026-01-29 08:47 | Email | Closed | CT-14778 | gmail.com | Member discount missing from order | I left a comment on the site yesterday as well. My order went through at full price because the checkout would not accept my member number. Card number is 031562, and I'm paid up through September. Please refund the 15%. | Found 031562 in the membership system, active to 9/30/26. Refunded \$7.22 on order 61220. | F. Adams | 61220 |
| HD-2271 | 2026-01-29 13:05 | Email | Closed | CT-26458 | yahoo.com | Jacket left at Walnut Rim | I left a blue rain jacket on the bench outside the store on Sunday. Has anyone turned it in? | Not at Walnut Rim. Description passed to the store. | Desk 2 |   |
| HD-2274 | 2026-01-30 09:22 | Email | Closed | CT-17336 | gmail.com | Charged twice | Last night I bought two books and my bank shows the same amount twice. I have two confirmation emails with different order numbers, 61224 and 61225. I only wanted one set. The page didn't change after I pressed the button, so I pressed it again. | Voided 61225. Told Stephen's team to ship only the first. | Desk 2 | 61224 |
| HD-2282 | 2026-02-02 08:15 | Email | Closed | CT-27878 | outlook.com | Re: shipping to Alaska | I tried the store again this morning and it still says no shipping options were found for Anchorage, AK 99504. I would like the geology map set before my trip in March. | Took order by phone, \$11.40 Priority. Retail confirms we do still ship to AK and HI. | F. Adams |   |
| HD-2285 | 2026-02-02 09:17 | Web form | Closed | CT-35461 | gmail.com | Night Sky class sold out before it opened | Your website and the January postcard both say registration opens Monday February 2 at 9:00 am. I was on the page at 8:55 and refreshing. At 9:01 I got as far as the form and it said class full. Please explain. | Sent to Thuy Price. TP: we did not open early on purpose, the Opens field on all six classes was set to 9:00 am on 2/2. Offered a place on the list for the fall class. | F. Adams | FI-2617 |
| HD-2291 | 2026-02-02 10:12 | Email | Closed | CT-17107 | aol.com | Can't register for Wildflower Walks | I have tried to sign up for Wildflower Walks since 9:30. On my iPhone everything is filled in and the Register button stays gray. I wrote a comment on the page too. Can you do it for me? | Registered by phone. Phone is an older iPhone on 15.8, can't update further. | Desk 2 | FI-2623 |
| HD-2296 | 2026-02-02 11:38 | Email | Open | CT-21997 | yahoo.com | Reading the Rocks registration | I have taken a class with you every spring for nine years. I was ready at 9:00 and Reading the Rocks was already full. Was there an early opening for donors? | No early opening. Passed to Thuy Price, who will call. | F. Adams | FI-2614 |
| HD-2301 | 2026-02-02 13:26 | Email | Closed | CT-14892 | outlook.com | Junior ranger booklets for my class | I teach third grade and download the junior ranger booklet every February. All three booklet links on the Junior Ranger page now give Page Not Found. We visit on the 12th. | Emailed the three PDFs as attachments. | Desk 2 |   |
| HD-2309 | 2026-02-03 08:05 | Email | Open | CT-47071 | gmail.com | Registration notice at 2 in the morning | I signed up for the Notify Me message for Night Sky Photography. It came at 2:01 am Monday. By the time I saw it at 7 the class was full. Your page says 9 am. | Passed to Thuy Price. TP: second half of the spring program opens Monday March 2 at 9:00 am, please make sure this doesn't happen again. | F. Adams | FI-2617 |
| HD-2318 | 2026-02-03 09:40 | Email | Closed | CT-11720 | yahoo.com | Newsletter link | The green button in today's email, See the Spring Classes, goes to a page that doesn't exist. | Told Bonnie Sanders. BS: typo in the button address. Corrected edition goes out Thursday 2/5. | Desk 2 |   |
| HD-2322 | 2026-02-03 13:02 | Email | Closed | CT-18975 | yahoo.com | No confirmation for Hand-Built Pottery | I registered for Hand-Built Pottery yesterday morning and paid. There was a thank you screen but no email. Am I in? | On the roster. Resent from the class record, says sent. | Desk 2 | FI-2620 |
| HD-2331 | 2026-02-03 14:51 | Email | Closed | CT-43142 | gmail.com | Duplicate order | I have been billed twice for the same puzzle and mug, orders 61239 and 61240, less than a minute apart. I believe I double clicked because nothing seemed to happen. | Refunded 61240. | F. Adams | 61239 |
| HD-2339 | 2026-02-03 16:20 | Web form | Closed | CT-16475 | outlook.com | Registration form on iPad | The registration form won't send from my iPad Air 2. The button at the bottom is gray and pressing it does nothing. Your site worked on it last fall. | iPadOS 15.8. Registered on a laptop in the end. | Desk 2 | FI-2626 |
| HD-2341 | 2026-02-03 17:08 | Email | Closed | CT-18335 | outlook.com | Overcharged for class | The form refused my member number, so I was charged \$145 for Wildflower Walks instead of the member price of \$125. My number is 038850. | Active member. (All the older cards start with a 0.) Refunded \$20. | F. Adams | FI-2623 |
| HD-2344 | 2026-02-04 10:33 | Email | Closed | CT-34073 | gmail.com | Wilderness First Aid confirmation | Registered Monday, paid, and have heard nothing. I need the confirmation for my employer. | On the roster. Sent a PDF of the roster line from our own mailbox, received. | Desk 2 | FI-2626 |
| HD-2351 | 2026-02-05 11:14 | Email | Closed | CT-35244 | gmail.com | Finding a book by ISBN | I'm a librarian and order by ISBN. Your store search returns no results for any of the five I tried, though I can see two of the titles on the site. | Sent her direct links. Known problem, WEB-131. | F. Adams |   |
| HD-2353 | 2026-02-06 09:29 | Email | Closed | CT-11192 | aol.com | Member price and confirmation | Two problems with my registration for Hand-Built Pottery on Wednesday. First, the form said my member number 019377 was not found and I paid the full price. Second, I never received a confirmation. | Active member. Refunded \$20. Confirmed place by phone, resend did not arrive either. | F. Adams | FI-2620 |
| HD-2356 | 2026-02-06 14:48 | Email | Closed | CT-11012 | icloud.com | Withdraw from pottery class | Please withdraw me from the March 21 pottery class, I have a surgery date that week. | Refund less \$25 fee per class policy. | Desk 2 | FI-2620 |
| HD-2361 | 2026-02-09 08:38 | Email | Closed | CT-39983 | outlook.com | Two charges from the Association | My statement shows two charges on February 7 for \$64.90. I placed one order. | Orders 61263 and 61264, nine seconds apart. Refunded the second. | Desk 2 | 61263 |
| HD-2370 | 2026-02-09 10:55 | Email | Closed | CT-36880 | outlook.com | Password reset | Every reset link I'm sent has expired or been used by the time I open it. I've asked for four. My work email checks links before they reach me, if that helps. | Same as WEB-127. Set a temporary password. | F. Adams |   |
| HD-2377 | 2026-02-09 15:17 | Web form | Closed | CT-46798 | gmail.com | Member number not accepted | Trying to use my discount on a print. It says Member not found. The number on my card is 046213 but when I look at the box after the error it shows 46213. | Active. Placed order for them with discount. | Desk 2 |   |
| HD-2384 | 2026-02-10 09:06 | Email | Closed | CT-22873 | outlook.com | Found my confirmation in junk | Just so you know, the confirmation for Wilderness First Aid went to my junk folder with a warning that the sender could not be verified. I nearly deleted it. | Thanked. Passed on to web team. | Desk 2 | FI-2626 |
| HD-2392 | 2026-02-10 11:42 | Email | Closed | CT-10805 | yahoo.com | I did not sign up for monthly giving | I gave \$100 on January 31 and the receipt says Monthly gift. I have never agreed to give monthly. Please stop this before the next charge. | Changed to one time. Told Susan Daniels. | F. Adams |   |
| HD-2394 | 2026-02-10 13:59 | Email | Closed | CT-32156 | gmail.com | APO address | I'm stationed overseas and wanted to send my daughter's calendar to our APO address (AE). The store says there are no shipping options. It worked at Christmas. | Took order by phone. | Desk 2 |   |
| HD-2396 | 2026-02-11 10:08 | Email | Open | CT-27713 | gmail.com | Website and screen readers | I am blind and use JAWS. Since the redesign, your main menu reads as six plain links. The pages that used to be listed under Store and Visit can't be reached from the keyboard. I can still get to them through search, with effort. | Thanked and passed to web team. Asked to be told when fixed. | F. Adams |   |
| HD-2403 | 2026-02-12 12:20 | Email | Closed | CT-25515 | yahoo.com | Winter Birds closed early | I was going to register for Saturday's Winter Birds class at lunch today. The page says registration closes Thursday at 5:00 pm and it had already closed when I tried at 12:10. | Thuy Price added them by hand, 4 seats were open. | Desk 2 | FI-2611 |
| HD-2407 | 2026-02-12 15:33 | Email | Closed | CT-20071 | gmail.com | No receipt for my order | I ordered a calendar on Tuesday and have no receipt. | Address on the order was typed as gmial.com. Corrected and resent, received. | Desk 2 | 61278 |
| HD-2416 | 2026-02-13 09:13 | Email | Closed | CT-36636 | gmail.com | Can't finish registration | The registration page won't let me finish. I have put in name, phone, email and emergency contact and the button does not light up. I am using Safari on an iPhone, version 16.2. | Registered by phone. | F. Adams | FI-2626 |
| HD-2420 | 2026-02-13 16:40 | Email | Closed | CT-14076 | outlook.com | Suggestion | It would be good to save more than one shipping address in my account. I send gifts to four grandchildren. | Thanked. | Desk 2 |   |
| HD-2429 | 2026-02-16 08:24 | Email | Closed | CT-42637 | gmail.com | Wrong hours on website | I phoned yesterday about this too. We drove 40 minutes to Cinder Basin on Saturday because your page gives the closing time as 6:00 pm. It closed at 4:30. Please correct it. | Apologized. Winter hours are 9:00 to 4:30 at Cinder Basin, November 1 to March 31. | F. Adams |   |
| HD-2435 | 2026-02-16 10:49 | Email | Closed | CT-33874 | yahoo.com | Cannot renew | My membership ends this month and the renewal page says Member not found. I have the card in my hand: 022904. I do not want to lose my years. | Renewed by phone. | Desk 2 |   |
| HD-2439 | 2026-02-16 14:02 | Email | Closed | CT-18965 | gmail.com | Wildflower Walks | I registered on Saturday for Wildflower Walks, and my sister did too. Neither of us has received a confirmation. | Both on the roster. Resent twice, nothing arrived. Both have Gmail. | F. Adams | FI-2623 |
| HD-2446 | 2026-02-17 09:36 | Email | Closed | CT-48719 | aol.com | Discount not working | My member discount isn't working. Number 118342. | Membership lapsed 12/31/25. Renewed by phone, discount applied. | Desk 2 |   |
| HD-2453 | 2026-02-18 11:27 | Email | Closed | CT-40095 | outlook.com | Reset link already used | The password reset email says the link has been used. I have not used it. Could you reset it for me? | Temporary password. WEB-127. | Desk 2 |   |
| HD-2455 | 2026-02-19 13:44 | Email | Open | CT-42143 | yahoo.com | Please darken the text | I have low vision. The old website was fine. On the new one the body text is so pale that I can't read the class descriptions or prices, even at 200 percent. | Read class details to her by phone. Passed to web team. | F. Adams |   |
| HD-2462 | 2026-02-20 09:58 | Email | Closed | CT-28956 | gmail.com | Wrong size sent | I ordered the canyon T-shirt in large and received a medium. Order 61294. | Exchange sent. | Desk 2 | 61294 |

## member\_services\_phone\_log\_2026-02.xlsx

[Open the file](inputs/member_services_phone_log_2026-02.xlsx) · Excel workbook, 8 KB

**Sheet: Phone log**

| No. | Date | Time | Desk | Contact ref | Re | What they said | What we did |
|---|---|---|---|---|---|---|---|
| PH-031 | 2026-01-30 | 14:35 | FA |   | general | Says the new website is very handsome, wanted us to tell somebody | told her I would |
| PH-032 | 2026-02-01 | 10:20 | 2 | CT-10898 | hours | drove to C. Basin last night, web page said 6, closed. Also could not get the trail map off the maps page, "not found" | apologized, gave winter hrs. mailed map |
| PH-033 | 2026-02-02 | 09:21 | FA | CT-30523 | class reg | On at 9 sharp, Night Sky full. Wants to know who got in and how | took number for Thuy |
| PH-034 | 2026-02-02 | 10:04 | 2 | CT-46926 | class reg | Same, Reading the Rocks full at 9 | took number for Thuy |
| PH-035 | 2026-02-02 | 11:15 | 2 | CT-35831 | renewal | Renewal page still won't take her number, 027419. Left a comment on the site last week, nobody answered | renewed by phone |
| PH-036 | 2026-02-02 | 15:30 | FA | CT-17336 | orders | Second charge still on the card, from last week | bank pending, will drop off in 3-5 days |
| PH-037 | 2026-02-04 | 09:12 | FA | CT-21997 | class reg | Calling back about Reading the Rocks. Has not heard from anyone. Upset | Thuy called her at 11 |
| PH-038 | 2026-02-04 | 11:40 | 2 | CT-14892 | jr ranger | Teacher. Booklets came thanks but links on the page are still dead | told web team will look |
| PH-039 | 2026-02-04 | 13:55 | 2 | CT-13955 | member disc | website says not a member. number 009148, joined in the 90s | placed order by phone w/ 15% off |
| PH-040 | 2026-02-04 | 15:10 | FA | CT-38497 | newsletter | link to classes in the email doesn't go anywhere | told him Classes in the top menu |
| PH-041 | 2026-02-05 | 10:32 | 2 | CT-18975 | class conf | Pottery, still no email, we resent it Tuesday. Yahoo | read her the details. she is on the roster |
| PH-042 | 2026-02-05 | 14:18 | FA | CT-37468 | class reg | iPhone 7, register button gray. Worked on her husband's laptop | no action |
| PH-043 | 2026-02-07 | 11:25 | 2 |   | road | is the road to Red Mesa open after the snow | gave park number |
| PH-044 | 2026-02-09 | 09:48 | FA | CT-39184 | class conf | No confirmation for Reading the Rocks from last Monday, uses AOL | on roster. mailed a letter |
| PH-045 | 2026-02-10 | 16:05 | 2 | CT-33554 | return | wants to return a fleece from Christmas | sent return slip |
| PH-046 | 2026-02-11 | 10:57 | 2 | CT-13840 | renewal | tried 4 times to renew online, not found. 033671. Daughter's number works, hers starts with 1 | renewed by phone |
| PH-047 | 2026-02-12 | 14:22 | FA | CT-31852 | orders | charged twice on Feb 8, 61266 and 61267. Just got her statement. Says the page froze so she pressed again | refunded 2nd |
| PH-048 | 2026-02-13 | 09:35 | 2 | CT-46925 | menu | iPad. touches Visit in the menu and it goes straight to the page, list of places never stays up | walked her to the page |
| PH-049 | 2026-02-13 | 13:08 | FA | CT-18823 | maps | Red Mesa map link goes to page not found | emailed the pdf |
| PH-050 | 2026-02-14 | 16:52 | 2 | CT-37788 | hours | at Cinder Basin now, doors locked, website says 6 | apologized, gave hrs |
| PH-051 | 2026-02-15 | 10:15 | FA | CT-42637 | hours | drove out to Cinder Basin Sat, closed, page says 6 pm. Will be writing | apologized |
| PH-052 | 2026-02-17 | 10:40 | 2 | CT-12920 | shipping | Hilo, Hawaii. Cart says no shipping options | took order by phone |
| PH-053 | 2026-02-18 | 09:26 | FA | CT-15675 | class reg | iPad, older one. cannot press Register for Wildflower | registered him by phone. Settings says 15.7 |
| PH-054 | 2026-02-19 | 11:33 | 2 | CT-37791 | member disc | number not found at checkout. 040055. husband read it out twice, I checked it, it's right | placed by phone |
| PH-055 | 2026-02-19 | 15:47 | FA | CT-30141 | gift | gave \$25 on the 17th, got a letter thanking him for becoming a monthly donor. says he never picked monthly | changed to one time. told Susan |
| PH-056 | 2026-02-20 | 10:28 | 2 | would not give | books | wanted title by ISBN, search gives nothing | found it for him, in stock |
| PH-057 | 2026-02-20 | 14:10 | 2 | CT-45188 | website | print too light to read, wants the old site back | noted |
| PH-058 | 2026-02-21 | 11:50 | FA | would not give | pass | asking price of annual park pass | gave park number |

## page\_inventory.xlsx

[Open the file](inputs/page_inventory.xlsx) · Excel workbook, 8 KB

**Sheet: Pages**

| Path | Page | Template | Main parts | Content owner | Department | Content last edited | Notes |
|---|---|---|---|---|---|---|---|
| / | Home | home | Photo banner, news strip | Bonnie Sanders | Communications | 2026-01-27 |   |
| /visit/ | Visit: locations and hours | landing | Hours table, all four stores | Stephen Crabtree | Retail | 2025-11-03 | Winter hours entered for all stores |
| /visit/cinder-basin/ | Cinder Basin store | location | Hours box (typed on page), directions | Stephen Crabtree | Retail | 2025-05-22 |   |
| /visit/elden-station/ | Elden Station store and offices | location | Hours box (typed on page), directions | Stephen Crabtree | Retail | 2025-11-03 |   |
| /visit/red-mesa/ | Red Mesa store | location | Hours box (typed on page), directions | Stephen Crabtree | Retail | 2025-11-03 |   |
| /visit/walnut-rim/ | Walnut Rim store | location | Hours box (typed on page), directions | Stephen Crabtree | Retail | 2025-12-22 |   |
| /plan/ | Plan your visit | landing | Link cards | Bonnie Sanders | Communications | 2026-01-26 |   |
| /plan/accessibility/ | Accessibility | page | Text | Bonnie Sanders | Communications | 2025-06-11 |   |
| /plan/directions/ | Directions | page | Map embed | Bonnie Sanders | Communications | 2025-10-22 |   |
| /plan/fees/ | Entrance fees | page | Text, table | Bonnie Sanders | Communications | 2026-01-05 |   |
| /plan/junior-ranger/ | Junior Ranger | page | Download block, 3 PDFs | Bonnie Sanders | Communications | 2025-08-19 |   |
| /plan/maps/ | Maps | page | Download block, 3 PDFs | Bonnie Sanders | Communications | 2025-08-19 |   |
| /plan/trail-conditions/ | Trail conditions | page | Text | Bonnie Sanders | Communications | 2026-02-20 | Updated weekly |
| /classes/ | Field Institute classes | landing | Class list (field-registration) | Thuy Price | Field Institute | 2026-01-27 |   |
| /classes/spring-2026/ | Spring 2026 classes | class list | Class list (field-registration) | Thuy Price | Field Institute | 2026-01-27 | Newsletter and postcard link here |
| /classes/winter-birds/ | FI-2611 Winter Birds of the Rim Country | class | Class record. Feb 14, 12 seats | Thuy Price | Field Institute | 2026-01-28 |   |
| /classes/reading-the-rocks/ | FI-2614 Reading the Rocks | class | Class record. Mar 7, 14 seats | Thuy Price | Field Institute | 2026-01-28 |   |
| /classes/night-sky-photography/ | FI-2617 Night Sky Photography | class | Class record. Mar 14, 12 seats | Thuy Price | Field Institute | 2026-01-28 |   |
| /classes/hand-built-pottery/ | FI-2620 Hand-Built Pottery | class | Class record. Mar 21, 10 seats | Thuy Price | Field Institute | 2026-01-28 |   |
| /classes/wildflower-walks/ | FI-2623 Wildflower Walks | class | Class record. Apr 11, 16 seats | Thuy Price | Field Institute | 2026-01-28 |   |
| /classes/wilderness-first-aid/ | FI-2626 Wilderness First Aid | class | Class record. Apr 18-19, 18 seats | Thuy Price | Field Institute | 2026-01-28 |   |
| /classes/register/ | Class registration form | form | class-registration.js, member-lookup.js | Thuy Price | Field Institute | 2026-01-27 | Form built by Larkspur |
| /store/ | Store | shop | Product grid, store search | Stephen Crabtree | Retail | 2026-01-27 |   |
| /store/apparel/ | Apparel | shop category | Product grid | Stephen Crabtree | Retail | 2026-01-12 |   |
| /store/books/ | Books | shop category | Product grid | Stephen Crabtree | Retail | 2026-01-20 |   |
| /store/calendars/ | Calendars | shop category | Product grid | Stephen Crabtree | Retail | 2026-01-06 |   |
| /store/kids/ | Kids | shop category | Product grid | Stephen Crabtree | Retail | 2026-01-12 |   |
| /store/prints-posters/ | Prints and posters | shop category | Product grid | Stephen Crabtree | Retail | 2025-12-15 |   |
| /store/gift-cards/ | Gift cards | page | Balance form | Stephen Crabtree | Retail | 2025-11-24 |   |
| /store/shipping/ | Shipping information | page | Text | Stephen Crabtree | Retail | 2025-11-11 |   |
| /store/cart/ | Cart | woocommerce | member-lookup.js, shipping estimate | Samuel Mendoza | Digital Services | 2026-01-27 |   |
| /store/checkout/ | Checkout | woocommerce | member-lookup.js, payment | Samuel Mendoza | Digital Services | 2026-01-27 |   |
| /membership/ | Membership | landing | Text, level cards | Susan Daniels | Development | 2026-01-15 |   |
| /membership/benefits/ | Member benefits | page | Text, table | Susan Daniels | Development | 2026-01-15 | 15% off in stores and online, member price on classes |
| /membership/gift/ | Gift membership | form | Order form | Susan Daniels | Development | 2025-11-19 |   |
| /membership/join/ | Join | form | Order form | Susan Daniels | Development | 2026-01-15 |   |
| /membership/renew/ | Renew | form | member-lookup.js, order form | Susan Daniels | Development | 2026-01-27 |   |
| /give/ | Give | form | Gift form | Susan Daniels | Development | 2026-01-27 |   |
| /account/ | My account | woocommerce | Orders, addresses | Samuel Mendoza | Digital Services | 2026-01-27 |   |
| /account/reset-password/ | Reset password | woocommerce | Reset form | Samuel Mendoza | Digital Services | 2026-01-27 |   |
| /news/ | News | blog | Post list | Bonnie Sanders | Communications | 2026-02-17 |   |
| /about/ | About the Association | page | Text | Bonnie Sanders | Communications | 2025-12-04 |   |
| /about/contact/ | Contact us | form | contact-form.js | Bonnie Sanders | Communications | 2026-01-08 |   |
| /about/jobs/ | Jobs | page | Text | Bonnie Sanders | Communications | 2026-02-09 |   |

## site\_events\_2026-02.log

[Open the file](inputs/site_events_2026-02.log) · log, 83 KB

```
# Site events log, forms and checkout. Filtered export for feedback review, cycle 2026-02
# Range 2026-01-26 00:00 to 2026-02-22 23:59, Arizona time (UTC-7) | components: class_reg client_error deploy gift http_404 mail member_lookup order scheduler search shipping
# Staff addresses excluded. sid = visitor session
2026-01-26T08:06:36-07:00 INFO  order         sid=c42fd1a1 created order=61208 total=26.90
2026-01-26T08:06:39-07:00 INFO  mail          sid=c42fd1a1 template=order_receipt via=primary order=61208 to_domain=icloud.com status=delivered
2026-01-26T09:47:39-07:00 INFO  order         sid=8f23dc93 created order=61209 total=72.45
2026-01-26T09:47:42-07:00 INFO  mail          sid=8f23dc93 template=order_receipt via=primary order=61209 to_domain=gmail.com status=delivered
2026-01-26T10:09:20-07:00 INFO  search        sid=29df2882 term="9780938216124" results=0
2026-01-26T11:06:21-07:00 INFO  member_lookup sid=195bdf60 page=/store/checkout/ member_no="010409" result=active
2026-01-26T13:13:40-07:00 INFO  gift          sid=ba7e8597 accepted amount=50.00 frequency=one_time
2026-01-26T13:15:30-07:00 INFO  order         sid=e2cd2f3b created order=61210 total=26.90
2026-01-26T13:15:35-07:00 INFO  mail          sid=e2cd2f3b template=order_receipt via=primary order=61210 to_domain=icloud.com status=delivered
2026-01-26T14:03:55-07:00 INFO  member_lookup sid=8af36cc5 page=/membership/renew/ member_no="118509" result=active
2026-01-26T14:26:03-07:00 INFO  order         sid=c5a25208 created order=61211 total=44.45
2026-01-26T14:26:07-07:00 INFO  mail          sid=c5a25208 template=order_receipt via=primary order=61211 to_domain=yahoo.com status=delivered
2026-01-26T14:29:15-07:00 INFO  order         sid=6a1d9bc3 created order=61212 total=71.85
2026-01-26T14:29:18-07:00 INFO  mail          sid=6a1d9bc3 template=order_receipt via=primary order=61212 to_domain=gmail.com status=delivered
2026-01-26T15:49:32-07:00 INFO  member_lookup sid=1cc3aab5 page=/store/checkout/ member_no="103112" result=active
2026-01-26T16:44:50-07:00 INFO  order         sid=96474eba created order=61213 total=64.50
2026-01-26T16:44:52-07:00 INFO  mail          sid=96474eba template=order_receipt via=primary order=61213 to_domain=gmail.com status=delivered
2026-01-26T19:02:02-07:00 INFO  gift          sid=29fc1227 accepted amount=25.00 frequency=one_time
2026-01-26T20:01:15-07:00 INFO  member_lookup sid=339efde1 page=/membership/renew/ member_no="009558" result=active
2026-01-26T20:16:37-07:00 INFO  order         sid=e1455616 created order=61214 total=27.95
2026-01-26T20:16:42-07:00 INFO  mail          sid=e1455616 template=order_receipt via=primary order=61214 to_domain=gmail.com status=delivered
2026-01-27T00:28:50-07:00 INFO  member_lookup sid=ea3d8b55 page=/membership/renew/ member_no="117544" result=active
2026-01-27T09:39:14-07:00 INFO  gift          sid=cc252d74 accepted amount=100.00 frequency=one_time
2026-01-27T10:03:58-07:00 INFO  search        sid=5ba8bab0 term="9780938216156" results=0
2026-01-27T11:12:17-07:00 INFO  order         sid=5c52f3b8 created order=61215 total=65.95
2026-01-27T11:12:19-07:00 INFO  mail          sid=5c52f3b8 template=order_receipt via=primary order=61215 to_domain=other status=delivered
2026-01-27T13:35:40-07:00 INFO  order         sid=492ca802 created order=61216 total=79.80
2026-01-27T13:35:43-07:00 INFO  mail          sid=492ca802 template=order_receipt via=primary order=61216 to_domain=other status=delivered
2026-01-27T16:50:47-07:00 INFO  member_lookup sid=0b7259f1 page=/store/checkout/ member_no="034116" result=active
2026-01-27T16:54:47-07:00 INFO  member_lookup sid=d4e22dac page=/membership/renew/ member_no="030020" result=active
2026-01-27T21:00:12-07:00 INFO  deploy        sid=-        release=R26.01 status=live
2026-01-28T07:54:01-07:00 WARN  member_lookup sid=9e8843fa page=/store/checkout/ member_no=24452 result=not_found
2026-01-28T08:30:09-07:00 INFO  member_lookup sid=2b7a88b9 page=/store/checkout/ member_no=109131 result=active
2026-01-28T09:25:11-07:00 WARN  member_lookup sid=1826a863 page=/store/checkout/ member_no=31562 result=not_found
2026-01-28T09:27:11-07:00 WARN  member_lookup sid=1826a863 page=/store/checkout/ member_no=31562 result=not_found
2026-01-28T10:14:05-07:00 INFO  scheduler     sid=-        queued job=class_reg_open class=FI-2611 opens_field="2026-02-02 09:00" run_at=2026-02-02T09:00:00Z
2026-01-28T10:14:08-07:00 INFO  scheduler     sid=-        queued job=class_reg_open class=FI-2614 opens_field="2026-02-02 09:00" run_at=2026-02-02T09:00:00Z
2026-01-28T10:14:11-07:00 INFO  scheduler     sid=-        queued job=class_reg_open class=FI-2617 opens_field="2026-02-02 09:00" run_at=2026-02-02T09:00:00Z
2026-01-28T10:14:14-07:00 INFO  scheduler     sid=-        queued job=class_reg_open class=FI-2620 opens_field="2026-02-02 09:00" run_at=2026-02-02T09:00:00Z
2026-01-28T10:14:17-07:00 INFO  scheduler     sid=-        queued job=class_reg_open class=FI-2623 opens_field="2026-02-02 09:00" run_at=2026-02-02T09:00:00Z
2026-01-28T10:14:20-07:00 INFO  scheduler     sid=-        queued job=class_reg_open class=FI-2626 opens_field="2026-02-02 09:00" run_at=2026-02-02T09:00:00Z
2026-01-28T10:16:02-07:00 INFO  scheduler     sid=-        queued job=class_reg_close class=FI-2611 closes_field="2026-02-12 17:00" run_at=2026-02-12T17:00:00Z
2026-01-28T10:26:17-07:00 WARN  member_lookup sid=df36564a page=/store/checkout/ member_no=14823 result=not_found
2026-01-28T13:21:16-07:00 WARN  member_lookup sid=84de1bad page=/classes/register/ member_no=24566 result=not_found
2026-01-28T14:05:36-07:00 WARN  http_404      sid=88f65dcc path=/wp-content/uploads/maps/cinder-basin-trail-map.pdf ref=/plan/maps/
2026-01-28T15:28:24-07:00 INFO  order         sid=3aa41e00 created order=61217 total=58.00
2026-01-28T15:28:26-07:00 INFO  mail          sid=3aa41e00 template=order_receipt via=primary order=61217 to_domain=outlook.com status=delivered
2026-01-28T16:02:05-07:00 INFO  order         sid=5b582539 created order=61218 total=32.00
2026-01-28T16:02:10-07:00 INFO  mail          sid=5b582539 template=order_receipt via=primary order=61218 to_domain=gmail.com status=delivered
2026-01-28T18:05:47-07:00 WARN  http_404      sid=238d1a69 path=/wp-content/uploads/education/junior-ranger-cinder-basin.pdf ref=/plan/junior-ranger/
2026-01-28T18:22:37-07:00 INFO  order         sid=1e982b71 created order=61219 total=36.50
2026-01-28T18:22:39-07:00 INFO  mail          sid=1e982b71 template=order_receipt via=primary order=61219 to_domain=gmail.com status=delivered
2026-01-28T19:12:33-07:00 WARN  member_lookup sid=a23f0d6f page=/store/checkout/ member_no=31562 result=not_found
2026-01-28T19:15:58-07:00 INFO  order         sid=a23f0d6f created order=61220 total=48.15
2026-01-28T19:16:01-07:00 INFO  mail          sid=a23f0d6f template=order_receipt via=primary order=61220 to_domain=gmail.com status=delivered
2026-01-28T21:26:47-07:00 INFO  member_lookup sid=e35096df page=/store/checkout/ member_no=115958 result=active
2026-01-29T08:32:10-07:00 INFO  member_lookup sid=eedd8598 page=/membership/renew/ member_no=121538 result=active
2026-01-29T10:56:57-07:00 INFO  order         sid=abc6f612 created order=61221 total=22.90
2026-01-29T10:57:23-07:00 INFO  mail          sid=abc6f612 template=order_receipt via=primary order=61221 to_domain=gmail.com status=delivered
2026-01-29T11:31:42-07:00 WARN  http_404      sid=9f1eed32 path=/wp-content/uploads/education/junior-ranger-walnut-rim.pdf ref=/plan/junior-ranger/
2026-01-29T11:34:18-07:00 WARN  http_404      sid=583ab697 path=/wp-content/uploads/maps/red-mesa-trail-map.pdf ref=/plan/maps/
2026-01-29T12:01:34-07:00 INFO  gift          sid=d77c285e accepted amount=50.00 frequency=monthly
2026-01-29T14:21:29-07:00 INFO  order         sid=4d3f55f5 created order=61222 total=42.90
2026-01-29T14:21:31-07:00 INFO  mail          sid=4d3f55f5 template=order_receipt via=primary order=61222 to_domain=yahoo.com status=delivered
2026-01-29T14:36:09-07:00 INFO  member_lookup sid=51b7cfbc page=/store/checkout/ member_no=123481 result=active
2026-01-29T20:33:51-07:00 INFO  order         sid=72c2b018 created order=61223 total=50.85
2026-01-29T20:33:54-07:00 INFO  mail          sid=72c2b018 template=order_receipt via=primary order=61223 to_domain=gmail.com status=delivered
2026-01-29T20:41:56-07:00 INFO  order         sid=c285acd0 created order=61224 total=51.85
2026-01-29T20:41:58-07:00 INFO  mail          sid=c285acd0 template=order_receipt via=primary order=61224 to_domain=gmail.com status=delivered
2026-01-29T20:42:18-07:00 INFO  order         sid=c285acd0 created order=61225 total=51.85
2026-01-29T20:42:23-07:00 INFO  mail          sid=c285acd0 template=order_receipt via=primary order=61225 to_domain=gmail.com status=delivered
2026-01-30T07:02:11-07:00 INFO  order         sid=542011c0 created order=61226 total=95.95
2026-01-30T07:02:13-07:00 INFO  mail          sid=542011c0 template=order_receipt via=primary order=61226 to_domain=icloud.com status=delivered
2026-01-30T08:06:16-07:00 INFO  order         sid=f8380776 created order=61227 total=18.95
2026-01-30T08:06:21-07:00 INFO  mail          sid=f8380776 template=order_receipt via=primary order=61227 to_domain=gmail.com status=delivered
2026-01-30T09:42:31-07:00 INFO  order         sid=171e2b32 created order=61228 total=26.90
2026-01-30T09:42:33-07:00 INFO  mail          sid=171e2b32 template=order_receipt via=primary order=61228 to_domain=gmail.com status=delivered
2026-01-30T11:20:17-07:00 WARN  member_lookup sid=8c87e840 page=/membership/renew/ member_no=27419 result=not_found
2026-01-30T11:22:17-07:00 WARN  member_lookup sid=8c87e840 page=/membership/renew/ member_no=27419 result=not_found
2026-01-30T12:20:56-07:00 INFO  order         sid=f4b4bfc1 created order=61229 total=24.95
2026-01-30T12:20:58-07:00 INFO  mail          sid=f4b4bfc1 template=order_receipt via=primary order=61229 to_domain=aol.com status=delivered
2026-01-30T15:06:47-07:00 INFO  member_lookup sid=ef65dfa6 page=/classes/register/ member_no=115832 result=active
2026-01-30T18:47:46-07:00 WARN  member_lookup sid=c2a61a41 page=/store/checkout/ member_no=25182 result=not_found
2026-01-30T19:16:55-07:00 WARN  member_lookup sid=52f0e555 page=/classes/register/ member_no=33795 result=not_found
2026-01-30T20:10:12-07:00 WARN  shipping      sid=aeb7ad0c result=no_method country=US state=HI zone=none
2026-01-30T21:52:03-07:00 INFO  order         sid=f27049ce created order=61230 total=14.95
2026-01-30T21:52:07-07:00 INFO  mail          sid=f27049ce template=order_receipt via=primary order=61230 to_domain=yahoo.com status=delivered
2026-01-31T02:05:23-07:00 WARN  http_404      sid=4cb56015 path=/wp-content/uploads/maps/walnut-rim-trail-map.pdf ref=/plan/maps/
2026-01-31T07:46:39-07:00 WARN  http_404      sid=b87b16cc path=/wp-content/uploads/education/junior-ranger-walnut-rim.pdf ref=/plan/junior-ranger/
2026-01-31T08:49:25-07:00 WARN  http_404      sid=726fe73a path=/wp-content/uploads/education/junior-ranger-red-mesa.pdf ref=/plan/junior-ranger/
2026-01-31T12:12:38-07:00 WARN  http_404      sid=de1a9bb6 path=/wp-content/uploads/maps/cinder-basin-trail-map.pdf ref=/plan/maps/
2026-01-31T12:13:38-07:00 WARN  http_404      sid=de1a9bb6 path=/wp-content/uploads/maps/walnut-rim-trail-map.pdf ref=/plan/maps/
2026-01-31T12:14:38-07:00 WARN  http_404      sid=de1a9bb6 path=/wp-content/uploads/maps/red-mesa-trail-map.pdf ref=/plan/maps/
2026-01-31T12:35:40-07:00 WARN  http_404      sid=d32f90a5 path=/wp-content/uploads/maps/cinder-basin-trail-map.pdf ref=/plan/maps/
2026-01-31T13:50:54-07:00 INFO  order         sid=55b21610 created order=61231 total=64.50
2026-01-31T13:50:56-07:00 INFO  mail          sid=55b21610 template=order_receipt via=primary order=61231 to_domain=outlook.com status=delivered
2026-01-31T13:51:08-07:00 INFO  order         sid=55b21610 created order=61232 total=64.50

… (the rest is in the original file)
```

## website\_feedback\_2026-02.csv

[Open the file](inputs/website_feedback_2026-02.csv) · CSV table, 19 KB

| response\_id | submitted\_at | page\_path | rating\_1to5 | comment | contact\_ref | session\_ref | user\_agent | viewport |
|---|---|---|---|---|---|---|---|---|
| FW-5163 | 2026-01-26 10:12:20 | /store/ | 2 | typed in an ISBN, 9780938216124, nothing. Found the book by scrolling through 6 pages. |   | 29df2882 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 | 1366x641 |
| FW-5164 | 2026-01-26 19:40:00 | /visit/walnut-rim/ | 5 | Lovely staff and the page told us just what to bring. Thank you |   | 65c6a766 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Mobile/15E148 Safari/604.1 | 393x660 |
| FW-5165 | 2026-01-27 08:55:46 | /account/reset-password/ | 1 | The reset link says it has already been used. I have clicked it ONCE. | CT-46528 | fc297e65 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 Edg/144.0.0.0 | 1920x953 |
| FW-5166 | 2026-01-27 13:20:37 | /plan/accessibility/ | 4 |   |   | a23b1514 | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Mobile Safari/537.36 | 360x668 |
| FW-5167 | 2026-01-28 09:31:11 | /store/checkout/ | 1 | It says my member number isn't found. I have been a member since 2006! No 15% off. | CT-14778 | 1826a863 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 | 1920x945 |
| FW-5168 | 2026-01-28 14:08:36 | /plan/maps/ | 1 | Cinder Basin trail map = page not found | CT-47107 | 88f65dcc | Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 | 1728x992 |
| FW-5169 | 2026-01-28 20:17:30 | / | 5 | New site looks great. Love the photos |   | 1558919b | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Mobile/15E148 Safari/604.1 | 430x740 |
| FW-5170 | 2026-01-29 07:48:05 | /classes/ | 2 | Who picked pale gray letters on a cream page? I have good eyes and I can't read the class details. |   | c4039cfe | Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:147.0) Gecko/20100101 Firefox/147.0 | 1920x947 |
| FW-5171 | 2026-01-29 16:02:25 | /store/books/ | 3 |   |   | 228c9e61 | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Mobile Safari/537.36 | 360x668 |
| FW-5172 | 2026-01-30 11:26:17 | /membership/renew/ | 1 | Tried to renew and it tells me there is no member with that number. The number is right off my card 027419. | CT-35831 | 8c87e840 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 Edg/144.0.0.0 | 1536x738 |
| FW-5173 | 2026-01-30 18:44:28 | /about/ | 3 | A page saying who runs which store would be useful, with a direct phone number for each |   | 3044b9d4 | Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15 | 1512x857 |
| FW-5174 | 2026-01-31 12:15:38 | /plan/maps/ | 2 | none of the pdf maps open from my phone, tried three |   | de1a9bb6 | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Mobile Safari/537.36 | 412x785 |
| FW-5175 | 2026-01-31 17:22:40 | /visit/cinder-basin/ | 1 | Your page says open until 6. We got there at 4:50 and the store was dark. | CT-23703 | 9e107d4f | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Mobile Safari/537.36 | 412x785 |
| FW-5176 | 2026-02-01 08:36:55 | /store/prints-posters/ | 2 | took forever to load, pictures come in one at a time |   | 6117a4f4 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 Edg/144.0.0.0 | 1920x953 |
| FW-5177 | 2026-02-01 15:51:09 | /store/cart/ | 1 | No shipping options were found for my address. I am in Anchorage. You have shipped to me before. | CT-27878 | ec1674bf | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 | 1366x641 |
| FW-5178 | 2026-02-01 21:05:58 | /membership/ | 2 | the type is too faint, had to highlight it with the mouse to read the benefits |   | 2f163638 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 | 1920x945 |
| FW-5179 | 2026-02-02 07:20:51 | /classes/spring-2026/ | 3 | The page says registration opens at 9 am today but it was already open when I got up at 6. Got my spot, but is that fair to everybody else? | CT-31464 | dd6681e5 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Mobile/15E148 Safari/604.1 | 393x660 |
| FW-5180 | 2026-02-02 09:03:19 | /classes/night-sky-photography/ | 1 | It is 9:02 and Night Sky Photography is FULL. Registration opened at 9:00. How?? | CT-35461 | d09e4010 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 | 1536x730 |
| FW-5181 | 2026-02-02 09:09:46 | /classes/reading-the-rocks/ | 1 | Logged in at nine on the dot and no seats left. Did you sell them ahead of time? |   | c451f611 | Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 | 1440x789 |
| FW-5182 | 2026-02-02 09:34:35 | /classes/register/ | 1 | Filled in everything twice and the Register button stays gray. Wildflower Walks, one person. | CT-17107 | 9b164ee9 | Mozilla/5.0 (iPhone; CPU iPhone OS 15\_8 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.6.6 Mobile/15E148 Safari/604.1 | 375x553 |
| FW-5183 | 2026-02-02 10:47:19 | /classes/register/ | 2 | Member price would not come up so I paid the full \$145. I am a member |   | 7bfec502 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 Edg/144.0.0.0 | 1536x738 |
| FW-5184 | 2026-02-02 12:22:42 | /classes/register/ | 1 | wont let me submit. all boxes filled in |   | 6b7a02cb | Mozilla/5.0 (iPhone; CPU iPhone OS 16\_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.1 Mobile/15E148 Safari/604.1 | 390x664 |
| FW-5185 | 2026-02-02 18:30:44 | / | 4 |   |   | b4c5efee | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Mobile/15E148 Safari/604.1 | 430x740 |
| FW-5186 | 2026-02-03 08:11:38 | /classes/sping-2026/ | 1 | Clicked See the Spring Classes in your newsletter and got this |   | 4f51077e | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 | 1366x641 |
| FW-5187 | 2026-02-03 08:26:51 | /classes/sping-2026/ | 1 | newsletter link is broken |   | be490718 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Mobile/15E148 Safari/604.1 | 393x660 |
| FW-5188 | 2026-02-03 10:58:04 | /classes/register/ | 1 | button |   | 120a4fb5 | Mozilla/5.0 (iPhone; CPU iPhone OS 16\_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.3 Mobile/15E148 Safari/604.1 | 414x720 |
| FW-5189 | 2026-02-03 19:14:59 | /classes/sping-2026/ | 2 | Came from your email. Page not found. Found the classes from the menu in the end. | CT-48102 | 0a1b3c9b | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Mobile Safari/537.36 | 360x668 |
| FW-5190 | 2026-02-03 20:02:41 | /visit/elden-station/ | 5 | Frances at the desk was wonderful with my grandsons |   | a6443903 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Mobile/15E148 Safari/604.1 | 430x740 |
| FW-5191 | 2026-02-04 07:33:08 | /classes/sping-2026/ | 1 | 404 from the newsletter |   | 6abf949d | Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15 | 1440x790 |
| FW-5192 | 2026-02-04 13:40:32 | /classes/register/ | 1 | Register button can't be pressed. I use Chrome, same thing in Safari. iPhone. |   | 630ddd04 | Mozilla/5.0 (iPhone; CPU iPhone OS 15\_8 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) CriOS/121.0.6167.66 Mobile/15E148 Safari/604.1 | 375x548 |
| FW-5193 | 2026-02-04 16:19:36 | /classes/hand-built-pottery/ | 2 | Signed up Monday and my card was charged but no confirmation email has come. Not in spam either. | CT-48459 | 244923ef | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 | 1536x730 |
| FW-5194 | 2026-02-05 09:15:14 | / | 1 | I use a keyboard and NVDA. Tab goes straight past Visit, Classes and Store and none of the menus open, so I can only get to the six top pages. | CT-30781 | 29c02212 | Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:147.0) Gecko/20100101 Firefox/147.0 | 1280x583 |
| FW-5195 | 2026-02-05 14:27:10 | /store/checkout/ | 1 | Does not work!!! |   | 53f78568 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 Edg/144.0.0.0 | 1536x738 |
| FW-5196 | 2026-02-05 15:30:33 | /store/ | 1 | Doesn't work. |   | 2845f48c | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Mobile Safari/537.36 | 360x668 |
| FW-5197 | 2026-02-06 10:38:05 | /store/checkout/ | 1 | Screen just sat there so I hit Place Order again. Now I have two orders and two charges on my card. | CT-31466 | 10139f51 | Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 | 1440x789 |
| FW-5198 | 2026-02-06 17:52:39 | /classes/register/ | 1 | I've typed my details three times on my Mac. The button never turns on. It's a 2014 MacBook if that matters. | CT-37238 | 3692c260 | Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.6.1 Safari/605.1.15 | 1440x764 |
| FW-5199 | 2026-02-06 19:30:59 | /store/kids/ | 5 | ordered the owl puzzle, came in two days |   | bd1e21a8 | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Mobile Safari/537.36 | 384x726 |
| FW-5200 | 2026-02-07 09:44:45 | /classes/wildflower-walks/ | 3 | Please bring back the monthly calendar view, the list is hard to plan from |   | 8a9a78d9 | Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15 | 1512x857 |
| FW-5201 | 2026-02-07 11:08:59 | /plan/maps/ | 1 | nothing there |   | b347d9c2 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 | 1920x945 |
| FW-5202 | 2026-02-07 13:36:51 | /visit/ | 2 | On my iPad the menu flashes open and then jumps to the page before I can choose anything |   | 35ba7e20 | Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15 | 1180x746 |
| FW-5203 | 2026-02-07 20:10:53 | /news/ | 2 | Frustrating |   | 34b120d7 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 | 1366x641 |
| FW-5204 | 2026-02-08 10:24:45 | /store/cart/ | 2 | Every time I tab to the next box it knocks the first number off my membership # |   | fbe2cdca | Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:147.0) Gecko/20100101 Firefox/147.0 | 1920x947 |
| FW-5205 | 2026-02-08 12:57:11 | /visit/ | 2 | This page says Cinder Basin closes at 4:30. The Cinder Basin page says 6. Which is it? |   | 160a6233 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Mobile/15E148 Safari/604.1 | 430x740 |
| FW-5206 | 2026-02-08 16:45:36 | /give/ | 2 | Meant to give \$50 once. It was set to Monthly and I didn't see that until the receipt. Please make it one time. | CT-25793 | 4946a449 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 | 1366x641 |
| FW-5207 | 2026-02-08 18:13:59 | /about/jobs/ | 3 |   |   | f3145ce3 | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Mobile Safari/537.36 | 360x668 |
| FW-5208 | 2026-02-09 09:02:47 | /store/apparel/ | 2 | Please get the green hoodie in a womens small, always sold out |   | b18a3574 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Mobile/15E148 Safari/604.1 | 393x660 |
| FW-5209 | 2026-02-09 21:41:07 | /membership/benefits/ | 2 | light brown on beige. why. My mother gave up and phoned instead |   | d58c2b02 | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Mobile/15E148 Safari/604.1 | 430x740 |
| FW-5210 | 2026-02-10 11:17:21 | /store/books/ | 2 | Two things. Gray type is very hard to see against the background, and the search box finds nothing if you put in the ISBN. | CT-38296 | e1a32670 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 | 1366x641 |
| FW-5211 | 2026-02-10 15:06:07 | /news/ | 4 | test - please ignore. BS |   | d1d01d94 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 Edg/144.0.0.0 | 1536x738 |
| FW-5212 | 2026-02-11 08:20:52 | /plan/trail-conditions/ | 4 | Very helpful, saved us a drive |   | 202a30fe | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Mobile Safari/537.36 | 384x726 |
| FW-5213 | 2026-02-11 12:49:29 | /classes/register/ | 1 | Cannot register for First Aid, button is grayed out no matter what I put in |   | a3a24227 | Mozilla/5.0 (iPhone; CPU iPhone OS 15\_8 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.6.6 Mobile/15E148 Safari/604.1 | 375x553 |
| FW-5214 | 2026-02-11 19:55:53 | /store/gift-cards/ | 1 | Grow your traffic 300%! First page of Google guaranteed, reply for free audit |   | 4981947a | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 | 1920x945 |
| FW-5215 | 2026-02-12 10:31:07 | /membership/renew/ | 1 | My wife's number works (she joined last year) and mine does not. Mine is 044086. | CT-35096 | b626def5 | Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 | 1440x789 |
| FW-5216 | 2026-02-12 11:34:41 | /classes/winter-birds/ | 1 | Says registration open until Thursday 5 pm. It's Thursday, 11:30 in the morning, and it says closed. | CT-46984 | 326fff8b | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 Edg/144.0.0.0 | 1536x738 |
| FW-5217 | 2026-02-12 17:26:02 | /visit/red-mesa/ | 3 |   |   | a410aded | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Mobile/15E148 Safari/604.1 | 402x682 |
| FW-5218 | 2026-02-13 09:50:56 | /plan/fees/ | 2 | Does the park take the senior pass? My card is the old paper one |   | 9a00b9b4 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 | 1920x945 |
| FW-5219 | 2026-02-13 18:07:34 | /classes/reading-the-rocks/ | 2 | What I need to bring is in tiny pale letters. Printed it and it was nearly invisible |   | ad39a2e6 | Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15 | 1440x790 |
| FW-5220 | 2026-02-14 08:42:08 | /store/cart/ | 1 | Won't ship to Fairbanks?? No shipping options were found |   | ed7bc69a | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Mobile Safari/537.36 | 360x668 |
| FW-5221 | 2026-02-14 10:05:39 | /plan/maps/ | 1 | We are in the parking lot trying to download the Walnut Rim map and the link is dead |   | f934d0bf | Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Mobile Safari/537.36 | 412x785 |

… (18 more rows in the original file)
