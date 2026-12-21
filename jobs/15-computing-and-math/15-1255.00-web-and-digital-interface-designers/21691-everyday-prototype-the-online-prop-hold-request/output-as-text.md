# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## hold\_request\_prototype.html

[Open the file](output/hold_request_prototype.html) · web page, 73 KB

```
Hold request prototype | Halloran & Wick 

 Skip to the page 
    Prototype.  Nothing is really sent or held. Pretend today is Tuesday, September 22, 2026.  Start over 

 This prototype needs JavaScript. Open it in Chrome.
```

## screens\_and\_data\_model.pdf

[Open the file](output/screens_and_data_model.pdf) · PDF, 49 KB

```
--- page 1 of 2 ---
Hold requests: how the screens connect
For Piotr. Matches hold_request_prototype.html. Numbers on the arrows match the checks below.
Header on every screen: Catalog, Pull list (count). Dead ends in the prototype, existing pages on the real site: Rental Terms, Visit, About, phone.
Catalog
Category, type, era
Search, item number
List of items
Free count, once
dates are set
2
Item
Specs, how it travels
Free, and due back
Quantity
First or second hold
3
Pull list
Lines, quantity, note
Hold type per line
Estimate
Anything flagged
4
Your details
Production, contact
Pickup or delivery
COI or card, tax
Live estimate
5
Review
First and second
holds, apart
Everything entered
“Not a booking”
6
We got it
Request number
What they asked for
What happens next
Dates (opens over the screen you are on)
One out date and one back date for the whole request. Save returns you to the same screen.
If the list now has a line that can't be filled, Details and Review send you to Pull list.
1
Behind the screens
Stockroom
Items and bookings.
Stays the record of what
is out, confirmed or held.
Website database
Last night's items and bookings, read only
Requests and their lines (new)
COI files (new)
Ebony's desk
Answers line by line, within one business day.
Keys the booking in Stockroom, then types
its number back onto the request line.
every night, one way
request, answer
request saved
booking keyed by hand. The site never writes to Stockroom.
What each step checks
1. Dates. Both on open days, back not before out, out at
least two business days away. Any change rechecks
every line.
2. To an item. No dates needed to look. CALL items can
be seen but not added.
3. Onto the list. Needs dates, and a quantity that can go in
as a first or second hold.
4. To details. At least one line, none flagged.
5. To review. Every required field. Card is off the list at
$2,500 or more.
6. Send. Recheck, save, freeze the money, email the client
a copy.
First hold, second hold or no
Free = QtyOwned − QtyShop − every OUT, CONF and H1
piece on a booking where DateOut ≤ date_due and
DateDue ≥ date_out.
First hold: qty is no more than free.
Second hold: the shortfall is no more than the H1 pieces,
and no H2 booking on that item touches the dates. The
whole line goes in as second.
No: anything else. Say how many they can have.
Money: line = qty × rate × (1 + ½ × extra weeks). Weeks =
days ÷ 7, rounded up, at least 1. Rental minimum $150
before delivery. Delivery $175 (A) or $225 (B) each way.
To settle before you build
1. Bookings that don't overlap each other. The rule
adds them up. SE-1042, Sept 25 to Oct 19: 3 are out
until Oct 9 and 4 go out Oct 19, so the site says 3 free.
Checked day by day, it's 6. The prototype follows the
rule as written.
2. Late returns. An OUT item past its due date counts as
free. I'd keep it tied up until it's checked in.
3. Two requests for the same pieces. Both show as first
holds until Ebony keys one. I'd show her any earlier
request still waiting.
4. “Accept part.” I've let Ebony give fewer pieces on a
line, as well as some lines and not others. Check that
with her.

--- page 2 of 2 ---
Hold requests: the data model
One request has one or more lines. Everything lives in the website's database unless it says Stockroom. Money is in whole cents. Until it's sent, the pull list stays in the browser.
Request
Field
Type
Required
Notes
Set by the site
request_no
text
Yes
W-1001 and up, unique
status
enum
Yes
See statuses
sent_at
timestamp Yes
stock_as_of
timestamp Yes
Which nightly copy it was checked against
Production and contact
production_title
text
Yes
production_type
enum
Yes
Film / TV, Commercial, Theater, Photo /
Print, Event, Student, Other
company
text
Yes
Can be a person
contact_name
text
Yes
contact_email
text
Yes
The copy goes here
contact_mobile
text
Yes
Any format
job_title
text
No
Dates and transport
date_out, date_due
date × 2
Yes
Open days only. 2 business days ahead
transport
enum
Yes
pickup, delivery
delivery_address
text
If delivery
delivery_zone
enum
If delivery
A, B, C
delivery_window
enum
If delivery
8–11, 11–2, 2–4
onsite_contact, onsite_phone text × 2
If delivery
Phone in any format
client_returns
yes/no
If delivery
Default no. Yes = charged one way
access_notes
text
No
Loading dock, access
Insurance and tax
insurance
enum
Yes
coi_now, coi_later, card (only if
replacement_total is under $2,500). No
card numbers
coi_file
file
If coi_now
tax_exempt
yes/no
Yes
student_nonprofit
yes/no
No
Blank = not answered
Money, frozen when sent
weeks
integer
Yes
Part weeks round up
minimum_added
money
Yes
0 unless rental is under $150
rental_total
money
Yes
Lines plus minimum_added
delivery_total
money
Unless zone C Pickup = 0. Zone C = blank, by quote
estimate_total
money
Yes
No tax or discount. Excludes zone C
delivery
replacement_total
money
Yes
Decides COI or card
Request line
Field
Type
Required
Notes
request_no, line_no text, integer Yes
Key. One line per item
item_no
text
Yes
Stockroom ItemNo
qty
integer
Yes
1 or more
hold_asked
enum
Yes
first, second. Set by the rule, whole line
note
text
No
Copied from Stockroom when sent, never updated
item_name
text
Yes
Stockroom Description
week_rate
money
Yes
Stockroom WeekRate
repl_value
money
Yes
Stockroom ReplValue
Worked out when sent
free_when_sent
integer
Yes
What the client was shown
line_total
money
Yes
First week plus extra weeks
Ebony's answer
status
enum
Yes
See statuses
qty_accepted
integer
If accepted Can be fewer than qty
hold_given
enum
If accepted first, second. Stock may have moved since
last night
booking_no
text
If accepted Stockroom BookingNo, typed by Ebony
reply_note
text
No
Shown to the client
Statuses
Starts as Ends as
Line
Waiting
Accepted, Accepted in part (fewer pieces than asked) or Declined
Request Sent
Worked out once no line is waiting. All accepted in full: Accepted. All
declined: Declined. Anything else: Accepted in part
Accepting a line needs a booking number. After that, Stockroom tracks the hold: confirmed,
released or expired.
From Stockroom, nightly, read only
Items: ItemNo, Category, Type, Description, Era, Finish, W_in, D_in, H_in, QtyOwned,
QtyShop, WeekRate, ReplValue, Practical, Cleared, Handling, Web. Skip Web = N.
Bookings: ItemNo, Qty, Status, DateOut, DateDue.
Never send to the browser: Client, Production, BookingNo, EnteredBy, Aisle, Notes.
Also new on the website
Per item: public_note (counter notes reworded; Vikram to check), era_from and era_to (Era is
free text, so it can't be filtered as it is).
Settings: zone prices, $150 minimum, $2,500 COI line, closed days, notice period.
```
