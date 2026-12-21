# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## data-model.pdf

[Open the file](output/data-model.pdf) · PDF, 382 KB

```
--- page 1 of 6 ---
Logical model
What the yard keeps track of, in the yard's own words. No types and no database yet.
Roseville Basin
B OAT W O R K S
Owner
Account number
Name
Mobile, email
Address
Ownership
From, to
Share
holds
Booking
Reference
Status, plan, confirmed
Held until
Figures she was planned on
Haul slot, launch slot
Estimate, deposit due
makes
Ownership code
Channel, expires
Used
proves with
Boat
Name, type, hulls
Length over everything
Beam, draft
Stated displacement
is held through
Boat number
CF, Coast Guard or foreign
Number
carries
Sling card
Weighed on
Weight, draft
Measured length, beam
Current for 36 months
was weighed on
comes in on
Estimate line
Label
Feet, rate, amount
is priced by
Deposit
Amount
Processor reference
Paid, refunded
is kept by
Lift plan check
Result, when
Note
is checked by
Move
From slot, to slot
When, why
is changed by
Message
Channel, text
Queued, sent
is told by
Call-back
Who, mobile, why
Promised by
can lead to
Use of a place
From, to
Haul, launch, wash, stay or closed
takes
Job
Name
Yard days by length band
Uses the yard or not
is the work of
Price list
In force
Rates by job and length band
Fee, deposit, multihull terms
prices
Staff member
Name, role
makes
makes
Shared resource
Kind: lift, crew, pad, bay
Name
is taken by
Lift
Rated capacity
Maximum beam
Well depth
is a
Crew
Certified from, to
is a
Wash pad
One
is a
Bay space
Half of an A, or a B or C
is a
Place
A3F, A3, B4, B3+B4, C1
Maximum length, beam
is the bay of
is made of
Closure
Days, reason
blocks
Tide height
Half hour
Height above MLLW
Yard rules
Revision
15%, 2 ft, 72 h, 5 days
Reading the lines. Two bars: exactly one. Bar and circle: none or one. Circle and fork: none, one or many. Bar and fork: one or many. Dashed: is a kind
of.
The box in orange is the one that matters most. Everything that can take only one boat at a time is a shared resource: each lift, each crew, the pad, each
half of an A bay, each B and C. One use of one of them is one row, with a start and an end. Two uses of the same thing may not overlap. Tide heights and
yard rules are looked up by date and time, so they have no line.
WEB-2217, haul-out booking, data model
Page 1 of 6

--- page 2 of 6 ---
Physical model: all 28 tables
PostgreSQL 16, as built by schema.sql. Keys only. The next four pages show every column.
Roseville Basin
B OAT W O R K S
customer
PK customer_id
ownership
PK FK vessel_id
PK FK customer_id
PK
owned_from
contact_code
PK contact_code_id
FK vessel_id
FK customer_id
booking
PK booking_id
FK vessel_id
FK customer_id
FK job_code
FK card_no
FK lift_id
FK haul_crew_id
FK launch_crew_id
FK place_code
FK price_list_id
message
PK message_id
FK booking_id
FK callback_id
FK customer_id
vessel
PK vessel_id
vessel_number
PK vessel_number_id
FK vessel_id
sling_card
PK card_no
FK vessel_id
callback
PK callback_id
FK booking_id
FK vessel_id
FK closed_by
resource
PK resource_id
lift
PK FK lift_id
FK
kind
crew
PK FK crew_id
FK
kind
place_part
PK FK place_code
PK FK resource_id
FK
kind
claim
PK claim_id
FK resource_id
FK booking_id
FK closure_id
closure
PK closure_id
FK lift_id
booking_move
PK booking_move_id
FK booking_id
FK moved_by
FK to_lift_id
FK to_place_code
FK from_lift_id
FK from_place_code
place
PK place_code
tide_height
PK
at
rule_set
PK revision
length_band
PK
band_id
job_days
PK FK job_code
PK FK band_id
rate
PK FK price_list_id
PK
item
PK FK job_code
PK FK band_id
job
PK job_code
price_list
PK price_list_id
booking_line
PK FK booking_id
PK
line_no
plan_review
PK plan_review_id
FK booking_id
FK reviewed_by
deposit
PK
deposit_id
FK U booking_id
staff
PK staff_id
Reading the lines. Two bars: exactly one. Bar and circle: none or one. Circle and fork: none, one or many. Bar and fork: one or many. Where one table
points to another more than once, one line is drawn.
WEB-2217, haul-out booking, data model
Page 2 of 6

--- page 3 of 6 ---
Physical model, 1 of 4: people and boats, jobs and prices
PK primary key, FK foreign key, U unique. A column may be empty only where it says null.
Roseville Basin
B OAT W O R K S
customer
PK customer_id bigint
U
account_no
text, null
full_name
text
mobile
text, null
email
citext, null
address
text, null
created_at
timestamptz
ownership
PK FK vessel_id
bigint
PK FK customer_id bigint
PK
owned_from date
owned_to
date, null
share_pct
numeric(5,2), null
contact_code
PK contact_code_id bigint
FK vessel_id
bigint
FK customer_id
bigint
channel
text
code_hash
text
sent_at
timestamptz
expires_at
timestamptz
tries
smallint
used_at
timestamptz, null
booking  on another page
PK
booking_id
bigint
vessel
PK vessel_id
bigint
U
register_no
integer, null
name
text
vessel_type
text, null
hulls
smallint
loa_ft
numeric(6,3)
beam_ft
numeric(6,3)
draft_ft
numeric(6,3)
stated_displ_lb integer, null
sling_note
text, null
vessel_number
PK vessel_number_id bigint
FK vessel_id
bigint
kind
text
country
char(2)
number
text
number_key
text, computed
retired_on
date, null
sling_card
PK card_no
text
FK vessel_id
bigint
weighed_on
date
weight_lb
integer
draft_ft
numeric(6,3)
loa_ft
numeric(6,3)
beam_ft
numeric(6,3)
marks
text, null
current_until date, computed
length_band
PK band_id smallint
U
label
text
feet
int4range
job_days
PK FK job_code
text
PK FK band_id
smallint
yard_days smallint
rate
PK FK price_list_id smallint
PK
item
text
PK FK job_code
text
PK FK band_id
smallint
usd_per_ft
numeric(8,2)
job
PK job_code
text
name
text
uses_yard
boolean
fixed_minutes smallint, null
booking  on another page
PK
booking_id
bigint
price_list
PK price_list_id
smallint
in_force
daterange
fee_pct
numeric(5,3)
deposit_pct
numeric(5,2)
deposit_step_usd numeric(8,2)
multihull_factor
numeric(4,2)
vessel_number is a table of its own because Norrsken has no number and some boats change theirs. ownership has one row per owner per spell, so
Duet is one boat with two owners and Persistence keeps her sling card when she is sold. price_list is dated, so an old booking keeps the rates it was
quoted.
WEB-2217, haul-out booking, data model
Page 3 of 6

--- page 4 of 6 ---
Physical model, 2 of 4: the yard and its time
Where a double booking is stopped.
Roseville Basin
B OAT W O R K S
resource
PK resource_id smallint
kind
text
U
name
text
lift
PK FK lift_id
smallint
FK
kind
text
capacity_lb
integer
max_beam_ft numeric(6,3)
well_depth_ft numeric(5,2)
in_service
smallint, null
crew
PK FK crew_id
smallint
FK
kind
text
certified_from date
certified_to
date, null
place_part
PK FK place_code text
PK FK resource_id smallint
FK
kind
text
claim
PK claim_id
bigint
FK resource_id smallint
during
tstzrange
use
text
FK booking_id
bigint, null
FK closure_id
integer, null
closure
PK closure_id integer
FK lift_id
smallint, null
days
daterange
reason
text
booking  on another page
PK
booking_id
bigint
place
PK place_code
text
class
text
U
fill_order
smallint
max_loa_ft
numeric(6,3)
max_beam_ft numeric(6,3)
note
text, null
tide_height
PK at
timestamptz
height_ft numeric(5,2)
rule_set
PK revision
smallint
U
in_force_from
date
weight_factor
numeric(4,2)
water_margin_ft
numeric(4,2)
pad_minutes
smallint
launch_window_days smallint
hold_hours
smallint
online_lead_days
smallint
last_haul_day
date
How it works
claim carries one exclusion constraint, one_boat_one_place: the same resource_id cannot have two time ranges that overlap. PostgreSQL checks it for
every session at once, so the second of two people on two phones gets an error, not a slot. Triggers write the claims from the booking row, and nobody
can write to claim by hand. Yard closures and lifts out of service are claims too, so nothing can be booked across them.
Southern Reach, YL-25548, from the export. One booking, seven claims:
Resource
Use
From
To
The 35
Haul
Tue Mar 10, 12:30
Tue Mar 10, 13:30
Crew 1
Haul
Tue Mar 10, 12:30
Tue Mar 10, 13:30
A4F
Stay
Tue Mar 10, 12:30
Fri Mar 13, 09:00
A4R
Stay
Tue Mar 10, 12:30
Fri Mar 13, 09:00
Wash pad
Wash
Tue Mar 10, 13:30
Tue Mar 10, 15:30
The 35
Launch
Fri Mar 13, 08:00
Fri Mar 13, 09:00
Crew 1
Launch
Fri Mar 13, 08:00
Fri Mar 13, 09:00
Holds. A hold claims the same things. Adding a booking or a move first releases every hold past its 72 hours, in the same transaction. Nothing waits for
the 02:00 batch.
Time. The server runs on UTC and every moment is stored exactly, then shown in San Diego time. TideDesk prints standard time all year, so its rows load
through tidedesk_time(). Read as clock time, the table is an hour out from March 8.
WEB-2217, haul-out booking, data model
Page 4 of 6

--- page 5 of 6 ---
Physical model, 3 of 4: the booking
The figures and the prices she was planned on are frozen on the booking.
Roseville Basin
B OAT W O R K S
booking
PK booking_id
bigint
U
ref
text
FK vessel_id
bigint
FK customer_id
bigint
FK job_code
text
source
text
status
text
plan
text
confirmed
boolean, computed
entered_at
timestamptz
hold_until
timestamptz
loa_ft
numeric(6,3)
beam_ft
numeric(6,3)
draft_ft
numeric(6,3)
lifting_lb
integer
weight_from
text
FK card_no
text, null
stated_displ_lb
integer, null
changed_since
text, null
billed_ft
smallint, computed
FK lift_id
smallint
haul_during
tstzrange
FK haul_crew_id
smallint, null
launch_during
tstzrange, null
FK launch_crew_id
smallint, null
FK place_code
text, null
FK price_list_id
smallint
subtotal_usd
numeric(10,2)
fee_usd
numeric(10,2)
total_usd
numeric(10,2), computed
deposit_due_usd numeric(10,2)
owner_note
text, null
refused_why
text, null
refused_next
text, null
booking_line
PK FK booking_id
bigint
PK
line_no
smallint
label
text
feet
smallint
usd_per_ft
numeric(9,3)
amount_usd numeric(10,2)
deposit
PK
deposit_id
bigint
FK U booking_id
bigint
amount_usd
numeric(10,2)
U
processor_ref text
paid_at
timestamptz
refunded_at
timestamptz, null
refund_ref
text, null
vessel  on another page
PK
vessel_id
bigint
customer  on another page
PK
customer_id
bigint
lift  on another page
PK FK
lift_id smallint
crew  on another page
PK FK
crew_id
smallint
place  on another page
PK
place_code
text
job  on another page
PK
job_code
text
price_list  on another page
PK
price_list_id
smallint
sling_card   on another page
PK
card_no
text
confirmed is worked out, never typed: deposit in and lift plan good (rule 8.3). deposit has no column for a card number, expiration or security code. The
database also refuses a booking that is over a lift's capacity or beam, short of water at any half hour, outside lift hours, or launching outside the five
days.
WEB-2217, haul-out booking, data model
Page 5 of 6

--- page 6 of 6 ---
Physical model, 4 of 4: what happens to a booking
Who did what, when and why.
Roseville Basin
B OAT W O R K S
booking_move
PK booking_move_id bigint
FK booking_id
bigint
FK moved_by
smallint
moved_at
timestamptz
reason
text
FK to_lift_id
smallint
to_haul
tstzrange
to_launch
tstzrange, null
FK to_place_code
text, null
FK from_lift_id
smallint, null
from_haul
tstzrange, null
from_launch
tstzrange, null
FK from_place_code
text, null
plan_review
PK plan_review_id bigint
FK booking_id
bigint
FK reviewed_by
smallint
reviewed_at
timestamptz
result
text
note
text, null
callback
PK callback_id
bigint
U
ref
text
FK booking_id
bigint, null
FK vessel_id
bigint, null
caller_name
text
mobile
text
boat_name
text, null
figures
text, null
reason
text
note
text, null
asked_at
timestamptz
promised_by timestamptz
closed_at
timestamptz, null
FK closed_by
smallint, null
message
PK message_id bigint
FK booking_id
bigint, null
FK callback_id
bigint, null
FK customer_id bigint, null
channel
text
body
text
queued_at
timestamptz
sent_at
timestamptz, null
staff
PK staff_id
smallint
U
initials
text
full_name text
role
text
booking  on another page
PK
booking_id
bigint
customer  on another page
PK
customer_id
bigint
vessel  on another page
PK
vessel_id
bigint
lift  on another page
PK FK
lift_id smallint
place  on another page
PK
place_code
text
booking_move is the move: adding the row moves the boat, and it cannot be added without a name and a reason (rule 8.4). Moves and plan checks
cannot be edited afterwards. callback holds the owners we could not book, with the time we promised to ring. message is what the owner was told. The
app server sends it.
WEB-2217, haul-out booking, data model
Page 6 of 6
```

## decisions.pdf

[Open the file](output/decisions.pdf) · PDF, 107 KB

```
--- page 1 of 2 ---
Online haul-out booking: decisions
Work order WEB-2217. For Douglas Oliver. February 2026.
Roseville Basin
B OAT W O R K S
The eight acceptance vessels
Clock at Monday, February 23, 2026, 8:00 am. Each boat is run by herself against the February 20 export. This is the first slot
offered. Times are San Diego clock time. Estimates include the 8.5% fee. Hours in the launch column are for the desk: the owner
sees the day only.
Boat
Haul
Lift
Bay
Planned launch Estimate
Deposit
What the owner is told at the end
AV-1
Windward
Ember
Wed Mar 4,
12:30 to 1:30 pm
2, the 35
A4
Tue Mar 10, 9:30
to 10:30 am
$3,948.04
$1,000
Confirmed once the deposit is in. Haul
time is firm. Launch day is planned,
not promised.
AV-2
Persistence
Mon Mar 9,
12:30 to 1:30 pm
1, the 75
B5
Mon Mar 16,
9:30 to 10:30 am
$3,425.35
$900
Held, not confirmed. Her card ran out
in June 2024, so the lift desk checks the
plan. Answer by 3:30 pm Tue Feb 24.
Parts are extra.
AV-3
Meridian Lady
Mon Mar 9,
12:30 to 2:00 pm
1, the 75
B5
Tue Mar 17, 9:00
to 10:30 am
$5,585.04
$1,400
Held, not confirmed. We have never
lifted her, so the desk checks the plan.
Same answer time.
AV-4
Two Sisters
None
None
None
None
None
None
We cannot lift her. She is 24 ft 6 in
wide and our widest lift takes 22 ft.
Find a yard whose lift takes her beam,
and ask for that figure first. Nothing
booked, nothing to pay.
AV-5
Duet
Mon Mar 16,
9:30 to 10:30 am
1, the 75
B3+B4
Fri Mar 20, 8:30
to 9:30 am
$6,644.27
$1,700
Held, not confirmed. Never weighed,
so the desk checks the plan. Same
answer time. One booking, and both
owners are told.
AV-6
Red Shift
Wed Mar 18,
9:00 to 10:30 am
1, the 75
B3
Sat Mar 28, 7:00
to 8:30 am
$5,103.57
$1,300
Held, not confirmed. The new keel
came after we weighed her, so the
desk checks the plan. Same answer
time.
AV-7
Bait Money
Mon Mar 16,
9:30 to 10:30 am
2, the 35
A3R
Thu Mar 19, 8:00
to 9:00 am
$1,859.15
$500
Confirmed once the deposit is in. Haul
time is firm. Launch day is planned,
not promised.
AV-8
Norrsken
Mon Apr 6, 7:00
to 9:00 am
1, the 75
Stays in
slings
Back in by 9:00
am, same slot
$713.93
$200
Held, not confirmed. We have never
lifted her, so the desk checks the plan.
Same answer time.
Where these may not be what you expect
Old holds are gone. Ten holds in YardLog had passed 72 hours. Every first slot above except for Norrsken needs one or more
of them to be free. If the desk still means to honor any of the ten, say so before Tuesday, because the answer moves.
The tide table is in standard time. TideDesk prints "LST" all year. From Sunday, March 8 the yard clock is an hour ahead of it,
and I have corrected for that. Read as clock time, it would put Persistence on the 35 without enough water, and it would hide
every slot for Red Shift before April 14. Anyone reading the printout at the desk must add the hour too.
One crew until April 6. Only one lift can work at a time, so many open-looking slots are not open. Norrsken gets 7:00 am on
April 6 because Crew 2 starts that day. The 35 is short of water for her then, so she goes on the 75.
Our measurements beat the owner's. Windward Ember is 40 ft 2 in with her pulpit, so she is billed at 41 ft, not 38. Bait
Money is billed at 23 ft, not 22. The site says so before it shows a price.
Displacement, not tons. Meridian Lady is 66,000 lb plus 15 percent, 75,900 lb. That is over the 35. Her 26 gross tons are not
used.
Red Shift's card weight is from before the new keel. Her draft is planned at 11 ft 6 in. She is planned at 30,400 lb, and the
desk is told to check that weight before confirming her.

--- page 2 of 2 ---
What each of you asked for, and what I decided
Point
Decision
Why
A confirmed
time, or a
person first?
Kai, Gabriel
The site confirms a haul by itself only when all of this is
true: the sling card is current on the haul day, the
owner on our books says nothing has changed, the
draft is no deeper than the card, and the deposit is in.
For every other boat the slot is locked, and Svetlana or
Gabriel answers by 3:30 pm the next working day.
Gabriel said he would pick a boat with a current card
and no changes without looking. 88 of the 195 boats on
the register have a current card. The 2022 ketch is what
can happen with the rest. A new owner cannot vouch
for what was done before the sale, so that goes to the
desk too.
What the
number on the
bow brings up
Kai
It brings up the boat: name, type, size, card. It does not
bring up the person. Name, phone, address and last
job open after a code sent to the mobile or email we
already hold. Then there is nothing to type.
Kai's own point: the number is painted on the bow.
Anyone on the dock could read it and get a home
address. 32 boats have an owner with no contact on file.
Those owners and new owners type a name and mobile
once.
Price before we
ask who they
are
Kai
Yes. The full price shows as soon as we have her length,
before any name.
Price depends on length, hulls and job, not on who
owns her.
When the 8.5%
fee appears
Thomas
In the first price and every price after it, with its own
line underneath. It is never added at the end.
California law (SB 478, in force since July 2024) says an
advertised price must include every mandatory charge
except government taxes. This fee is ours. In January
three owners were surprised by it on the invoice and we
credited part back.
Card number on
the form
Thomas
No. We turn on the processor's hosted page. We keep
its reference and nothing else. For extras, we send a
second payment link.
Card industry rules (PCI DSS) forbid keeping the security
code once a payment is authorized, even encrypted.
Keeping the rest would put our site, database and desk
in scope for card audits.
No deposit, no
confirmed haul
Thomas
Stands. But the deposit alone does not confirm her.
The lift plan has to be good as well. If we refuse her, the
deposit goes back in full.
Rule 8.3 asks for both. We cannot keep money for a lift
we will not do.
The launch time
Gabriel
The owner sees a planned launch day marked
"planned, not promised", and no hour. The desk sees
the hour, and gives it to the owner when the work is
done. The haul time is firm.
Three owners in January took the launch time as fixed.
Without an hour there is nothing to fly a crew in for. The
day still says roughly when.
Old holds
Svetlana, Hassan
A hold lapses 72 hours after it was entered, to the
minute, with nobody clearing it. Svetlana gets a list of
lapsed holds to ring when she likes. The 02:00 batch is
not used for this.
Rule 8.2. Ten of the 12 holds in the export had lapsed by
Monday 8:00. Left in, they would push Windward Ember
from March 4 to March 24. Nothing can be scheduled in
the database, so each new booking releases lapsed
holds first.
One slot, two
phones
Svetlana, Gabriel
The database refuses the second one. Phone bookings
go in through the same owner pages while the caller is
on the line. Nobody promises a slot that is not entered.
Three double promises in January. It only works if every
booking goes through it, Gabriel's too.
Accessibility
against the
brand sheet
Hassan, Kai
Accessibility wins. Button text is navy on Harbor
Orange, not white. Hints are navy, not Gull. The orange,
the logo and one main button to a screen stay.
We agreed to WCAG 2.2 AA in writing, which needs 4.5
to 1. White on our orange is 2.7 and Gull on white is 2.5.
Navy on orange is 5.0. Kai's brand sheet needs
changing.
Three minutes
on a phone
Kai
The target for a boat with a current card: number,
"nothing changed", job, time, code, deposit. For a boat
we have not weighed we still ask beam, displacement,
length and draft.
Those four decide whether we can lift her at all. An
owner who cannot find her displacement asks for a call
instead of giving up. I have not timed it with real
owners. The six will tell us.
Smaller calls I made
A promised answer time. "3:30 pm the next working day" is mine. Svetlana and Gabriel have to be able to keep it.
One job to a haul online. An owner who wants two says so in the note, and the desk works it out.
Either co-owner can book. There is one booking, and every owner on the record is told.
DEP in YardLog counts as confirmed. The desk made those bookings, so I took the lift plan as checked.
Owners cannot move a booking themselves. They ask for a call. Rule 8.4 gives moves to the desk, with who, when and why.
```

## haulout-prototype.html

[Open the file](output/haulout-prototype.html) · web page, 184 KB

```
Book a haul-out. Roseville Basin Boat Works 

  Prototype. Mon Feb 23, 2026, 8:00 am  Owner  Lift desk  Acceptance  Reset 

  This prototype needs JavaScript. Open it in Chrome or Edge.
```

## schema.sql

[Open the file](output/schema.sql) · SQL code, 40 KB

```
-- =====================================================================
-- Roseville Basin Boat Works. Online haul-out booking, work order WEB-2217
-- Physical model for PostgreSQL 16. Run it on an empty database:
--     psql -v ON_ERROR_STOP=1 -f schema.sql
--
-- Extensions used: btree_gist, citext, pg_trgm, pgcrypto (all on the
-- allowed list). Nothing here needs a scheduler.
--
-- HOW TWO BOATS IN ONE PLACE IS MADE IMPOSSIBLE
--   Everything that can hold only one boat at a time (each lift, each crew,
--   the wash pad, each half of an A bay, each B and C bay) is one row in
--   resource. Every use of it is one row in claim, with a time range.
--   claim carries one exclusion constraint: the same resource cannot have
--   two ranges that overlap. PostgreSQL enforces it across all sessions,
--   so two people on two phones cannot both get the slot.
--   The claims are written by triggers from the booking row. No program can
--   add a booking and forget to claim what it uses.
--
-- TIME
--   The server clock is UTC. Every moment is timestamptz. The yard's day and
--   hour are read in America/Los_Angeles. TideDesk prints local STANDARD
--   time all year: load its rows through tidedesk_time(), which fixes the
--   offset at 8 hours. Reading the table as clock time is an hour wrong
--   from March 8, 2026.
--
-- CARDS
--   There is no column for a card number, expiration or security code.
--   Do not add one. deposit.processor_ref is all we keep.
-- =====================================================================
BEGIN;

CREATE EXTENSION IF NOT EXISTS btree_gist;
CREATE EXTENSION IF NOT EXISTS citext;
CREATE EXTENSION IF NOT EXISTS pg_trgm;
CREATE EXTENSION IF NOT EXISTS pgcrypto;

-- ---------------------------------------------------------------------
-- 1. People and boats
-- ---------------------------------------------------------------------
CREATE TABLE staff (
  staff_id   smallint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  initials   text NOT NULL UNIQUE,
  full_name  text NOT NULL,
  role       text NOT NULL CHECK (role IN ('lift desk', 'superintendent', 'website'))
);

CREATE TABLE customer (
  customer_id  bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  account_no   text UNIQUE,                       -- C11962 and so on; null until the office opens one
  full_name    text NOT NULL,
  mobile       text,
  email        citext,
  address      text,
  created_at   timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE vessel (
  vessel_id        bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  register_no      integer UNIQUE,                -- vessel_no in the YardLog register
  name             text NOT NULL,
  vessel_type      text,
  hulls            smallint NOT NULL DEFAULT 1 CHECK (hulls BETWEEN 1 AND 3),
  loa_ft           numeric(6,3) NOT NULL CHECK (loa_ft > 0),     -- over everything
  beam_ft          numeric(6,3) NOT NULL CHECK (beam_ft > 0),
  draft_ft         numeric(6,3) NOT NULL CHECK (draft_ft > 0),
  stated_displ_lb  integer CHECK (stated_displ_lb > 0),          -- owner's figure, before the 15 percent
  sling_note       text
);
CREATE INDEX vessel_name_trgm ON vessel USING gin (name gin_trgm_ops);

CREATE TABLE vessel_number (                      -- CF, Coast Guard or foreign number. A boat may have none.
  vessel_number_id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  vessel_id   bigint NOT NULL REFERENCES vessel,
  kind        text NOT NULL CHECK (kind IN ('CF', 'USCG', 'foreign')),
  country     char(2) NOT NULL DEFAULT 'US',
  number      text NOT NULL,
  number_key  text GENERATED ALWAYS AS (upper(regexp_replace(number, '[^A-Za-z0-9]', '', 'g'))) STORED,
  retired_on  date
);
CREATE UNIQUE INDEX vessel_number_live ON vessel_number (country, number_key) WHERE retired_on IS NULL;
CREATE INDEX vessel_number_vessel ON vessel_number (vessel_id);

CREATE TABLE ownership (                          -- one row per owner per spell, so partners and past owners both fit
  vessel_id    bigint NOT NULL REFERENCES vessel,
  customer_id  bigint NOT NULL REFERENCES customer,
  owned_from   date NOT NULL,
  owned_to     date,
  share_pct    numeric(5,2) CHECK (share_pct > 0 AND share_pct <= 100),
  PRIMARY KEY (vessel_id, customer_id, owned_from),
  CHECK (owned_to IS NULL OR owned_to >= owned_from)
);
CREATE INDEX ownership_customer ON ownership (customer_id);

CREATE TABLE sling_card (                         -- belongs to the boat, not the owner
  card_no        text PRIMARY KEY,
  vessel_id      bigint NOT NULL REFERENCES vessel,
  weighed_on     date NOT NULL,
  weight_lb      integer NOT NULL CHECK (weight_lb > 0),
  draft_ft       numeric(6,3) NOT NULL CHECK (draft_ft > 0),
  loa_ft         numeric(6,3) NOT NULL CHECK (loa_ft > 0),
  beam_ft        numeric(6,3) NOT NULL CHECK (beam_ft > 0),
  marks          text,
  current_until  date GENERATED ALWAYS AS ((weighed_on + interval '36 months')::date) STORED,  -- not current on this day or after
  UNIQUE (vessel_id, card_no)
);

CREATE TABLE contact_code (                       -- proves the caller is the owner before we show a name or phone
  contact_code_id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  vessel_id    bigint NOT NULL REFERENCES vessel,
  customer_id  bigint NOT NULL REFERENCES customer,
  channel      text NOT NULL CHECK (channel IN ('mobile', 'email')),
  code_hash    text NOT NULL,                     -- crypt(code, gen_salt('bf'))
  sent_at      timestamptz NOT NULL DEFAULT now(),
  expires_at   timestamptz NOT NULL DEFAULT now() + interval '10 minutes',
  tries        smallint NOT NULL DEFAULT 0 CHECK (tries BETWEEN 0 AND 5),
  used_at      timestamptz
);
CREATE INDEX contact_code_customer ON contact_code (customer_id, sent_at);
CREATE INDEX contact_code_vessel ON contact_code (vessel_id);

-- ---------------------------------------------------------------------
-- 2. The yard
-- ---------------------------------------------------------------------
CREATE TABLE resource (                           -- anything that takes one boat at a time
  resource_id  smallint PRIMARY KEY,
  kind         text NOT NULL CHECK (kind IN ('lift', 'crew', 'pad', 'bay')),
  name         text NOT NULL UNIQUE,
  UNIQUE (resource_id, kind)
);

CREATE TABLE lift (
  lift_id        smallint PRIMARY KEY,
  kind           text NOT NULL DEFAULT 'lift' CHECK (kind = 'lift'),
  capacity_lb    integer NOT NULL CHECK (capacity_lb > 0),
  max_beam_ft    numeric(6,3) NOT NULL,
  well_depth_ft  numeric(5,2) NOT NULL,           -- at MLLW
  in_service     smallint,
  FOREIGN KEY (lift_id, kind) REFERENCES resource (resource_id, kind)
);

CREATE TABLE crew (
  crew_id         smallint PRIMARY KEY,
  kind            text NOT NULL DEFAULT 'crew' CHECK (kind = 'crew'),
  certified_from  date NOT NULL,
  certified_to    date,
  FOREIGN KEY (crew_id, kind) REFERENCES resource (resource_id, kind)
);

CREATE TABLE place (                              -- what the desk calls a bay: A3F, A3, B4, B3+B4, C1
  place_code   text PRIMARY KEY,
  class        text NOT NULL CHECK (class IN ('half', 'A', 'B', 'B pair', 'C')),
  fill_order   smallint NOT NULL UNIQUE,          -- smallest first, lowest number first
  max_loa_ft   numeric(6,3) NOT NULL,
  max_beam_ft  numeric(6,3) NOT NULL,
  note         text
);

CREATE TABLE place_part (                         -- A3 is A3F and A3R; B3+B4 is B3 and B4
  place_code   text NOT NULL REFERENCES place,
  resource_id  smallint NOT NULL,
  kind         text NOT NULL DEFAULT 'bay' CHECK (kind = 'bay'),
  PRIMARY KEY (place_code, resource_id),
  FOREIGN KEY (resource_id, kind) REFERENCES resource (resource_id, kind)
);

CREATE TABLE closure (                            -- lift_id null means the whole yard is closed
  closure_id  integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  lift_id     smallint REFERENCES lift,
  days        daterange NOT NULL CHECK (NOT isempty(days) AND NOT lower_inf(days) AND NOT upper_inf(days)),
  reason      text NOT NULL
);

CREATE TABLE tide_height (
  at         timestamptz PRIMARY KEY CHECK (extract(epoch FROM at)::bigint % 1800 = 0),
  height_ft  numeric(5,2) NOT NULL                -- above MLLW
);

CREATE TABLE rule_set (                           -- the numbers in Lift and Yard Rules
  revision           smallint PRIMARY KEY,
  in_force_from      date NOT NULL UNIQUE,
  weight_factor      numeric(4,2) NOT NULL,       -- 1.2
  water_margin_ft    numeric(4,2) NOT NULL,       -- 3.1
  pad_minutes        smallint NOT NULL,           -- 5.1
  launch_window_days smallint NOT NULL,           -- 7.3
  hold_hours         smallint NOT NULL,           -- 8.2
  online_lead_days   smallint NOT NULL,           -- 9.2
  last_haul_day      date NOT NULL                -- 9.1
);

-- ---------------------------------------------------------------------
-- 3. Jobs and prices
-- ---------------------------------------------------------------------
CREATE TABLE length_band (
  band_id  smallint PRIMARY KEY,
  label    text NOT NULL UNIQUE,
  feet     int4range NOT NULL,                    -- whole feet, rounded up
  EXCLUDE USING gist (feet WITH &&)
);

CREATE TABLE job (
  job_code       text PRIMARY KEY,
  name           text NOT NULL,
  uses_yard      boolean NOT NULL,                -- pad, bay and a later launch; false for the short haul
  fixed_minutes  smallint                         -- short haul: 120 whatever her length
);

CREATE TABLE job_days (
  job_code   text NOT NULL REFERENCES job,
  band_id    smallint NOT NULL REFERENCES length_band,
  yard_days  smallint NOT NULL CHECK (yard_days > 0),
  PRIMARY KEY (job_code, band_id)
);

CREATE TABLE price_list (
  price_list_id     smallint PRIMARY KEY,
  in_force          daterange NOT NULL,
  fee_pct           numeric(5,3) NOT NULL,        -- environmental and stormwater fee
  deposit_pct       numeric(5,2) NOT NULL,
  deposit_step_usd  numeric(8,2) NOT NULL,
  multihull_factor  numeric(4,2) NOT NULL,
  EXCLUDE USING gist (in_force WITH &&)
);

CREATE TABLE rate (                               -- item: the haul, wash and launch, or the labor for one job
  price_list_id  smallint NOT NULL REFERENCES price_list,
  item           text NOT NULL CHECK (item IN ('haul', 'labor')),
  job_code       text NOT NULL REFERENCES job,
  band_id        smallint NOT NULL REFERENCES length_band,
  usd_per_ft     numeric(8,2) NOT NULL CHECK (usd_per_ft > 0),
  PRIMARY KEY (price_list_id, item, job_code, band_id)
);

-- ---------------------------------------------------------------------
-- 4. Bookings
-- ---------------------------------------------------------------------
CREATE FUNCTION new_ref(prefix text) RETURNS text LANGUAGE sql VOLATILE AS $$
  SELECT prefix || '-' || string_agg(substr('ACDEFHJKMNPRTUVWXY34679', 1 + get_byte(b, i) % 23, 1), '')
  FROM (SELECT gen_random_bytes(5) AS b) x, generate_series(0, 4) AS i $$;

CREATE TABLE booking (
  booking_id        bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  ref               text NOT NULL UNIQUE DEFAULT new_ref('HO'),
  vessel_id         bigint NOT NULL REFERENCES vessel,
  customer_id       bigint NOT NULL REFERENCES customer,
  job_code          text NOT NULL REFERENCES job,
  source            text NOT NULL CHECK (source IN ('online', 'desk', 'yardlog')),
  status            text NOT NULL DEFAULT 'hold'
                    CHECK (status IN ('hold', 'deposit in', 'in yard', 'done', 'cancelled', 'refused', 'lapsed')),
  plan              text NOT NULL DEFAULT 'to check' CHECK (plan IN ('to check', 'good')),
  confirmed         boolean GENERATED ALWAYS AS (plan = 'good' AND status IN ('deposit in', 'in yard', 'done')) STORED,  -- 8.3
  entered_at        timestamptz NOT NULL DEFAULT now(),
  hold_until        timestamptz NOT NULL DEFAULT 'infinity',   -- set by trigger: entered_at plus 72 hours
  -- the figures the plan was made on, frozen here
  loa_ft            numeric(6,3) NOT NULL CHECK (loa_ft > 0),
  beam_ft           numeric(6,3) NOT NULL CHECK (beam_ft > 0),
  draft_ft          numeric(6,3) NOT NULL CHECK (draft_ft > 0),
  lifting_lb        integer NOT NULL CHECK (lifting_lb > 0),
  weight_from       text NOT NULL CHECK (weight_from IN ('card', 'stated', 'yardlog')),
  card_no           text,
  stated_displ_lb   integer,
  changed_since     text,                         -- what the owner says has changed since the card
  billed_ft         smallint GENERATED ALWAYS AS (ceil(loa_ft)::smallint) STORED,
  -- the slot
  lift_id           smallint NOT NULL REFERENCES lift,
  haul_during       tstzrange NOT NULL,
  haul_crew_id      smallint REFERENCES crew,     -- leave empty: the first free crew is put in
  launch_during     tstzrange,                    -- null for a short haul
  launch_crew_id    smallint REFERENCES crew,
  place_code        text REFERENCES place,        -- null for a short haul
  -- money, frozen at the price list of the day
  price_list_id     smallint NOT NULL REFERENCES price_list,
  subtotal_usd      numeric(10,2) NOT NULL,
  fee_usd           numeric(10,2) NOT NULL,
  total_usd         numeric(10,2) GENERATED ALWAYS AS (subtotal_usd + fee_usd) STORED,
  deposit_due_usd   numeric(10,2) NOT NULL,
  owner_note        text,
  refused_why       text,
  refused_next      text,
  FOREIGN KEY (vessel_id, card_no) REFERENCES sling_card (vessel_id, card_no),
  CHECK (weight_from <> 'card' OR card_no IS NOT NULL),
  CHECK (weight_from <> 'stated' OR stated_displ_lb IS NOT NULL),
  CHECK (status <> 'refused' OR (refused_why IS NOT NULL AND refused_next IS NOT NULL)),
  CHECK (NOT isempty(haul_during) AND lower_inc(haul_during) AND NOT upper_inc(haul_during)),
  CHECK (launch_during IS NULL OR (NOT isempty(launch_during) AND lower_inc(launch_during) AND NOT upper_inc(launch_during)
         AND lower(launch_during) >= upper(haul_during))),
  CHECK ((launch_during IS NULL) = (place_code IS NULL)),
  CONSTRAINT one_boat_one_stay EXCLUDE USING gist (
    vessel_id WITH =,
    tstzrange(lower(haul_during), coalesce(upper(launch_during), upper(haul_during)), '[)') WITH &&
  ) WHERE (status IN ('hold', 'deposit in', 'in yard', 'done'))
);
CREATE INDEX booking_vessel ON booking (vessel_id);
CREATE INDEX booking_customer ON booking (customer_id);
CREATE INDEX booking_open_holds ON booking (hold_until) WHERE status = 'hold';
CREATE INDEX booking_haul_start ON booking (lower(haul_during));

CREATE TABLE booking_line (                       -- the estimate, line by line
  booking_id  bigint NOT NULL REFERENCES booking,
  line_no     smallint NOT NULL,
  label       text NOT NULL,
  feet        smallint NOT NULL,
  usd_per_ft  numeric(9,3) NOT NULL,              -- after the multihull factor
  amount_usd  numeric(10,2) NOT NULL,
  PRIMARY KEY (booking_id, line_no)
);

CREATE TABLE booking_move (                       -- 8.4: who, when and why. Adding a row here IS the move.
  booking_move_id  bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  booking_id       bigint NOT NULL REFERENCES booking,
  moved_by         smallint NOT NULL REFERENCES staff (staff_id),
  moved_at         timestamptz NOT NULL DEFAULT now(),
  reason           text NOT NULL CHECK (btrim(reason) <> ''),
  to_lift_id       smallint NOT NULL REFERENCES lift (lift_id),
  to_haul          tstzrange NOT NULL,
  to_launch        tstzrange,
  to_place_code    text REFERENCES place (place_code),
  from_lift_id     smallint REFERENCES lift (lift_id),    -- the from columns are filled in by trigger
  from_haul        tstzrange,
  from_launch      tstzrange,
  from_place_code  text REFERENCES place (place_code)
);
CREATE INDEX booking_move_booking ON booking_move (booking_id);

CREATE TABLE plan_review (                        -- who said the lift plan is good, or not
  plan_review_id  bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  booking_id      bigint NOT NULL REFERENCES booking,
  reviewed_by     smallint NOT NULL REFERENCES staff (staff_id),   -- WEB when the current-card rule passed it
  reviewed_at     timestamptz NOT NULL DEFAULT now(),
  result          text NOT NULL CHECK (result IN ('good', 'to check')),
  note            text
);
CREATE INDEX plan_review_booking ON plan_review (booking_id);

CREATE TABLE deposit (                            -- no card data, by design
  deposit_id     bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  booking_id     bigint NOT NULL UNIQUE REFERENCES booking,
  amount_usd     numeric(10,2) NOT NULL CHECK (amount_usd > 0),
  processor_ref  text NOT NULL UNIQUE,            -- the hosted payment page's own reference
  paid_at        timestamptz NOT NULL DEFAULT now(),
  refunded_at    timestamptz,
  refund_ref     text
);

CREATE TABLE callback (                           -- owners we could not book: call them
  callback_id  bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  ref          text NOT NULL UNIQUE DEFAULT new_ref('CB'),
  booking_id   bigint REFERENCES booking,
  vessel_id    bigint REFERENCES vessel,
  caller_name  text NOT NULL,
  mobile       text NOT NULL,
  boat_name    text,
  figures      text,
  reason       text NOT NULL,
  note         text,
  asked_at     timestamptz NOT NULL DEFAULT now(),
  promised_by  timestamptz NOT NULL,
  closed_at    timestamptz,
  closed_by    smallint REFERENCES staff (staff_id),
  CHECK ((closed_at IS NULL) = (closed_by IS NULL))
);
CREATE INDEX callback_open ON callback (promised_by) WHERE closed_at IS NULL;

CREATE TABLE message (                            -- what we told the owner. The app server sends and stamps it.
  message_id   bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  booking_id   bigint REFERENCES booking,
  callback_id  bigint REFERENCES callback,
  customer_id  bigint REFERENCES customer,
  channel      text NOT NULL CHECK (channel IN ('mobile', 'email')),
  body         text NOT NULL,
  queued_at    timestamptz NOT NULL DEFAULT now(),
  sent_at      timestamptz,
  CHECK (num_nonnulls(booking_id, callback_id) = 1)
);
CREATE INDEX message_booking ON message (booking_id);
CREATE INDEX message_unsent ON message (queued_at) WHERE sent_at IS NULL;

CREATE TABLE claim (
  claim_id     bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  resource_id  smallint NOT NULL REFERENCES resource,
  during       tstzrange NOT NULL CHECK (NOT isempty(during) AND lower_inc(during) AND NOT upper_inc(during)
                                         AND NOT lower_inf(during) AND NOT upper_inf(during)),
  use          text NOT NULL CHECK (use IN ('haul', 'launch', 'wash', 'stay', 'closed')),
  booking_id   bigint REFERENCES booking,
  closure_id   integer REFERENCES closure,
  CHECK (num_nonnulls(booking_id, closure_id) = 1),
  -- THE RULE. Ranges are [start, end), so back to back is fine.
  -- Deferrable so two boats can be swapped in one transaction; it is still
  -- checked at once unless that transaction asks to wait for its commit.
  CONSTRAINT one_boat_one_place EXCLUDE USING gist (resource_id WITH =, during WITH &&)
    DEFERRABLE INITIALLY IMMEDIATE
);
CREATE INDEX claim_booking ON claim (booking_id);
CREATE INDEX claim_closure ON claim (closure_id);

-- ---------------------------------------------------------------------
-- 5. Rules as functions
-- ---------------------------------------------------------------------
CREATE FUNCTION yard_time(t timestamptz) RETURNS timestamp LANGUAGE sql IMMUTABLE PARALLEL SAFE
  RETURN t AT TIME ZONE 'America/Los_Angeles';

CREATE FUNCTION tidedesk_time(d date, t time) RETURNS timestamptz LANGUAGE sql IMMUTABLE PARALLEL SAFE
  RETURN (d + t) AT TIME ZONE INTERVAL '-08:00';

CREATE FUNCTION rules_on(d date) RETURNS rule_set LANGUAGE sql STABLE AS $$
  SELECT r FROM rule_set r WHERE r.in_force_from <= d ORDER BY r.in_force_from DESC LIMIT 1 $$;

CREATE FUNCTION is_working_day(d date) RETURNS boolean LANGUAGE sql STABLE AS $$
  SELECT extract(isodow FROM d) < 6 AND NOT EXISTS (SELECT 1 FROM closure WHERE lift_id IS NULL AND days @> d) $$;

CREATE FUNCTION add_working_days(d date, n integer) RETURNS date LANGUAGE plpgsql STABLE AS $$
BEGIN
  WHILE n > 0 LOOP d := d + 1; IF is_working_day(d) THEN n := n - 1; END IF; END LOOP;
  RETURN d;
END $$;

-- Least water in the well over a slot: start, end and every half hour between.
-- Null when any half hour is missing from the tide table.
CREATE FUNCTION least_water_ft(p_lift smallint, p_slot tstzrange) RETURNS numeric LANGUAGE sql STABLE AS $$
  SELECT CASE WHEN count(t.height_ft) = count(*) THEN l.well_depth_ft + min(t.height_ft) END
  FROM lift l
  CROSS JOIN generate_series(lower(p_slot), upper(p_slot), interval '30 minutes') AS h
  LEFT JOIN tide_height t ON t.at = h
  WHERE l.lift_id = p_lift
  GROUP BY l.well_depth_ft $$;

CREATE FUNCTION slot_in_hours(p_slot tstzrange, p_use text) RETURNS boolean LANGUAGE sql IMMUTABLE AS $$
  SELECT a::date = z::date
     AND extract(epoch FROM a::time)::integer % 1800 = 0
     AND CASE WHEN extract(isodow FROM a) < 6 THEN a::time >= '07:00' AND z::time <= '15:30' AND (z::time <= '11:30' OR a::time >= '12:30')
              WHEN extract(isodow FROM a) = 6 THEN p_use = 'launch' AND a::time >= '07:00' AND z::time <= '11:00'
              ELSE false END
  FROM (SELECT yard_time(lower(p_slot)) AS a, yard_time(upper(p_slot)) AS z) x $$;

-- First certified crew that is free, or the first certified crew if none is.
CREATE FUNCTION pick_crew(p_slot tstzrange, p_booking bigint) RETURNS smallint LANGUAGE sql STABLE AS $$
  SELECT c.crew_id FROM crew c
  WHERE daterange(c.certified_from, c.certified_to, '[]') @> yard_time(lower(p_slot))::date
  ORDER BY EXISTS (SELECT 1 FROM claim k WHERE k.resource_id = c.crew_id AND k.during && p_slot AND k.booking_id IS DISTINCT FROM p_booking), c.crew_id
  LIMIT 1 $$;

-- 8.2: lapsed holds go free at their minute. Nothing waits for the 02:00 batch:
-- every new booking and every move calls this first, in its own transaction,
-- and the views below already read a hold past its time as lapsed.
CREATE FUNCTION release_lapsed_holds() RETURNS integer LANGUAGE plpgsql AS $$
DECLARE n integer;
BEGIN
  UPDATE booking SET status = 'lapsed' WHERE status = 'hold' AND hold_until <= now();
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;

-- ---------------------------------------------------------------------
-- 6. Triggers
-- ---------------------------------------------------------------------
CREATE FUNCTION booking_before_insert() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN PERFORM release_lapsed_holds(); RETURN NULL; END $$;
CREATE TRIGGER booking_1_release BEFORE INSERT ON booking FOR EACH STATEMENT EXECUTE FUNCTION booking_before_insert();

CREATE FUNCTION booking_guard() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE
  r rule_set; j job; l lift; p place; c sling_card; v_day date; v_last date; v_band smallint; v_len interval; v_water numeric; v_slot boolean;
BEGIN
  IF TG_OP = 'UPDATE' THEN
    v_slot := (NEW.lift_id, NEW.haul_during, NEW.launch_during, NEW.place_code) IS DISTINCT FROM (OLD.lift_id, OLD.haul_during, OLD.launch_during, OLD.place_code);
    IF v_slot AND pg_trigger_depth() < 2 THEN
      RAISE EXCEPTION 'Move % by adding a row to booking_move (rule 8.4)', OLD.ref USING ERRCODE = 'check_violation';
    END IF;
    IF OLD.status IN ('cancelled', 'refused', 'lapsed') AND NEW.status <> OLD.status THEN
      RAISE EXCEPTION '% is %. Enter a new booking', OLD.ref, OLD.status USING ERRCODE = 'check_violation';
    END IF;
    IF OLD.status = 'hold' AND OLD.hold_until <= now() AND NEW.status NOT IN ('hold', 'lapsed', 'cancelled') THEN
      RAISE EXCEPTION 'Hold % lapsed at %', OLD.ref, OLD.hold_until USING ERRCODE = 'check_violation';
    END IF;
    IF NOT v_slot AND (NEW.job_code, NEW.vessel_id, NEW.entered_at, NEW.loa_ft, NEW.beam_ft, NEW.draft_ft, NEW.lifting_lb, NEW.weight_from, NEW.card_no, NEW.haul_crew_id, NEW.launch_crew_id)
       IS NOT DISTINCT FROM (OLD.job_code, OLD.vessel_id, OLD.entered_at, OLD.loa_ft, OLD.beam_ft, OLD.draft_ft, OLD.lifting_lb, OLD.weight_from, OLD.card_no, OLD.haul_crew_id, OLD.launch_crew_id) THEN
      RETURN NEW;                                 -- only status, notes or money changed
    END IF;
  END IF;

  v_day := yard_time(lower(NEW.haul_during))::date;
  r := rules_on(v_day);
  SELECT * INTO j FROM job WHERE job_code = NEW.job_code;
  SELECT * INTO l FROM lift WHERE lift_id = NEW.lift_id;
  IF r IS NULL OR j IS NULL OR l IS NULL THEN RAISE EXCEPTION 'No rules, job or lift for this booking' USING ERRCODE = 'check_violation'; END IF;
  NEW.hold_until := NEW.entered_at + make_interval(hours => r.hold_hours);
  IF NEW.status NOT IN ('hold', 'deposit in', 'in yard', 'done') THEN RETURN NEW; END IF;

  -- 1.1 the lift
  IF NEW.lifting_lb > l.capacity_lb THEN RAISE EXCEPTION '% lb is over the % lb lift', NEW.lifting_lb, l.capacity_lb USING ERRCODE = 'check_violation'; END IF;
  IF NEW.beam_ft > l.max_beam_ft THEN RAISE EXCEPTION 'Beam % ft is over the lift limit of % ft', NEW.beam_ft, l.max_beam_ft USING ERRCODE = 'check_violation'; END IF;
  -- 1.2, 2.2 to 2.4 the weight and the draft
  IF NEW.weight_from = 'stated' AND NEW.lifting_lb < floor(NEW.stated_displ_lb * r.weight_factor) THEN
    RAISE EXCEPTION 'Lifting weight must be the stated displacement times %', r.weight_factor USING ERRCODE = 'check_violation'; END IF;
  IF NEW.weight_from = 'card' THEN
    SELECT * INTO c FROM sling_card WHERE card_no = NEW.card_no AND vessel_id = NEW.vessel_id;
    IF v_day >= c.current_until THEN RAISE EXCEPTION 'Sling card % is not current on %', c.card_no, v_day USING ERRCODE = 'check_violation'; END IF;
    IF NEW.lifting_lb < c.weight_lb OR NEW.draft_ft < c.draft_ft OR NEW.loa_ft < c.loa_ft OR NEW.beam_ft < c.beam_ft THEN
      RAISE EXCEPTION 'Booking figures are under sling card %', c.card_no USING ERRCODE = 'check_violation'; END IF;
  END IF;

  -- 4.2 to 4.5 hours
  v_len := make_interval(mins => coalesce(j.fixed_minutes, CASE WHEN ceil(NEW.loa_ft) >= 50 THEN 90 ELSE 60 END));
  IF upper(NEW.haul_during) - lower(NEW.haul_during) <> v_len OR NOT slot_in_hours(NEW.haul_during, 'haul') THEN
    RAISE EXCEPTION 'Haul slot % breaks rules 4.2 to 4.5', NEW.haul_during USING ERRCODE = 'check_violation'; END IF;
  -- 3 water
  v_water := least_water_ft(NEW.lift_id, NEW.haul_during);
  IF v_water IS NULL THEN RAISE EXCEPTION 'No tide heights loaded for %', NEW.haul_during USING ERRCODE = 'check_violation'; END IF;
  IF v_water < NEW.draft_ft + r.water_margin_ft THEN RAISE EXCEPTION 'Haul: % ft of water, she needs %', v_water, NEW.draft_ft + r.water_margin_ft USING ERRCODE = 'check_violation'; END IF;

  IF j.uses_yard THEN
    IF NEW.launch_during IS NULL THEN RAISE EXCEPTION 'This job needs a launch and a place' USING ERRCODE = 'check_violation'; END IF;
    IF yard_time(upper(NEW.haul_during) + make_interval(mins => r.pad_minutes))::time > '17:00' THEN RAISE EXCEPTION 'Wash would run past 17:00 (rule 5.2)' USING ERRCODE = 'check_violation'; END IF;
    IF upper(NEW.launch_during) - lower(NEW.launch_during) <> v_len OR NOT slot_in_hours(NEW.launch_during, 'launch') THEN
      RAISE EXCEPTION 'Launch slot % breaks rules 4.2 to 4.5', NEW.launch_during USING ERRCODE = 'check_violation'; END IF;
    v_water := least_water_ft(NEW.lift_id, NEW.launch_during);
    IF v_water IS NULL THEN RAISE EXCEPTION 'No tide heights loaded for %', NEW.launch_during USING ERRCODE = 'check_violation'; END IF;
    IF v_water < NEW.draft_ft + r.water_margin_ft THEN RAISE EXCEPTION 'Launch: % ft of water, she needs %', v_water, NEW.draft_ft + r.water_margin_ft USING ERRCODE = 'check_violation'; END IF;
    -- 7 yard days. A boat already in the yard may launch later than the five days.
    SELECT band_id INTO v_band FROM length_band WHERE feet @> ceil(NEW.loa_ft)::integer;
    SELECT add_working_days(v_day, yard_days) INTO v_last FROM job_days WHERE job_code = NEW.job_code AND band_id = v_band;
    IF v_last IS NULL OR yard_time(lower(NEW.launch_during))::date <= v_last
       OR (NEW.status IN ('hold', 'deposit in') AND yard_time(lower(NEW.launch_during))::date > v_last + r.launch_window_days) THEN
      RAISE EXCEPTION 'Launch must fall in the % days after her last yard day, %', r.launch_window_days, v_last USING ERRCODE = 'check_violation'; END IF;
    -- 6 she fits
    SELECT * INTO p FROM place WHERE place_code = NEW.place_code;
    IF NEW.loa_ft > p.max_loa_ft OR NEW.beam_ft > p.max_beam_ft THEN RAISE EXCEPTION 'She does not fit %', p.place_code USING ERRCODE = 'check_violation'; END IF;
  ELSIF NEW.launch_during IS NOT NULL THEN
    RAISE EXCEPTION 'A short haul has no launch slot or place' USING ERRCODE = 'check_violation';
  END IF;

  -- 9 how far ahead, for bookings made online
  IF TG_OP = 'INSERT' AND NEW.source = 'online' AND (v_day < add_working_days(yard_time(NEW.entered_at)::date, r.online_lead_days) OR v_day > r.last_haul_day) THEN
    RAISE EXCEPTION 'Online hauls run from the third working day through %', r.last_haul_day USING ERRCODE = 'check_violation'; END IF;

  -- 4.1 a crew for each lift: the first free one. If none is free, or another session
  -- takes her first, the claim constraint says no.
  IF NEW.haul_crew_id IS NULL OR v_slot THEN NEW.haul_crew_id := pick_crew(NEW.haul_during, NEW.booking_id); END IF;
  IF NEW.launch_during IS NOT NULL AND (NEW.launch_crew_id IS NULL OR v_slot) THEN NEW.launch_crew_id := pick_crew(NEW.launch_during, NEW.booking_id); END IF;
  IF NEW.haul_crew_id IS NULL OR (NEW.launch_during IS NOT NULL AND NEW.launch_crew_id IS NULL) THEN
    RAISE EXCEPTION 'No crew is certified on the day' USING ERRCODE = 'check_violation'; END IF;
  IF EXISTS (SELECT 1 FROM crew c2, (VALUES (NEW.haul_crew_id, NEW.haul_during), (NEW.launch_crew_id, NEW.launch_during)) s(id, slot)
             WHERE c2.crew_id = s.id AND NOT daterange(c2.certified_from, c2.certified_to, '[]') @> yard_time(lower(s.slot))::date) THEN
    RAISE EXCEPTION 'That crew is not certified on the day' USING ERRCODE = 'check_violation'; END IF;
  RETURN NEW;
END $$;
CREATE TRIGGER booking_2_guard BEFORE INSERT OR UPDATE ON booking FOR EACH ROW EXECUTE FUNCTION booking_guard();

-- Writes what the booking uses into claim. A dead booking claims nothing.
CREATE FUNCTION booking_claims() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE pad_min smallint;
BEGIN
  DELETE FROM claim WHERE booking_id = NEW.booking_id;
  IF NEW.status NOT IN ('hold', 'deposit in', 'in yard', 'done') THEN RETURN NULL; END IF;
  INSERT INTO claim (resource_id, during, use, booking_id) VALUES
    (NEW.lift_id, NEW.haul_during, 'haul', NEW.booking_id), (NEW.haul_crew_id, NEW.haul_during, 'haul', NEW.booking_id);
  IF NEW.launch_during IS NOT NULL THEN
    pad_min := (rules_on(yard_time(lower(NEW.haul_during))::date)).pad_minutes;
    INSERT INTO claim (resource_id, during, use, booking_id)
      SELECT NEW.lift_id, NEW.launch_during, 'launch', NEW.booking_id
      UNION ALL SELECT NEW.launch_crew_id, NEW.launch_during, 'launch', NEW.booking_id
      UNION ALL SELECT resource_id, tstzrange(upper(NEW.haul_during), upper(NEW.haul_during) + make_interval(mins => pad_min), '[)'), 'wash', NEW.booking_id FROM resource WHERE kind = 'pad'
      UNION ALL SELECT resource_id, tstzrange(lower(NEW.haul_during), upper(NEW.launch_during), '[)'), 'stay', NEW.booking_id FROM place_part WHERE place_code = NEW.place_code;
  END IF;
  RETURN NULL;
END $$;
CREATE TRIGGER booking_3_claims AFTER INSERT OR UPDATE OF status, lift_id, haul_during, haul_crew_id, launch_during, launch_crew_id, place_code
  ON booking FOR EACH ROW EXECUTE FUNCTION booking_claims();

CREATE FUNCTION closure_claims() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  IF TG_OP <> 'INSERT' THEN DELETE FROM claim WHERE closure_id = OLD.closure_id; END IF;
  IF TG_OP = 'DELETE' THEN RETURN OLD; END IF;
  INSERT INTO claim (resource_id, during, use, closure_id)
    SELECT l.lift_id, tstzrange(lower(NEW.days)::timestamp AT TIME ZONE 'America/Los_Angeles', upper(NEW.days)::timestamp AT TIME ZONE 'America/Los_Angeles', '[)'), 'closed', NEW.closure_id
    FROM lift l WHERE NEW.lift_id IS NULL OR l.lift_id = NEW.lift_id;
  RETURN NEW;
END $$;
CREATE TRIGGER closure_claims_write AFTER INSERT OR UPDATE ON closure FOR EACH ROW EXECUTE FUNCTION closure_claims();
CREATE TRIGGER closure_claims_clear BEFORE DELETE ON closure FOR EACH ROW EXECUTE FUNCTION closure_claims();

CREATE FUNCTION claim_by_trigger_only() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  IF pg_trigger_depth() < 2 THEN RAISE EXCEPTION 'claim is written from booking and closure only' USING ERRCODE = 'insufficient_privilege'; END IF;
  RETURN coalesce(NEW, OLD);
END $$;
CREATE TRIGGER claim_guard BEFORE INSERT OR UPDATE OR DELETE ON claim FOR EACH ROW EXECUTE FUNCTION claim_by_trigger_only();
CREATE FUNCTION claim_no_truncate() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN RAISE EXCEPTION 'claim cannot be emptied' USING ERRCODE = 'insufficient_privilege'; END $$;
CREATE TRIGGER claim_guard_truncate BEFORE TRUNCATE ON claim FOR EACH STATEMENT EXECUTE FUNCTION claim_no_truncate();

CREATE FUNCTION move_apply() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE b booking;
BEGIN
  PERFORM release_lapsed_holds();
  SELECT * INTO b FROM booking WHERE booking_id = NEW.booking_id FOR UPDATE;
  IF b.status NOT IN ('hold', 'deposit in', 'in yard') THEN RAISE EXCEPTION '% is %, so it cannot be moved', b.ref, b.status USING ERRCODE = 'check_violation'; END IF;
  IF b.status = 'in yard' AND (NEW.to_lift_id, NEW.to_haul, NEW.to_place_code) IS DISTINCT FROM (b.lift_id, b.haul_during, b.place_code) THEN
    RAISE EXCEPTION '% is in the yard. Only her launch can move', b.ref USING ERRCODE = 'check_violation'; END IF;
  NEW.from_lift_id := b.lift_id; NEW.from_haul := b.haul_during; NEW.from_launch := b.launch_during; NEW.from_place_code := b.place_code;
  UPDATE booking SET lift_id = NEW.to_lift_id, haul_during = NEW.to_haul, launch_during = NEW.to_launch, place_code = NEW.to_place_code WHERE booking_id = NEW.booking_id;
  RETURN NEW;
END $$;
CREATE TRIGGER booking_move_apply BEFORE INSERT ON booking_move FOR EACH ROW EXECUTE FUNCTION move_apply();

CREATE FUNCTION keep_history() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN RAISE EXCEPTION '% rows are kept as written', TG_TABLE_NAME USING ERRCODE = 'insufficient_privilege'; END $$;
CREATE TRIGGER booking_move_keep BEFORE UPDATE OR DELETE ON booking_move FOR EACH ROW EXECUTE FUNCTION keep_history();
CREATE TRIGGER plan_review_keep BEFORE UPDATE OR DELETE ON plan_review FOR EACH ROW EXECUTE FUNCTION keep_history();

CREATE FUNCTION deposit_apply() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  UPDATE booking SET status = 'deposit in' WHERE booking_id = NEW.booking_id AND status = 'hold';
  IF NOT FOUND AND NOT EXISTS (SELECT 1 FROM booking WHERE booking_id = NEW.booking_id AND source = 'yardlog' AND status IN ('deposit in', 'in yard', 'done')) THEN
    RAISE EXCEPTION 'That hold is no longer open. Refund the deposit' USING ERRCODE = 'check_violation'; END IF;
  RETURN NULL;
END $$;
CREATE TRIGGER deposit_applies AFTER INSERT ON deposit FOR EACH ROW EXECUTE FUNCTION deposit_apply();

CREATE FUNCTION review_apply() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN UPDATE booking SET plan = NEW.result WHERE booking_id = NEW.booking_id; RETURN NULL; END $$;
CREATE TRIGGER plan_review_applies AFTER INSERT ON plan_review FOR EACH ROW EXECUTE FUNCTION review_apply();

-- ---------------------------------------------------------------------
-- 7. Views
-- ---------------------------------------------------------------------
-- What the owner side may read from a number on the bow: the boat, never the person.
CREATE VIEW vessel_lookup AS
SELECT n.country, n.number_key, v.vessel_id, v.name, v.vessel_type, v.hulls, v.loa_ft, v.beam_ft, v.draft_ft, v.stated_displ_lb,
       c.card_no, c.weighed_on, c.weight_lb, c.draft_ft AS card_draft_ft, c.current_until,
       (SELECT count(*) FROM ownership o WHERE o.vessel_id = v.vessel_id AND o.owned_to IS NULL) AS owners,
       EXISTS (SELECT 1 FROM ownership o JOIN customer u USING (customer_id) WHERE o.vessel_id = v.vessel_id AND o.owned_to IS NULL AND u.mobile IS NOT NULL) AS has_mobile,
       EXISTS (SELECT 1 FROM ownership o JOIN customer u USING (customer_id) WHERE o.vessel_id = v.vessel_id AND o.owned_to IS NULL AND u.email IS NOT NULL) AS has_email
FROM vessel_number n JOIN vessel v USING (vessel_id)
LEFT JOIN LATERAL (SELECT * FROM sling_card s WHERE s.vessel_id = v.vessel_id ORDER BY s.weighed_on DESC LIMIT 1) c ON true
WHERE n.retired_on IS NULL;

-- A hold past its time reads as lapsed here even before anything has tidied it.
CREATE VIEW booking_now AS
SELECT b.*, CASE WHEN b.status = 'hold' AND b.hold_until <= now() THEN 'lapsed' ELSE b.status END AS status_now,
       yard_time(lower(b.haul_during)) AS haul_local, yard_time(lower(b.launch_during)) AS launch_local
FROM booking b;

CREATE VIEW claim_now AS
SELECT k.* FROM claim k LEFT JOIN booking b USING (booking_id)
WHERE NOT (b.status IS NOT DISTINCT FROM 'hold' AND b.hold_until <= now());

CREATE VIEW desk_waiting AS
SELECT b.ref, v.name AS boat, b.job_code, b.haul_local, b.lift_id, b.status_now, b.plan, b.hold_until
FROM booking_now b JOIN vessel v USING (vessel_id)
WHERE b.status_now = 'hold' OR (b.status_now = 'deposit in' AND b.plan = 'to check')
ORDER BY (b.status_now = 'hold'), b.hold_until;

-- ---------------------------------------------------------------------
-- 8. Reference rows: Rules Rev 7 and the workbook "Lifts, bays and rates 2026"
-- ---------------------------------------------------------------------
INSERT INTO staff (initials, full_name, role) VALUES ('SM', 'Svetlana Murray', 'lift desk'), ('GM', 'Gabriel Moreno', 'superintendent'), ('WEB', 'Online booking', 'website');

INSERT INTO resource (resource_id, kind, name) VALUES (1, 'lift', 'The 75'), (2, 'lift', 'The 35'), (11, 'crew', 'Crew 1'), (12, 'crew', 'Crew 2'), (20, 'pad', 'Wash pad');
INSERT INTO resource SELECT 100 + 2 * n + h, 'bay', 'A' || n || substr('FR', h + 1, 1) FROM generate_series(1, 8) n, generate_series(0, 1) h;
INSERT INTO resource SELECT 130 + n, 'bay', 'B' || n FROM generate_series(1, 6) n;
INSERT INTO resource SELECT 140 + n, 'bay', 'C' || n FROM generate_series(1, 2) n;

INSERT INTO lift (lift_id, capacity_lb, max_beam_ft, well_depth_ft, in_service) VALUES (1, 150000, 22.0, 9.5, 2011), (2, 70000, 15.5, 7.0, 2003);
INSERT INTO crew (crew_id, certified_from) VALUES (11, '2019-01-02'), (12, '2026-04-06');

INSERT INTO place (place_code, class, fill_order, max_loa_ft, max_beam_ft)
  SELECT 'A' || n || substr('FR', h + 1, 1), 'half', 2 * n + h, 24, 9 FROM generate_series(1, 8) n, generate_series(0, 1) h
  UNION ALL SELECT 'A' || n, 'A', 100 + n, 42, 14 FROM generate_series(1, 8) n
  UNION ALL SELECT 'B' || n, 'B', 200 + n, 65, 18.5 FROM generate_series(1, 6) n
  UNION ALL SELECT 'B' || n || '+B' || n + 1, 'B pair', 300 + n, 65, 30 FROM generate_series(1, 5, 2) n
  UNION ALL SELECT 'C' || n, 'C', 400 + n, 90, 24 FROM generate_series(1, 2) n;
UPDATE place SET note = 'power post moved to fence 2025' WHERE place_code = 'A4';
INSERT INTO place_part (place_code, resource_id)
  SELECT p.place_code, r.resource_id FROM place p JOIN resource r ON r.kind = 'bay'
   AND (r.name = p.place_code OR (p.class = 'A' AND left(r.name, 2) = p.place_code) OR (p.class = 'B pair' AND r.name = ANY (string_to_array(p.place_code, '+'))));

INSERT INTO closure (lift_id, days, reason) VALUES
  (NULL, '[2026-01-01,2026-01-01]', 'New Year''s Day'), (NULL, '[2026-01-19,2026-01-19]', 'Martin Luther King Jr. Day'),
  (NULL, '[2026-02-16,2026-02-16]', 'Presidents'' Day'), (1, '[2026-03-11,2026-03-13]', 'Annual inspection and load test'),
  (2, '[2026-03-24,2026-03-24]', 'Wire rope change'), (NULL, '[2026-03-31,2026-03-31]', 'Cesar Chavez Day'),
  (NULL, '[2026-05-25,2026-05-25]', 'Memorial Day');

INSERT INTO rule_set VALUES (7, '2026-01-02', 1.15, 2.0, 120, 5, 72, 3, '2026-04-17');


… (the rest is in the original file)
```
