# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-08-13\_Mejia\_what\_we\_price\_from.eml

[Open the file](inputs/2026-08-13_Mejia_what_we_price_from.eml) · email, 2 KB

```
From: Hassan Mejia <hassan.mejia@wabansiadigital.com>
To: Alice Vandenberg <alice.vandenberg@stonyislandcold.com>
Cc: Mark Bennett <mark.bennett@stonyislandcold.com>
Date: Thu, 13 Aug 2026 16:22:08 -0500
Subject: DockPass: what we price from

Alice,

Thanks for the call. To hold a fixed price we quote from the specification and nothing else. If it isn't written there, it becomes a change order, so please send one document that stands by itself. My team won't have your wireframes file or your workshop notes open next to it.

What lets us price without padding:

1. Every page or screen, who uses it, what is on it, what each control does, and what the user sees when something goes wrong.
2. Every field: label, type, length, required or not, the check we run on it, and where the value goes.
3. The browsers, operating systems and devices we will be tested against at acceptance, for each group of screens, with version numbers.
4. How current each screen is meant to be, and how it gets that way.
5. Each system we connect to: protocol, sign-in, which calls, how often, and what happens when it doesn't answer.
6. For the kiosk and the lobby display, layouts in numbers. We build to pixels, not adjectives.
7. Server software, languages and versions.
8. What you are supplying and what we are.
9. Anything you have decided not to do, so nobody on my side quotes for it.

We aren't on your network and have never seen Korvane, so please don't assume we know it.

We start pricing on Thursday 20 August and you'll have the number by 2 September.

Hassan Mejia
Delivery Lead
Wabansia Digital
1701 W. Wabansia Ave, Chicago, IL 60622
312-555-0173
```

## A-612\_driver\_lobby\_kiosk\_elevation.pdf

[Open the file](inputs/A-612_driver_lobby_kiosk_elevation.pdf) · PDF, 4 KB

```
GWB, PT-3
RB-1 4"
DISPLAY
(SEE MFR DATA)
CL KIOSK
2'-0" AFF
640 mm ENCL.
1320 mm ENCL.
4'-0" CLEAR, PARALLEL TO WALL
1   ELEVATION - DRIVER LOBBY KIOSK
SCALE: NTS    TYPICAL, ALL SIX UNITS
98 mm DEEP
FLUSH TO WALL, NO SHELF
OR LEDGE BELOW
2'-0" AFF
2'-6" CLEAR
2   SECTION
NOTES
1. Kiosk: Trellis K43-P, owner furnished.
2. Set bottom edge of enclosure 2'-0" above
   finished floor at every location.
3. Clear floor space 48" x 30" centred on
   kiosk. Keep free of mats, bins and chairs.
4. Power: one 120 V duplex in recessed box
   behind unit. Data: two Cat 6 drops.
5. Anchor frame to 3/4" ply backing.
6. Units at Cicero, Bedford Park (2) and
   Pullman set July 2026. Measured as built
   at 2'-0" AFF, +/- 1/8".
7. Joliet and Benton Harbor: backing, power
   and data already in. Set September 2026.
STONY ISLAND COLD STORAGE CO.
Facilities
Project: DockPass driver lobbies
Sheet title: Driver lobby kiosk, elevation and section
Sheet: A-612     Job: F26-041
Drawn: P. Payne     Issued: 12 JUN 2026
Rev 1: 24 JUL 2026, as-built note 6 added
```

## DockPass\_wireframes\_v6.pdf

[Open the file](inputs/DockPass_wireframes_v6.pdf) · PDF, 42 KB

```
--- page 1 of 21 ---
DockPass wireframes
Version 6, 31 July 2026. Digital, Stony Island Cold Storage Co.
C1-C5   Carrier office, desktop
P1-P5   Driver, phone
K1-K5   Driver, lobby kiosk
B1         Lobby display
G1-G3   Booth guard, tablet
W1        Public site page
Frames are drawn to scale in CSS pixels.

--- page 2 of 21 ---
C1  Sign in
Carrier office   |   frame 1280 x 800 CSS px
1  Email, password, then second factor.
2  Forgotten password.
3  New carriers ask Carrier Relations for an account.
Not self-service.
DockPass wireframes v6, 31 July 2026. Agreed for content and order of steps.
C1
STONY ISLAND
EN
Help
Sign in to book dock times
Email
1
Password
Sign in
Forgotten your password?
2
3
Need an account? Contact Carrier Relations

--- page 3 of 21 ---
C2  Book an appointment
Carrier office   |   frame 1280 x 800 CSS px
1  Order number is checked when the form is sent.
2  Temperature class: frozen, cooler, dry.
3  Open times for the chosen date. Grouped morning,
afternoon, night.
4  Repeat weekly, 2 to 8 weeks.
5  Book.
DockPass wireframes v6, 31 July 2026. Agreed for content and order of steps.
C2
STONY ISLAND
Account: KTRN
Help
Book
Upload
Appointments
Our record
Users
Book an appointment
Site
Bedford Park
Direction
Inbound
Order number
PO-
1
Temperature class
Frozen
2
Pallets
22
Trailer type
Reefer
Date
10 Feb 2027
Open times
3
06:00
06:30
08:30
09:00
11:30
13:00
13:30
15:00
18:30
20:00
22:30
23:00
Repeat weekly
No
4
Book this time
5

--- page 4 of 21 ---
C3  Upload bookings
Carrier office   |   frame 1280 x 800 CSS px
1  Template has the same columns as the form on C2.
2  Up to 50 lines.
3  Result for each line: booked with number, or the
reason it was not.
4  Download results.
DockPass wireframes v6, 31 July 2026. Agreed for content and order of steps.
C3
STONY ISLAND
Account: KTRN
Help
Book
Upload
Appointments
Our record
Users
Upload bookings
Download the template
1
Drop a CSV or Excel file here, or choose a file
2
Line
Order
Result
1
PO-1184420
Booked 40911204
3
2
PO-1184421
Booked 40911205
3
PO-1184422
Time taken. Nearest: 07:30, 08:00, 10:30
4
PO-11844
Order number not found
Download results
4

--- page 5 of 21 ---
C4  Appointments
Carrier office   |   frame 1280 x 800 CSS px
1  Filter by site, date, status.
2  Change and Cancel are off inside 4 hours, with the
dock office number in their place.
3  QR code and calendar file for each.
DockPass wireframes v6, 31 July 2026. Agreed for content and order of steps.
C4
STONY ISLAND
Account: KTRN
Help
Book
Upload
Appointments
Our record
Users
Appointments
All sites
1
Next 7 days
All statuses
Number
Site
Start
Order
Status
40911204
Bedford Park
10 Feb 06:30
PO-1184420
Booked
Change  Cancel  QR
40911205
Joliet
10 Feb 09:00
PO-1184421
Booked
Change  Cancel  QR
40909876
Cicero
Today 13:00
SH-2297741
Booked
Call 708-555-0142
40909771
Cicero
Today 08:30
SH-2297690
At door 14
2
3

--- page 6 of 21 ---
C5  Our record and users
Carrier office   |   frame 1280 x 800 CSS px
1  On time, late and no-show, last 90 days, by site.
2  Users: name, email, role (admin or booker), remove.
3  Invite by email.
DockPass wireframes v6, 31 July 2026. Agreed for content and order of steps.
C5
STONY ISLAND
Account: KTRN
Help
Book
Upload
Appointments
Our record
Users
On-time record, last 90 days
On time
86%
1
Late
11%
No-show
3%
Users
Name          Email          Role          Remove
2
Name          Email          Role          Remove
Name          Email          Role          Remove
Invite a user
3

--- page 7 of 21 ---
P1  Start
Driver, phone   |   frame 390 x 844 CSS px
1  Reached from the QR code on the confirmation, a sign at the truck entrance, or stonyislandcold.com/driver.
2  Site is filled in from the sign's link. The driver can change it.
3  Eight digits.
4  Opens the camera to read the QR code.
DockPass wireframes v6, 31 July 2026. Agreed for content and order of steps.
P1
SICS
EN | ES | PL
Help
Check in
Site
Bedford Park
2
Appointment number
3
Continue
Scan my QR code instead
4
1

--- page 8 of 21 ---
P2  Your details
Driver, phone   |   frame 390 x 844 CSS px
1  First and last name.
2  Mobile number. Used for the door call.
3  Trailer number.
4  Safety rules, must be ticked: vest on, engine off at door, stay in cab or lobby.
DockPass wireframes v6, 31 July 2026. Agreed for content and order of steps.
P2
SICS
EN | ES | PL
Help
Your details
Name
1
Mobile number
2
Trailer number
3
4
I have read the yard safety rules
Read them
Check in

--- page 9 of 21 ---
P3  Waiting
Driver, phone   |   frame 390 x 844 CSS px
1  Word and colour. Never colour alone.
2  Number of trucks ahead at this site.
3  Time of last update.
4  Refuses if status has moved on; says what to do.
DockPass wireframes v6, 31 July 2026. Agreed for content and order of steps.
P3
SICS
EN | ES | PL
Help
You are checked in
WAITING
for a door
1
6 trucks ahead of you
2
Updated 10:023
Wrong trailer number? Change it
4
Call the dock office

--- page 10 of 21 ---
P4  Go to your door
Driver, phone   |   frame 390 x 844 CSS px
1  Door number is the largest thing on the page.
2  Site map with the route to the door.
3  If the clerk changes the door, this page says "Door changed" above the number.
DockPass wireframes v6, 31 July 2026. Agreed for content and order of steps.
P4
SICS
EN | ES | PL
Help
GO TO DOOR
31
1
Site map
2
3
Call the dock office

--- page 11 of 21 ---
P5  Late or not found
Driver, phone   |   frame 390 x 844 CSS px
1  More than 30 minutes after the start: "You are late. The clerk will fit you in." Check-in goes on.
2  No such number: check the number, try again, or call.
3  Right number, wrong site: names the right site and gives its address.
DockPass wireframes v6, 31 July 2026. Agreed for content and order of steps.
P5
SICS
EN | ES | PL
Help
1
You are late
The clerk will fit you in. Wait for your door.
2
We cannot find that number
Check the eight digits on your confirmation.
3
This load is at Joliet
2405 Millsdale Rd, Joliet, IL 60436

--- page 12 of 21 ---
K1  Welcome
Driver, lobby kiosk   |   frame 720 x 1280 CSS px
1  Choosing a language starts the visit.
2  Or scan the QR code at the reader below the screen.
3  Safety pictures fill the lower part of every screen.
DockPass wireframes v6, 31 July 2026. Agreed for content and order of steps.
K1
STONY ISLAND
EN | ES | PL
Help
Welcome. Choose your language.
English
1
Español
Polski
Have a QR code? Hold it to the reader below.
2
Yard safety pictures, changing every 8 seconds
3

--- page 13 of 21 ---
K2  Appointment number
Driver, lobby kiosk   |   frame 720 x 1280 CSS px
1  Eight digits, from the number pad.
2  Number pad.
3  Back and Continue under the pad.
DockPass wireframes v6, 31 July 2026. Agreed for content and order of steps.
K2
STONY ISLAND
EN | ES | PL
Help
Type your appointment number
4091 12__
1
1
2
2
3
4
5
6
7
8
9
Clear
0
Del
Back
3
Continue
Yard safety pictures, changing every 8 seconds

--- page 14 of 21 ---
K3  Your details
Driver, lobby kiosk   |   frame 720 x 1280 CSS px
1  Scan the barcode on the back of the licence, or type.
2  Mobile number for the door call. Optional at the kiosk.
3  Keyboard opens under the field in use.
4  Camera check, see ask A-18.
DockPass wireframes v6, 31 July 2026. Agreed for content and order of steps.
K3
STONY ISLAND
EN | ES | PL
Help
Your details
Hold the back of your licence to the reader, or type.
1
Name
Mobile number (optional)
2
On-screen keyboard
3
Trailer number
Camera
4
Continue
Yard safety pictures, changing every 8 seconds

--- page 15 of 21 ---
K4  Check and agree
Driver, lobby kiosk   |   frame 720 x 1280 CSS px
1  Shows site, appointment, order, start time, name, trailer.
2  Must be ticked.
3  Check in writes the arrival to Korvane.
DockPass wireframes v6, 31 July 2026. Agreed for content and order of steps.
K4
STONY ISLAND
EN | ES | PL
Help
Is this right?
Site: Bedford Park
1
Appointment: 40911204
Start: 06:30
Name: R. Salgado
Trailer: GL53188
2
I have read the yard safety rules
Change
Check in
3
Yard safety pictures, changing every 8 seconds

--- page 16 of 21 ---
K5  Checked in
Driver, lobby kiosk   |   frame 720 x 1280 CSS px
1  Slip prints by itself.
2  Returns to K1 after 10 seconds or on Done.
DockPass wireframes v6, 31 July 2026. Agreed for content and order of steps.
K5
STONY ISLAND
EN | ES | PL
Help
YOU ARE CHECKED IN
Take your slip.
Watch the display for your door.
1
Done
2
Yard safety pictures, changing every 8 seconds

--- page 17 of 21 ---
B1  Lobby display
Lobby display   |   frame 1920 x 1080 CSS px
1  Called trucks on the left, newest first.
2  Waiting trucks on the right, in order of arrival.
3  Clock and time of last update.
4  Nothing to touch. Read from up to 20 feet.
DockPass wireframes v6, 31 July 2026. Agreed for content and order of steps.
B1
BEDFORD PARK
10:04
3
GO TO DOOR
1
WAITING
2
40733918
GLFR
31
40733864
KTRN
08
40733902
PRRF
44
40733790
SBTZ
17
40733911
NWIF
22
40733921   HLCD
40733925   MWRX
40733930   KTRN
40733884   TRZK
40733935   LKSD
40733940   GLFR
40733877   DKOT
40733943   SBTZ

--- page 18 of 21 ---
G1  Today
Booth guard, tablet   |   frame 768 x 1024 CSS px
1  Search by trailer or appointment number.
2  Expected, In yard, Left.
3  Newest change first.
DockPass wireframes v6, 31 July 2026. Agreed for content and order of steps.
G1
STONY ISLAND
Booth: BDF-2
Help
Find a truck
1
Expected 211
2
In yard 38
Left 69
GL53188   40733918   GLFR   09:30
3
(no trailer yet)   40733921   HLCD   10:00
KT20114   40733925   KTRN   10:00
GL53188   40733918   GLFR   09:30
(no trailer yet)   40733921   HLCD   10:00
KT20114   40733925   KTRN   10:00
GL53188   40733918   GLFR   09:30
(no trailer yet)   40733921   HLCD   10:00
KT20114   40733925   KTRN   10:00

--- page 19 of 21 ---
G2  Truck
Booth guard, tablet   |   frame 768 x 1024 CSS px
1  Shows appointment, carrier, order, status, door.
2  Trailer and seal number can be corrected here.
3  Mark in. Does not check the driver in; the driver does that.
4  Mark out. Writes the departure.
5  Print gate pass.
DockPass wireframes v6, 31 July 2026. Agreed for content and order of steps.
G2
STONY ISLAND
Booth: BDF-2
Help
GL53188
Appointment 40733918
GLFR, outbound, frozen, 22 pallets
Status: complete   Door: 31
1
Trailer number
GL53188
2
Seal number
Mark in
3
Mark out
4
Print gate pass
5

--- page 20 of 21 ---
G3  Gate pass
Booth guard, tablet   |   frame 768 x 1024 CSS px
1  4 x 3 inch label: site, trailer, seal, appointment, time out, guard's initials, barcode
of the appointment number.
2  Print again.
3  If the printer does not answer: says so and shows the pass on screen for the
driver to photograph.
DockPass wireframes v6, 31 July 2026. Agreed for content and order of steps.
G3
STONY ISLAND
Booth: BDF-2
Help
GATE PASS
Bedford Park
Trailer GL53188   Seal 004417
Appointment 40733918
Out 11:42   Guard TR
| || ||| | || |||| | ||
1
Print again
2
Back to list
Printer not answering. Show this screen to the driver.
3

--- page 21 of 21 ---
W1  Public site page
Public   |   frame 1280 x 800 CSS px
1  One page for each of the five sites.
2  Truck entrance is not the street address. Show both.
3  Opening hours and holiday closures. Text kept by
Carrier Relations.
4  Link to driver check-in and to carrier sign-in.
DockPass wireframes v6, 31 July 2026. Agreed for content and order of steps.
W1
STONY ISLAND
EN | ES | PL
Help
Bedford Park cold storage
Map with truck entrance
2
6900 S. Lavergne Ave, Bedford Park, IL 60638
1
Open 24 hours, every day
3
Bring: appointment number, licence, vest
Driver check-in
4
Carrier sign-in
```

## DockPass\_workshop\_notes\_2026-08-05.docx

[Open the file](inputs/DockPass_workshop_notes_2026-08-05.docx) · Word document, 40 KB

#### DockPass requirements workshop: notes and asks

Wednesday 5 August 2026, 9:00 to 12:20, Bedford Park office, Room 2  
Notes: Alice Vandenberg. Circulated 7 August. No corrections received by 14 August.

Present: Mark Bennett (VP Operations, project sponsor), Tyler Matthews (Dock Operations Manager, Bedford Park), Monique Thomas (Carrier Relations), Emeka Nunez (Korvane administrator), Jose Bishop (Infrastructure), Victoria Okafor (Risk and Compliance), Piotr Payne (Facilities), Alice Vandenberg (Digital).

##### What DockPass is

One web site with four groups of users. Carrier office staff book dock appointments. Drivers check in when they reach the site, on their own phone or on a lobby kiosk, and are told which door to back into. Booth guards log trucks in and out on a tablet. Lobby displays show doors. It replaces phone and email booking, the paper sign-in sheet in the driver lobby, and the old GateLog tablet app. It sits in front of Korvane, our warehouse management system, and does not replace any part of it.

Today about three in five appointments are booked by phone or email and re-keyed by us. EDI carriers stay on EDI; those bookings reach Korvane without touching DockPass.

##### Fixed points

- Web site only. No native app for anyone. Mark: "Drivers see forty shippers a month. They will not install ours."

- Dock clerks assign doors in Korvane and nowhere else. They do not get a second screen. (Tyler, Emeka)

- Pilot at Cicero on Monday 11 January 2027. All five sites live by Monday 1 March 2027.

- The build is a fixed price from Wabansia Digital. Hosting and messaging run on Infrastructure's budget. For equipment the project has \$8,000 in total across the five sites. FY26 capital is closed and there is no more until July 2027. Anything bought has to fit inside that. Prices are on the inventory. (Mark)

- Kiosks: four of six are on the wall. The last two (Joliet, Benton Harbor) go up in September to the same drawing. (Piotr)

- Wireframes v6 are agreed for content and order of steps. They are not a layout specification.

##### Asks

Recorded as spoken, not yet assessed. M = the owner called it a must. W = would like.

###### Carrier office

| **No.** | **Owner** | **Ask**                                                                                                                                                 | **Rank** |
|---------|-----------|---------------------------------------------------------------------------------------------------------------------------------------------------------|----------|
| A-01    | Monique   | Carrier staff sign in with their own account. One person at each carrier can add and remove their colleagues without calling us.                        | M        |
| A-02    | Monique   | Book an appointment: site, inbound or outbound, our order number, temperature class, pallets, trailer type, date. Show only times that are really open. | M        |
| A-03    | Monique   | Change or cancel without calling, up to 4 hours before the start. Inside 4 hours they must call.                                                        | M        |
| A-04    | Monique   | Repeat a booking weekly for up to 8 weeks in one go.                                                                                                    | M        |
| A-05    | Monique   | Upload a spreadsheet of up to 50 bookings. The big brokers do this on Monday mornings and expect an answer for every line.                              | M        |
| A-06    | Monique   | Confirmation email with a calendar attachment and a QR code the driver can show at the kiosk.                                                           | M        |
| A-07    | Monique   | Each carrier sees its own on-time record for the last 90 days.                                                                                          | W        |
| A-08    | Monique   | Must work on any browser. Some of these offices are two people and an old PC.                                                                           | M        |
| A-09    | Monique   | Live chat with Carrier Relations.                                                                                                                       | W        |

###### Driver, on a phone

| **No.** | **Owner** | **Ask**                                                                                                                                                                | **Rank** |
|---------|-----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|
| A-10    | Tyler     | Driver checks in with the appointment number or the QR code. No account, no password.                                                                                  | M        |
| A-11    | Tyler     | When the truck comes within half a mile of the site, DockPass checks the driver in by itself. I do not want anyone poking at a phone while rolling through my yard.    | M        |
| A-12    | Mark      | Tell the driver his door with a browser notification. They are free. I do not want to pay for texts.                                                                   | M        |
| A-13    | Tyler     | English, Spanish and Polish for everything a driver sees.                                                                                                              | M        |
| A-14    | Tyler     | Drivers wait in the cab, not the lobby. They see whether they are waiting or called, with the screen off in a pocket if need be. Nobody should have to walk in to ask. | M        |
| A-15    | Tyler     | If a driver is more than 30 minutes late, check-in still works, but he is told the clerk will fit him in, and the clerk can see he is late.                            | M        |

###### Driver, at a kiosk

| **No.** | **Owner** | **Ask**                                                                                                                                                            | **Rank** |
|---------|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|
| A-16    | Tyler     | Same steps as the phone, for drivers who do not want to use one. Ninety seconds start to finish.                                                                   | M        |
| A-17    | Tyler     | Scan the barcode on the back of the licence to fill in the name.                                                                                                   | M        |
| A-18    | Tyler     | Use the kiosk camera to match the driver's face to his licence automatically and refuse check-in if it fails. We lost two loads to fictitious pickups this spring. | M        |
| A-19    | Monique   | Same header as every other page: logo left, language and Help top right, on every screen. People look for them there.                                              | M        |
| A-20    | Tyler     | Back to the start after 30 seconds without a touch, so the next man does not see the last man's details.                                                           | M        |
| A-21    | Tyler     | Print a slip with the appointment number and site map. No print dialog. No clicking OK.                                                                            | M        |
| A-22    | Jose      | The kiosks run Windows 10, and Windows 10 went out of support last October. Include the replacement of the operating system on all six in the scope.               | M        |

###### Lobby display

| **No.** | **Owner** | **Ask**                                                                          | **Rank** |
|---------|-----------|----------------------------------------------------------------------------------|----------|
| A-23    | Tyler     | The door shows on the lobby display within 10 seconds of the clerk assigning it. | M        |
| A-24    | Victoria  | No driver names on the display. Appointment number and carrier code only.        | M        |
| A-25    | Alice     | Built from the same Frostline components as everything else.                     | W        |

###### Booth guard

| **No.** | **Owner** | **Ask**                                                                                                              | **Rank** |
|---------|-----------|----------------------------------------------------------------------------------------------------------------------|----------|
| A-26    | Tyler     | Guard sees today's trucks for the site, finds one by trailer or appointment number, and marks it in or out.          | M        |
| A-27    | Tyler     | Gate pass prints from the tablet straight to the Bluetooth printer on the guard's belt, the way GateLog does it now. | M        |
| A-28    | Tyler     | Guard signs in once a shift, not once an hour.                                                                       | M        |

###### Across the site

| **No.** | **Owner** | **Ask**                                                                                                                   | **Rank** |
|---------|-----------|---------------------------------------------------------------------------------------------------------------------------|----------|
| A-29    | Emeka     | A check-in shows in Korvane at once, with driver name, trailer and phone number.                                          | M        |
| A-30    | Tyler     | Every time shown is the time on the wall clock at that site.                                                              | M        |
| A-31    | Tyler     | Works around the clock. Bedford Park never closes. Drivers must be able to check in even when Korvane is down.            | M        |
| A-32    | Monique   | Public page for each site: address, truck entrance, hours, what to bring. It should come up when someone searches for us. | M        |
| A-33    | Victoria  | Meets the web platform standard on accessibility, privacy and security.                                                   | M        |
| A-34    | Mark      | Weekly numbers: average wait from check-in to door, share of drivers on phone and on kiosk, no-shows by carrier.          | M        |
| A-35    | Tyler     | Keep every driver's details for seven years in case of a claim.                                                           | W        |

##### Said in the room, worth keeping

- Tyler: the bottleneck on the day is the wait for a door, not the check-in. A driver who misses his call blocks the door for everybody.

- Victoria: in 2023 we settled a complaint about texts sent to drivers who had never agreed to them. She has no objection to texts as such. She objects to texts without a record of consent.

- Mark: "If it costs a few hundred a month and saves an hour of door time, show me the number and I will look at it."

- Emeka: Korvane support will not entertain anything that writes to the database directly.

- Monique: many Polish-speaking drivers sign with the Polish spelling of their name and expect to see it.

- Piotr: moving a kiosk after it is up means an electrician and a painter. The price is on the inventory.

## IT-STD-014\_Web\_Platform\_Standard\_v3.2.docx

[Open the file](inputs/IT-STD-014_Web_Platform_Standard_v3.2.docx) · Word document, 39 KB

Stony Island Cold Storage Co. \| IT-STD-014 \| Version 3.2 \| Effective 1 February 2025 \| Owner: Infrastructure (Jose Bishop)  
Next review: February 2027

##### 1. Scope

1.1 This standard applies to every web site and browser-based screen the company runs or pays for, including screens on kiosks, tablets and wall displays.

1.2 Specifications given to outside developers must name products and versions. "Latest" is not a version.

##### 2. Hosting

2.1 Sites are hosted in the company's Microsoft Azure subscription, Central US region, on App Service for Linux, with Azure Database for PostgreSQL and Azure Front Door.

2.2 Three environments: development, staging and production. Staging holds no real driver or carrier data.

2.3 Azure has no inbound route into site networks. Site networks allow outbound connections on port 443 only. Equipment on a site network is not reachable from the internet and will not be made so.

##### 3. Software and languages

3.1 New sites use the following unless 3.3 applies.

| **Layer**                     | **Product and version**                 | **Language**          |
|-------------------------------|-----------------------------------------|-----------------------|
| Server application            | ASP.NET Core on .NET 8 (LTS)            | C# 12                 |
| Front end                     | Frostline UI 4                          | TypeScript, HTML, CSS |
| Front-end build               | Node.js 20 (LTS)                        | n/a                   |
| Database                      | PostgreSQL 14                           | SQL                   |
| Source control and deployment | GitHub Enterprise Cloud, GitHub Actions | YAML                  |
| Error and performance logging | Azure Application Insights              | n/a                   |

3.2 Server code is C#. Other server languages need an exception.

3.3 Every product version named in a specification must go on receiving security fixes from its maker, without a paid extension, for at least 12 months after the date the last site goes live. Where a version in 3.1 does not, the specification names a long-term support version of the same product that does. This is not an exception and needs no approval.

3.4 The same rule applies to operating systems on company computers and kiosks that run the site.

##### 4. Identity

4.1 Employees and guards sign in with Microsoft Entra ID (OpenID Connect, authorization code flow with PKCE). Session length is 12 hours on a managed device.

4.2 Outside business users sign in through Microsoft Entra External ID with email, password and a second factor.

4.3 Members of the public are not asked to create accounts.

##### 5. Transport and integration security

5.1 HTTPS only. TLS 1.2 is the minimum and stays enabled; TLS 1.3 is enabled where offered. HTTP requests are redirected. HSTS is set for one year.

5.2 Keys and passwords for other systems are held in Azure Key Vault and are used by servers only. No page, script or device holds one.

##### 6. Browsers

6.1 Sites support the current and previous major versions of Chrome, Edge, Safari and Firefox.

6.2 Where the people or devices that must use a site fall outside 6.1, the specification states what is supported instead, for which screens, and the evidence.

##### 7. Accessibility

7.1 WCAG 2.2 Level AA on every page.

7.2 Kiosks and any other fixed equipment operated by the public also meet the 2010 ADA Standards for Accessible Design, including reach. This covers everything the user has to touch, on the screen as well as around it.

##### 8. Privacy

8.1 Collect only what the task needs. State the purpose and the retention of each item.

8.2 Driver contact and identity details are deleted 13 months after the visit. The appointment itself stays in Korvane for seven years as the commercial record.

8.3 Licence images are not stored. Of the licence number, only the last four characters are stored.

8.4 Text messages are sent only where consent has been recorded, with the wording shown, date and time.

8.5 Any new category of personal data is agreed with Risk and Compliance before it is specified.

##### 9. Speed and search

9.1 Public and phone pages meet the "good" thresholds for Core Web Vitals at the 75th percentile.

9.2 Public pages can be indexed. Pages showing an appointment, a person or an account cannot.

##### 10. Exceptions

10.1 An exception is written into the specification with the reason and is approved by the Infrastructure manager and the project sponsor.

## Korvane\_Dock\_Yard\_API\_Integrator\_Guide.pdf

[Open the file](inputs/Korvane_Dock_Yard_API_Integrator_Guide.pdf) · PDF, 12 KB

```
--- page 1 of 5 ---
KV-API-DY-094-C
Page 1
Korvane WMS
Dock & Yard API: Integrator Guide
Document KV-API-DY-094-C
Covers releases 9.0 to 9.4
Where a feature depends on the release, the release is stated. If no release is given, the feature is in all of them.
Korvane Systems Corp.

--- page 2 of 5 ---
KV-API-DY-094-C
Page 2
1. Basics
The Dock & Yard API reads and writes dock appointments. It is served over HTTPS by the Korvane application
server. All requests and responses are JSON.
Item
Value
Base URL
https://<server>/kv/dy/v3
Sign-in
Header X-KV-Key. One key is issued per installation. Further keys cannot be issued.
Transport
HTTP/1.1 over TLS 1.2 or later
Cross-origin requests
Not supported. The server sends no CORS headers.
Character set
ISO-8859-1 (Latin-1) in all text fields. A character outside the set is stored as a question mark.
No error is returned.
Dates and times
Server local time, written YYYY-MM-DD HH:MM, with no zone or offset. There is no per-site time
setting. All sites are held on the server's clock.
1.1 Direct database access
Writing to Korvane tables from outside the application voids support.
1.2 Nightly maintenance
The API is stopped every night from 02:00 to 02:40 server time. Requests in that window receive 503. Nothing is
queued on the server; the caller must send again.
2. Limits
Limit
Value
Calls
60 in any 60 seconds, counted across the whole installation. Every request counts, including
those answered 304, 4xx and 5xx.
Over the limit
429, and every caller on the installation is refused for the next 60 seconds.
Page size
Default 25, maximum 50. From release 9.4, maximum 200.
Request body
64 KB
The call limit protects the transaction engine and is the same in every licence tier. It is not raised on request.
3. Appointments
3.1 The appointment record
Field
Type
Length
Notes
apptNo
integer
8
Set by Korvane.
site
text
3
Site code.
direction
text
3
IN or OUT.
orderNo
text
14
Purchase order (inbound) or shipment (outbound). Must exist in Korvane.
tempClass
text
3
FRZ, CLR or DRY.
pallets
integer
2
1 to 30.
trailerType
text
2
RF reefer, DV dry van, SB straight truck.
scac
text
4
Carrier code.
customerRef
text
20
Free for the caller. Searchable. Not checked for duplicates.

--- page 3 of 5 ---
KV-API-DY-094-C
Page 3
Field
Type
Length
Notes
schedStart
date-time
16
On the hour or half hour.
status
text
1
See 3.2.
door
text
4
Empty until assigned.
driverName
text
30
driverPhone
text
10
Digits only, US and Canada.
trailerNo
text
12
Letters and digits.
arrivedAt
date-time
16
Set by the caller on arrival.
doorAssignedAt
date-time
16
Set by Korvane.
departedAt
date-time
16
Set by the caller on departure.
note
text
80
Shown to the dock clerk on the yard screen.
3.2 Status
Code
Meaning
Set by
Can move to
S
Scheduled
Korvane, on create
A, X, N
A
Arrived, waiting for a door
Caller
D, X
D
Door assigned
Dock clerk
A (door withdrawn),
W
W
Working: truck on door, loading or unloading
Dock clerk
C
C
Complete
Dock clerk
none
X
Cancelled
Caller or clerk
none
N
No-show
Korvane, 4 hours after schedStart
if still S
A
A clerk may change a door while the status stays D. The change shows in the door field and in doorAssignedAt.
3.3 List appointments
GET /appointments?site=BDF&date=2025-11-18&page=1&pageSize=50
Parameter
Required
Notes
site
yes
One site.
date
yes
One date. Matches the date of schedStart.
page, pageSize
no
See section 2.
customerRef
no
Exact match.
status
no
One or more codes. From release 9.4. Ignored by earlier releases.
modifiedSince
no
From release 9.4. Ignored by earlier releases.
Returns every appointment for the site and date, whatever its status, in order of apptNo. The order cannot be
changed.
{
  "site": "BDF", "date": "2025-11-18", "page": 1, "pageSize": 50, "total": 318,
  "items": [
    { "apptNo": 40733918, "site": "BDF", "direction": "OUT", "orderNo": "SH-2297741",
      "tempClass": "FRZ", "pallets": 22, "trailerType": "RF", "scac": "GLFR",
      "customerRef": "", "schedStart": "2025-11-18 09:30", "status": "D", "door": "31",
      "driverName": "R SALGADO", "driverPhone": "7735550119", "trailerNo": "GL53188",

--- page 4 of 5 ---
KV-API-DY-094-C
Page 4
      "arrivedAt": "2025-11-18 09:21", "doorAssignedAt": "2025-11-18 10:04",
      "departedAt": "", "note": "" } ]
}
3.4 Read one appointment
GET /appointments/{apptNo}
Returns the record in 3.1, or 404. One appointment per call.
3.5 Open times
GET /slots?site=BDF&date=2026-02-10&direction=IN&tempClass=FRZ&pallets=22
Returns the start times that can be booked on one date. Korvane applies dock rules, door types and labour
plans; the caller does not need to know them. A time returned is not held. It can be gone by the time it is booked.
{ "site": "BDF", "date": "2026-02-10", "open": ["2026-02-10 06:00", "2026-02-10 06:30"] }
3.6 Create an appointment
POST /appointments
{ "site": "BDF", "direction": "IN", "orderNo": "PO-1184420", "tempClass": "FRZ",
  "pallets": 22, "trailerType": "RF", "scac": "KTRN", "customerRef": "",
  "schedStart": "2026-02-10 06:30" }
Creates one appointment. There is no batch form and no repeating form. The call is not idempotent: if the
answer is lost and the request is sent again, two appointments are created.
3.7 Change an appointment
PATCH /appointments/40733918
{ "status": "A", "arrivedAt": "2026-02-10 06:12", "driverName": "R SALGADO",
  "driverPhone": "7735550119", "trailerNo": "GL53188", "note": "" }
Send only the fields that change. To reschedule, send schedStart. To cancel, send status X. The caller cannot
set D, W or C.
4. Answers
Code
Meaning
Body
200, 201
Done
The record
400
A field failed its check
{"field": "...", "reason": "..."}
404
No such appointment or order
409 SLOT_TAKEN
The time has gone
Up to three nearest open times
409 STATE
The status move is not allowed
Current status
429
Call limit reached. See section 2.
Retry-After: 60
503
Stopped or restarting
Typical answer times on recommended hardware: list 400 to 900 ms for a page of 50; single read 80 ms; create
and change 250 ms.
5. Events
From release 9.4. Korvane can send a signed HTTPS POST to one address each time the status or door of an
appointment changes. Events arrive within two seconds. Earlier releases have no means of notifying another
system; the caller must read.

--- page 5 of 5 ---
KV-API-DY-094-C
Page 5
{ "event": "appointment.door", "apptNo": 40733918, "site": "BDF", "status": "D",
  "door": "31", "at": "2025-11-18 10:04" }
6. Good practice
Keep the key on a server. Keep track of your own call rate; the API does not report how much of the limit is left.
Wait at least 60 seconds after a 429. Set customerRef on every create so that you can find it again.
7. Change history
Release
Change
9.0
Version 3 of the API. Slots added.
9.1
N can move to A.
9.2
trailerType added.
9.3
Yard map screens. No API change.
9.4
Events. status and modifiedSince filters. Page size up to 200.
```

## Trellis\_K43-P\_datasheet.pdf

[Open the file](inputs/Trellis_K43-P_datasheet.pdf) · PDF, 3 KB

```
Trellis K43-P
Wall-mounted 43-inch portrait self-service kiosk
Data sheet TK-K43P-DS rev. F, March 2026
Display and touch
Item
Value
Panel
42.5 in diagonal, IPS, 700 cd/m², optically bonded, anti-glare
Resolution
2160 x 3840 (portrait)
Active area
529.4 mm wide x 941.2 mm high
Touch
Projected capacitive, 10 points, works with thin and leather work gloves
Touch area
Same as active area
Enclosure
Item
Value
Overall size
640 mm wide x 1 320 mm high x 98 mm deep
Bottom edge of enclosure to bottom edge of active area
241 mm
Bottom edge of enclosure to centre of scanner window
118 mm
Bottom edge of enclosure to centre of slip outlet
74 mm
Top edge of active area to centre of camera
62 mm
Mounting
Steel wall frame, four M10 anchors. Height is fixed once the
frame is anchored.
Finish
Powder coat RAL 7016
Computer and peripherals
Item
Value
Computer
Intel Core i5-1335UE, 16 GB, 256 GB SSD, TPM 2.0
Operating systems offered
Windows 10 IoT Enterprise LTSC 2021; Windows 11 IoT Enterprise LTSC 2024
Scanner
2D imager: QR, Data Matrix, PDF417, Code 128. USB. Acts as a keyboard and ends
each scan with Enter. Prefix and suffix can be set.
Printer
80 mm direct thermal, auto-cutter, 203 dpi, printable width 72 mm. USB. Windows driver
supplied; set as default printer.
Camera
1080p, USB, UVC. Physical shutter.
Audio
2 x 5 W speakers; 3.5 mm headphone socket beside scanner window
Network
Gigabit Ethernet; Wi-Fi 6E
Power
100-240 V, 140 W typical
Operating temperature
0 to 40 °C
Service
Three-year parts warranty. The image on each unit is supplied by the customer. Trellis Kiosk Works, Elk Grove
Village, IL.
```

## frostline-ui\_README.md

[Open the file](inputs/frostline-ui_README.md) · text, 2 KB

# Frostline UI

Stony Island Cold Storage design system. Maintained by Digital (alice.vandenberg@stonyislandcold.com).

Current release: **4.2.0** (9 June 2026)

## What it is

React components and design tokens for company web sites. Styling is Tailwind CSS utility classes compiled by the Vite plugin. Components ship as ES modules. We do not ship polyfills or a legacy build.

```json
{
  "name": "@sics/frostline-ui",
  "version": "4.2.0",
  "type": "module",
  "peerDependencies": { "react": "^19.1.0", "react-dom": "^19.1.0" },
  "dependencies": {
    "tailwindcss": "^4.1.8",
    "@tailwindcss/vite": "^4.1.8",
    "i18next": "^25.2.0"
  },
  "devDependencies": { "typescript": "~5.8.3", "vite": "^7.0.0" }
}
```

## Breakpoints (CSS px, min-width)

| Name | Width | Layout |
|---|---|---|
| base | 0 | One column, sticky header |
| md | 768 | Two columns |
| lg | 1024 | Two columns, side navigation |
| xl | 1280 | Max content width 1200 |

## Tokens

| Token | Value | Use |
|---|---|---|
| `--ink` | `#14252F` | Text |
| `--paper` | `#FFFFFF` | Background |
| `--frost` | `#E4EEF3` | Panels |
| `--lake` | `#0B5C7D` | Primary buttons, links |
| `--signal` | `#F2A900` | Called / attention. Never with white text. |
| `--stop` | `#B3261E` | Errors |
| `--ok` | `#1E7A46` | Done |
| Type | Public Sans 400, 600, 800 | Base 16 px, line height 1.5 |
| Space | 4 px steps | |
| Radius | 6 px | |

## Components

| Component | Notes |
|---|---|
| `SiteHeader` | Logo left; language menu and Help right. Fixed to the top of the viewport, 72 px high. No other position. |
| `Button` | 44 px high (`md`), 56 px (`lg`). Primary, secondary, danger. |
| `TextField`, `SelectField`, `DateField` | Label above, hint below label, error below field. 44 px high. |
| `NumberPad` | 3 x 4 keys, 72 px keys, 8 px gaps. |
| `ScreenKeyboard` | Full width of container, 5 rows, 288 px high. Opens directly below the active field. |
| `StatusBadge` | Colour plus word. Never colour alone. |
| `DataTable` | Sorts, pages at 25 rows, collapses to cards below `md`. |
| `Toast`, `Dialog` | Dialog traps focus. |

## Changes

- **4.2.0** NumberPad added for DockPass.
- **4.0.0** Moved from Tailwind 3 to Tailwind 4 and from React 18 to 19. 3.x is archived and gets no fixes.

## korvane\_appointments\_2025-11-03\_to\_11-22.csv

[Open the file](inputs/korvane_appointments_2025-11-03_to_11-22.csv) · CSV table, 1.7 MB

| appt\_no | site | booked\_at | sched\_start | direction | temp\_class | pallets | scac | booked\_by | arrived\_at | door\_assigned\_at | departed\_at | final\_status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 40712506 | CIC | 2025-10-29 16:18 | 2025-11-03 00:00 | IN | FRZ | 15 | NWIF | EDI | 2025-11-02 23:32 | 2025-11-03 00:04 | 2025-11-03 01:06 | C |
| 40711891 | JOL | 2025-10-27 16:40 | 2025-11-03 00:00 | OUT | FRZ | 25 | ARBX | PHONE | 2025-11-02 23:44 | 2025-11-03 00:07 | 2025-11-03 01:52 | C |
| 40715862 | JOL | 2025-11-01 13:52 | 2025-11-03 00:00 | IN | FRZ | 23 | PRRF | PHONE | 2025-11-02 23:51 | 2025-11-03 00:18 | 2025-11-03 01:51 | C |
| 40713091 | BDF | 2025-10-30 16:20 | 2025-11-03 00:30 | OUT | CLR | 6 | MWRX | EMAIL | 2025-11-03 00:13 | 2025-11-03 00:57 | 2025-11-03 01:41 | C |
| 40713581 | BDF | 2025-10-31 11:40 | 2025-11-03 00:30 | IN | FRZ | 24 | ARBX | EMAIL | 2025-11-02 23:59 | 2025-11-03 00:28 | 2025-11-03 01:49 | C |
| 40715530 | CIC | 2025-11-01 12:10 | 2025-11-03 00:30 | OUT | FRZ | 24 | JOLX | EDI | 2025-11-03 00:47 | 2025-11-03 01:10 | 2025-11-03 02:27 | C |
| 40714800 | JOL | 2025-11-01 09:24 | 2025-11-03 00:30 | IN | CLR | 3 | WOLV | EDI | 2025-11-03 00:15 | 2025-11-03 01:17 | 2025-11-03 01:50 | C |
| 40712243 | BDF | 2025-10-29 08:59 | 2025-11-03 01:00 | OUT | CLR | 18 | PRRF | PHONE | 2025-11-03 01:26 | 2025-11-03 03:18 | 2025-11-03 04:46 | C |
| 40714365 | BDF | 2025-11-01 08:08 | 2025-11-03 01:00 | IN | FRZ | 19 | WOLV | EDI | 2025-11-03 00:45 | 2025-11-03 00:59 | 2025-11-03 02:09 | C |
| 40714689 | BDF | 2025-11-01 09:03 | 2025-11-03 01:00 | IN | FRZ | 22 | ARBX | EDI | 2025-11-03 00:52 | 2025-11-03 01:34 | 2025-11-03 03:00 | C |
| 40715312 | BDF | 2025-11-01 11:02 | 2025-11-03 01:00 | OUT | CLR | 26 | LKSD | PHONE | 2025-11-03 00:57 | 2025-11-03 01:18 | 2025-11-03 03:07 | C |
| 40714233 | CIC | 2025-11-01 07:33 | 2025-11-03 01:00 | IN | FRZ | 21 | FXRV | PHONE | 2025-11-03 01:26 | 2025-11-03 02:00 | 2025-11-03 04:00 | C |
| 40714628 | CIC | 2025-11-01 08:53 | 2025-11-03 01:00 | OUT | CLR | 9 | ARBX | EDI |   |   |   | X |
| 40712977 | JOL | 2025-10-30 14:09 | 2025-11-03 01:00 | OUT | FRZ | 26 | ARBX | EMAIL | 2025-11-03 00:32 | 2025-11-03 01:17 | 2025-11-03 03:03 | C |
| 40712990 | JOL | 2025-10-30 14:19 | 2025-11-03 01:00 | IN | CLR | 12 | CHRL | EMAIL | 2025-11-03 00:30 | 2025-11-03 01:02 | 2025-11-03 01:44 | C |
| 40712866 | BDF | 2025-10-30 11:55 | 2025-11-03 01:30 | OUT | FRZ | 22 | ARBX | EDI | 2025-11-03 01:30 | 2025-11-03 01:42 | 2025-11-03 03:33 | C |
| 40712170 | CIC | 2025-10-29 07:11 | 2025-11-03 01:30 | IN | DRY | 16 | HLCD | PHONE | 2025-11-03 01:14 | 2025-11-03 01:58 | 2025-11-03 03:23 | C |
| 40715531 | BDF | 2025-11-01 12:10 | 2025-11-03 02:00 | IN | CLR | 5 | PRRF | EDI | 2025-11-03 02:09 | 2025-11-03 02:29 | 2025-11-03 03:24 | C |
| 40712238 | JOL | 2025-10-29 08:56 | 2025-11-03 02:00 | IN | FRZ | 15 | SBTZ | EDI | 2025-11-03 02:20 | 2025-11-03 02:59 | 2025-11-03 04:16 | C |
| 40714515 | JOL | 2025-11-01 08:32 | 2025-11-03 02:00 | OUT | FRZ | 24 | WOLV | PHONE | 2025-11-03 02:49 | 2025-11-03 03:20 | 2025-11-03 05:02 | C |
| 40712213 | BDF | 2025-10-29 08:14 | 2025-11-03 02:30 | IN | FRZ | 24 | LKSD | EDI | 2025-11-03 02:00 | 2025-11-03 02:49 | 2025-11-03 04:03 | C |
| 40713317 | BDF | 2025-10-31 08:51 | 2025-11-03 02:30 | OUT | FRZ | 24 | SNDZ | EMAIL | 2025-11-03 03:05 | 2025-11-03 03:19 | 2025-11-03 04:24 | C |
| 40713526 | CIC | 2025-10-31 11:19 | 2025-11-03 02:30 | IN | FRZ | 7 | MWRX | EMAIL | 2025-11-03 02:34 | 2025-11-03 03:03 | 2025-11-03 03:47 | C |
| 40715139 | CIC | 2025-11-01 10:26 | 2025-11-03 02:30 | OUT | FRZ | 21 | MRTL | EDI | 2025-11-03 02:03 | 2025-11-03 02:36 | 2025-11-03 03:46 | C |
| 40712854 | JOL | 2025-10-30 11:44 | 2025-11-03 02:30 | IN | FRZ | 25 | ARBX | PHONE | 2025-11-03 02:02 | 2025-11-03 03:15 | 2025-11-03 04:26 | C |
| 40713503 | JOL | 2025-10-31 10:50 | 2025-11-03 02:30 | IN | FRZ | 20 | SBTZ | EDI | 2025-11-03 01:53 | 2025-11-03 02:16 | 2025-11-03 03:09 | C |
| 40714136 | JOL | 2025-11-01 07:09 | 2025-11-03 02:30 | IN | FRZ | 3 | RDGY | PHONE | 2025-11-03 02:45 | 2025-11-03 03:53 | 2025-11-03 04:31 | C |
| 40714147 | BDF | 2025-11-01 07:13 | 2025-11-03 03:00 | OUT | FRZ | 12 | QCFT | EMAIL | 2025-11-03 03:01 | 2025-11-03 03:26 | 2025-11-03 04:11 | C |
| 40715427 | BDF | 2025-11-01 11:33 | 2025-11-03 03:00 | OUT | FRZ | 26 | ARBX | PHONE | 2025-11-03 03:04 | 2025-11-03 03:26 | 2025-11-03 04:41 | C |
| 40715882 | BDF | 2025-11-01 13:58 | 2025-11-03 03:00 | IN | CLR | 11 | JOLX | PHONE | 2025-11-03 02:43 | 2025-11-03 03:13 | 2025-11-03 04:01 | C |
| 40711936 | CIC | 2025-10-28 08:03 | 2025-11-03 03:00 | OUT | CLR | 25 | MWRX | EMAIL | 2025-11-03 03:09 | 2025-11-03 04:52 | 2025-11-03 06:48 | C |
| 40714072 | CIC | 2025-11-01 06:34 | 2025-11-03 03:00 | IN | CLR | 15 | DKOT | PHONE | 2025-11-03 03:14 | 2025-11-03 03:50 | 2025-11-03 05:12 | C |
| 40712038 | JOL | 2025-10-28 12:24 | 2025-11-03 03:00 | OUT | FRZ | 19 | TRZK | EMAIL | 2025-11-03 02:51 | 2025-11-03 03:27 | 2025-11-03 04:24 | C |
| 40712483 | JOL | 2025-10-29 15:42 | 2025-11-03 03:00 | OUT | CLR | 23 | PRRF | PHONE | 2025-11-03 03:19 | 2025-11-03 04:07 | 2025-11-03 05:20 | C |
| 40713102 | JOL | 2025-10-30 16:43 | 2025-11-03 03:00 | OUT | CLR | 8 | SNDZ | PHONE | 2025-11-03 02:48 | 2025-11-03 04:15 | 2025-11-03 05:12 | C |
| 40713770 | JOL | 2025-10-31 14:36 | 2025-11-03 03:00 | IN | FRZ | 21 | HLCD | EDI | 2025-11-03 02:44 | 2025-11-03 03:23 | 2025-11-03 04:41 | C |
| 40712093 | BDF | 2025-10-28 14:31 | 2025-11-03 03:30 | IN | DRY | 25 | HLCD | PHONE | 2025-11-03 03:28 | 2025-11-03 04:57 | 2025-11-03 06:29 | C |
| 40712402 | BDF | 2025-10-29 13:27 | 2025-11-03 03:30 | OUT | FRZ | 15 | SBTZ | EDI | 2025-11-03 02:38 | 2025-11-03 02:58 | 2025-11-03 03:58 | C |
| 40712746 | BDF | 2025-10-30 10:15 | 2025-11-03 03:30 | IN | FRZ | 9 | ARBX | EDI | 2025-11-03 03:04 | 2025-11-03 03:19 | 2025-11-03 04:15 | C |
| 40713514 | BDF | 2025-10-31 10:58 | 2025-11-03 03:30 | IN | FRZ | 17 | UPSW | PHONE | 2025-11-03 03:16 | 2025-11-03 03:40 | 2025-11-03 04:40 | C |
| 40715350 | BDF | 2025-11-01 11:13 | 2025-11-03 03:30 | OUT | FRZ | 21 | MWRX | EDI | 2025-11-03 03:18 | 2025-11-03 03:57 | 2025-11-03 05:21 | C |
| 40713084 | CIC | 2025-10-30 16:02 | 2025-11-03 03:30 | IN | CLR | 5 | GLFR | EDI | 2025-11-03 03:25 | 2025-11-03 04:04 | 2025-11-03 04:31 | C |
| 40713919 | CIC | 2025-10-31 16:14 | 2025-11-03 03:30 | OUT | CLR | 26 | NWIF | PHONE | 2025-11-03 03:55 | 2025-11-03 06:00 | 2025-11-03 07:28 | C |
| 40712341 | JOL | 2025-10-29 11:33 | 2025-11-03 03:30 | OUT | FRZ | 3 | MRTL | PHONE | 2025-11-03 02:59 | 2025-11-03 03:27 | 2025-11-03 03:57 | C |
| 40711999 | BDF | 2025-10-28 10:06 | 2025-11-03 04:00 | IN | FRZ | 5 | MRTL | PHONE | 2025-11-03 04:32 | 2025-11-03 04:59 | 2025-11-03 05:32 | C |
| 40712102 | BDF | 2025-10-28 15:17 | 2025-11-03 04:00 | OUT | CLR | 25 | SBTZ | EMAIL | 2025-11-03 03:30 | 2025-11-03 03:46 | 2025-11-03 05:24 | C |
| 40713372 | BDF | 2025-10-31 09:28 | 2025-11-03 04:00 | IN | FRZ | 8 | FXRV | EMAIL | 2025-11-03 03:42 | 2025-11-03 04:06 | 2025-11-03 05:00 | C |
| 40712618 | CIC | 2025-10-30 08:25 | 2025-11-03 04:00 | IN | FRZ | 20 | NWIF | EMAIL | 2025-11-03 04:43 | 2025-11-03 04:58 | 2025-11-03 06:16 | C |
| 40714543 | JOL | 2025-11-01 08:38 | 2025-11-03 04:00 | OUT | FRZ | 17 | WOLV | PHONE | 2025-11-03 04:33 | 2025-11-03 05:14 | 2025-11-03 06:25 | C |
| 40712227 | BDF | 2025-10-29 08:35 | 2025-11-03 04:30 | IN | CLR | 22 | GLFR | EDI | 2025-11-03 04:15 | 2025-11-03 04:40 | 2025-11-03 05:56 | C |
| 40712479 | BDF | 2025-10-29 15:32 | 2025-11-03 04:30 | OUT | FRZ | 1 | LKSD | EDI | 2025-11-03 04:33 | 2025-11-03 05:06 | 2025-11-03 05:43 | C |
| 40712836 | BDF | 2025-10-30 11:25 | 2025-11-03 04:30 | OUT | DRY | 16 | SBTZ | PHONE | 2025-11-03 04:15 | 2025-11-03 04:58 | 2025-11-03 05:56 | C |
| 40714778 | BDF | 2025-11-01 09:20 | 2025-11-03 04:30 | IN | CLR | 25 | RDGY | PHONE | 2025-11-03 04:32 | 2025-11-03 05:19 | 2025-11-03 06:58 | C |
| 40715054 | BDF | 2025-11-01 10:12 | 2025-11-03 04:30 | IN | FRZ | 8 | ARBX | EDI |   |   |   | X |
| 40715078 | BDF | 2025-11-01 10:17 | 2025-11-03 04:30 | IN | FRZ | 25 | RDGY | PHONE | 2025-11-03 04:37 | 2025-11-03 05:09 | 2025-11-03 06:47 | C |
| 40715612 | BDF | 2025-11-01 12:38 | 2025-11-03 04:30 | OUT | CLR | 23 | PRRF | EMAIL | 2025-11-03 04:48 | 2025-11-03 05:21 | 2025-11-03 07:14 | C |
| 40715892 | BDF | 2025-11-01 13:59 | 2025-11-03 04:30 | OUT | CLR | 6 | RDGY | PHONE | 2025-11-03 04:10 | 2025-11-03 04:54 | 2025-11-03 05:41 | C |
| 40715986 | BDF | 2025-11-01 14:14 | 2025-11-03 04:30 | OUT | FRZ | 8 | TRZK | PHONE | 2025-11-03 04:25 | 2025-11-03 04:58 | 2025-11-03 05:41 | C |
| 40713107 | CIC | 2025-10-30 16:57 | 2025-11-03 04:30 | IN | CLR | 2 | GLFR | EMAIL | 2025-11-03 03:33 | 2025-11-03 03:54 | 2025-11-03 04:27 | C |

… (14,772 more rows in the original file)

## site\_equipment\_inventory\_2026-08-11.xlsx

[Open the file](inputs/site_equipment_inventory_2026-08-11.xlsx) · Excel workbook, 11 KB

**Sheet: Sites**

| Sites (checked 11 Aug 2026, J. Bishop) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Code | Site | Address | Dock doors | Open (local clock) | Driver lobby network | Yard phone signal | Dock office phone |
| CIC | Cicero | 5218 W. 31st St, Cicero, IL 60804 | 38 | 24 hours, Mon-Sat | Wired + staff Wi-Fi | LTE/5G good | 708-555-0142 |
| BDF | Bedford Park | 6900 S. Lavergne Ave, Bedford Park, IL 60638 | 54 | 24 hours, every day | Wired + staff Wi-Fi | LTE/5G good | 708-555-0117 |
| PUL | Pullman | 11140 S. Langley Ave, Chicago, IL 60628 | 22 | 05:00-22:00, Mon-Sat | Wired + staff Wi-Fi | LTE fair, weak on north side | 773-555-0186 |
| JOL | Joliet | 2405 Millsdale Rd, Joliet, IL 60436 | 46 | 24 hours, Mon-Sat | Wired + staff Wi-Fi | LTE/5G good | 815-555-0129 |
| BEN | Benton Harbor | 1480 Yore Ave, Benton Harbor, MI 49022 | 16 | 06:00-18:00, Mon-Sat | Wired + staff Wi-Fi | LTE good | 269-555-0164 |

**Sheet: Equipment**

| Equipment that touches DockPass, all sites (audited 3-11 Aug 2026) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Tag | Site | Use | Make and model | Operating system | Browser | Settings and notes | Status |
| KSK-01 | CIC | Lobby kiosk | Trellis K43-P | Windows 10 IoT Enterprise LTSC 2021, 21H2, build 19044 | Edge 150, assigned access (kiosk), full screen | Portrait. Display scale 300%. Browser zoom 100%. | On wall 14 Jul 2026 |
| KSK-02 | BDF | Lobby kiosk | Trellis K43-P | Windows 10 IoT Enterprise LTSC 2021, 21H2, build 19044 | Edge 150, assigned access (kiosk), full screen | Portrait. Display scale 300%. Browser zoom 100%. | On wall 16 Jul 2026 |
| KSK-03 | BDF | Lobby kiosk | Trellis K43-P | Windows 10 IoT Enterprise LTSC 2021, 21H2, build 19044 | Edge 150, assigned access (kiosk), full screen | Portrait. Display scale 300%. Browser zoom 100%. | On wall 16 Jul 2026 |
| KSK-04 | PUL | Lobby kiosk | Trellis K43-P | Windows 10 IoT Enterprise LTSC 2021, 21H2, build 19044 | Edge 150, assigned access (kiosk), full screen | Portrait. Display scale 300%. Browser zoom 100%. | On wall 21 Jul 2026 |
| KSK-05 | JOL | Lobby kiosk | Trellis K43-P | Windows 10 IoT Enterprise LTSC 2021, 21H2, build 19044 | Edge 150, assigned access (kiosk), full screen | Portrait. Display scale 300%. Browser zoom 100%. | In crate, due Sept 2026 |
| KSK-06 | BEN | Lobby kiosk | Trellis K43-P | Windows 10 IoT Enterprise LTSC 2021, 21H2, build 19044 | Edge 150, assigned access (kiosk), full screen | Portrait. Display scale 300%. Browser zoom 100%. | In crate, due Sept 2026 |
| DSP-01 | CIC | Lobby display | LG 49" signage | webOS Signage 4.1 | Built-in, opens one URL at power-on. Identifies as: Mozilla/5.0 (Web0S; Linux/SmartTV) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/53.0.2785.34 Safari/537.36 WebAppManager | Landscape 1920 x 1080, scale 100%. Firmware current. | In use |
| DSP-02 | CIC | Lobby display | LG 49" signage | webOS Signage 4.1 | Built-in, opens one URL at power-on. Identifies as: Mozilla/5.0 (Web0S; Linux/SmartTV) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/53.0.2785.34 Safari/537.36 WebAppManager | Landscape 1920 x 1080, scale 100%. Firmware current. | In use |
| DSP-03 | BDF | Lobby display | LG 49" signage | webOS Signage 4.1 | Built-in, opens one URL at power-on. Identifies as: Mozilla/5.0 (Web0S; Linux/SmartTV) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/53.0.2785.34 Safari/537.36 WebAppManager | Landscape 1920 x 1080, scale 100%. Firmware current. | In use |
| DSP-04 | BDF | Lobby display | LG 49" signage | webOS Signage 4.1 | Built-in, opens one URL at power-on. Identifies as: Mozilla/5.0 (Web0S; Linux/SmartTV) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/53.0.2785.34 Safari/537.36 WebAppManager | Landscape 1920 x 1080, scale 100%. Firmware current. | In use |
| DSP-05 | BDF | Lobby display | LG 49" signage | webOS Signage 6.0 | Built-in, opens one URL at power-on. Identifies as: Mozilla/5.0 (Web0S; Linux/SmartTV) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/79.0.3945.79 Safari/537.36 WebAppManager | Landscape 1920 x 1080, scale 100%. Firmware current. | In use |
| DSP-06 | PUL | Lobby display | LG 49" signage | webOS Signage 4.1 | Built-in, opens one URL at power-on. Identifies as: Mozilla/5.0 (Web0S; Linux/SmartTV) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/53.0.2785.34 Safari/537.36 WebAppManager | Landscape 1920 x 1080, scale 100%. Firmware current. | In use |
| DSP-07 | JOL | Lobby display | LG 49" signage | webOS Signage 6.0 | Built-in, opens one URL at power-on. Identifies as: Mozilla/5.0 (Web0S; Linux/SmartTV) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/79.0.3945.79 Safari/537.36 WebAppManager | Landscape 1920 x 1080, scale 100%. Firmware current. | In use |
| DSP-08 | BEN | Lobby display | LG 49" signage | webOS Signage 4.1 | Built-in, opens one URL at power-on. Identifies as: Mozilla/5.0 (Web0S; Linux/SmartTV) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/53.0.2785.34 Safari/537.36 WebAppManager | Landscape 1920 x 1080, scale 100%. Firmware current. | In use |
| TAB-01 | CIC | Booth tablet | Apple iPad, model A2602 | iPadOS 18.7.1 | Safari | Managed. Safari is the only browser allowed. Runs GateLog. | In use |
| TAB-02 | CIC | Booth tablet | Apple iPad, model A1822 | iPadOS 16.7.11 | Safari | Managed. Safari is the only browser allowed. Runs GateLog. | In use |
| TAB-03 | BDF | Booth tablet | Apple iPad, model A1566 | iPadOS 15.8.4 | Safari | Managed. Safari is the only browser allowed. Runs GateLog. | In use |
| TAB-04 | BDF | Booth tablet | Apple iPad, model A1566 | iPadOS 15.8.4 | Safari | Managed. Safari is the only browser allowed. Runs GateLog. | In use |
| TAB-05 | BDF | Booth tablet | Apple iPad, model A2602 | iPadOS 18.7.1 | Safari | Managed. Safari is the only browser allowed. Runs GateLog. | In use |
| TAB-06 | PUL | Booth tablet | Apple iPad, model A1566 | iPadOS 15.8.4 | Safari | Managed. Safari is the only browser allowed. Runs GateLog. | In use |
| TAB-07 | JOL | Booth tablet | Apple iPad, model A2602 | iPadOS 18.7.1 | Safari | Managed. Safari is the only browser allowed. Runs GateLog. | In use |
| TAB-08 | JOL | Booth tablet | Apple iPad, model A1822 | iPadOS 16.7.11 | Safari | Managed. Safari is the only browser allowed. Runs GateLog. | In use |
| TAB-09 | BEN | Booth tablet | Apple iPad, model A1566 | iPadOS 15.8.4 | Safari | Managed. Safari is the only browser allowed. Runs GateLog. | In use |
| PRT-01 | CIC | Booth belt printer | Zebra ZQ630 Plus, ZPL | Link-OS | n/a | Radio: Bluetooth and Wi-Fi. Wi-Fi not yet joined to site network. | In use |
| PRT-02 | CIC | Booth belt printer | Zebra ZQ630 Plus, ZPL | Link-OS | n/a | Radio: Bluetooth only. No Wi-Fi module; cannot be added. | In use |
| PRT-03 | BDF | Booth belt printer | Zebra ZQ630 Plus, ZPL | Link-OS | n/a | Radio: Bluetooth and Wi-Fi. Wi-Fi not yet joined to site network. | In use |
| PRT-04 | BDF | Booth belt printer | Zebra ZQ630 Plus, ZPL | Link-OS | n/a | Radio: Bluetooth and Wi-Fi. Wi-Fi not yet joined to site network. | In use |
| PRT-05 | BDF | Booth belt printer | Zebra ZQ630 Plus, ZPL | Link-OS | n/a | Radio: Bluetooth and Wi-Fi. Wi-Fi not yet joined to site network. | In use |
| PRT-06 | PUL | Booth belt printer | Zebra ZQ630 Plus, ZPL | Link-OS | n/a | Radio: Bluetooth and Wi-Fi. Wi-Fi not yet joined to site network. | In use |
| PRT-07 | JOL | Booth belt printer | Zebra ZQ630 Plus, ZPL | Link-OS | n/a | Radio: Bluetooth and Wi-Fi. Wi-Fi not yet joined to site network. | In use |
| PRT-08 | JOL | Booth belt printer | Zebra ZQ630 Plus, ZPL | Link-OS | n/a | Radio: Bluetooth only. No Wi-Fi module; cannot be added. | In use |
| PRT-09 | BEN | Booth belt printer | Zebra ZQ630 Plus, ZPL | Link-OS | n/a | Radio: Bluetooth only. No Wi-Fi module; cannot be added. | In use |
| SRV-CIC | CIC | Site print server | Dell PowerEdge T360 | Windows Server 2022 | n/a | Reaches every printer on the site network. Outbound 443 only. | In use |
| SRV-BDF | BDF | Site print server | Dell PowerEdge T360 | Windows Server 2022 | n/a | Reaches every printer on the site network. Outbound 443 only. | In use |
| SRV-PUL | PUL | Site print server | Dell PowerEdge T360 | Windows Server 2022 | n/a | Reaches every printer on the site network. Outbound 443 only. | In use |
| SRV-JOL | JOL | Site print server | Dell PowerEdge T360 | Windows Server 2022 | n/a | Reaches every printer on the site network. Outbound 443 only. | In use |
| SRV-BEN | BEN | Site print server | Dell PowerEdge T360 | Windows Server 2022 | n/a | Reaches every printer on the site network. Outbound 443 only. | In use |
| (38 PCs) | all | Dock office PC | Dell OptiPlex, various | Windows 11 Enterprise 24H2 | Edge 150, Chrome 150 | Runs the Korvane client. Not a DockPass device. | In use |

**Sheet: Systems**

| Systems DockPass will touch |   |   |   |   |
|---|---|---|---|---|
| System | Version and place | Connection | Notes | Contact |
| Korvane WMS | 9.2.6, on our server in the Bedford Park data room. Server clock is Chicago time. | REST over HTTPS through the Azure private link | One installation, one API key, serves all five sites. Upgrade to 9.4 is planned for August 2027. | Emeka Nunez |
| EDI bridge | In house | Uses the same Korvane API key | Takes up to 12 API calls a minute on weekdays. Carriers on EDI expect an answer inside their window, so this share is not available to anyone else. | Emeka Nunez |
| Text messaging | Twilio, company account | REST over HTTPS | Used for IT on-call alerts only, from one 312 number. Nothing registered for messages to the public. | Jose Bishop |
| Email sending | Azure Communication Services | REST over HTTPS | Sending domain notify.stonyislandcold.com is verified. | Jose Bishop |
| Entra ID / Entra External ID | Company tenant | OpenID Connect | Guards already have accounts. | Jose Bishop |
| GateLog | 3.1, iPad app, 2017 | n/a | Developer closed in 2022. Retired when DockPass goes live at each site. | Tyler Matthews |

**Sheet: Prices**

| Prices for budgeting (quotes held to 31 Dec 2026, delivered, tax exempt) |   |   |   |
|---|---|---|---|
| Item | Unit | Price (USD) | Quote |
| iPad (A16), Wi-Fi, 128 GB, with booth case | each | 429 | CDW Q-88214 |
| Zebra ZQ630 Plus with Wi-Fi and Bluetooth | each | 1095 | CDW Q-88214 |
| External signage player, Chrome-based, for one lobby display | each | 620 | CDW Q-88231 |
| Move an installed kiosk to a new height (electrician, patch and paint) | each | 2900 | Piotr Payne, 6 Aug |
| Windows 11 IoT Enterprise LTSC licence and re-image, one kiosk | each | 385 | Trellis 26-0771 |
| Text message, US, outbound, carrier fees included | per segment | 0.0113 | Twilio rate card, Aug 2026 |

## web\_analytics\_2026-05-01\_to\_07-31.csv

[Open the file](inputs/web_analytics_2026-05-01_to_07-31.csv) · CSV table, 6 KB

| # ---------------------------------------- |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| # stonyislandcold.com - Browser and OS detail |   |   |   |   |   |   |
| # Page path group: /driver/ and /carriers/ |   |   |   |   |   |   |
| # 20260501-20260731 |   |   |   |   |   |   |
| # ---------------------------------------- |   |   |   |   |   |   |
| Page path group | Device category | Operating system | OS version | Browser | Browser version | Sessions |
| /carriers/ | desktop | Windows | 11 | Chrome | 150.0.0.0 | 6120 |
| /carriers/ | desktop | Windows | 11 | Edge | 150.0.0.0 | 5544 |
| /driver/ | mobile | iOS | 18.7 | Safari | 26.5 | 4312 |
| /driver/ | mobile | iOS | 18.7 | Safari | 26.4 | 3987 |
| /driver/ | mobile | Android | 16 | Chrome | 150.0.0.0 | 3644 |
| /driver/ | mobile | Android | 15 | Chrome | 150.0.0.0 | 3390 |
| /carriers/ | desktop | Windows | 10 | Chrome | 150.0.0.0 | 2871 |
| /driver/ | mobile | Android | 14 | Chrome | 150.0.0.0 | 2766 |
| /driver/ | mobile | Android | 16 | Chrome | 149.0.0.0 | 2017 |
| /carriers/ | desktop | Windows | 10 | Edge | 150.0.0.0 | 1930 |
| /driver/ | mobile | iOS | 18.6 | Safari | 18.6 | 1893 |
| /driver/ | mobile | Android | 15 | Chrome | 149.0.0.0 | 1888 |
| /driver/ | mobile | Android | 13 | Chrome | 150.0.0.0 | 1603 |
| /driver/ | mobile | iOS | 18.5 | Safari | 18.5 | 1466 |
| /driver/ | mobile | Android | 14 | Chrome | 149.0.0.0 | 1421 |
| /carriers/ | desktop | Windows | 11 | Chrome | 149.0.0.0 | 1402 |
| /driver/ | mobile | iOS | 18.7 | Safari | 26.3 | 1204 |
| /driver/ | desktop | Windows | 11 | Chrome | 150.0.0.0 | 1204 |
| /driver/ | desktop | Windows | 11 | Edge | 150.0.0.0 | 988 |
| /driver/ | mobile | iOS | 16.7 | Safari | 16.6 | 918 |
| /driver/ | mobile | Android | 12 | Chrome | 149.0.0.0 | 911 |
| /driver/ | mobile | iOS | 17.6 | Safari | 17.6 | 841 |
| /driver/ | mobile | iOS | 15.8 | Safari | 15.6 | 714 |
| /driver/ | mobile | iOS | 17.7 | Safari | 17.7 | 702 |
| /driver/ | mobile | Android | 15 | Chrome | 148.0.0.0 | 702 |
| /driver/ | mobile | Android | 16 | Samsung Internet | 29.0 | 702 |
| /carriers/ | mobile | iOS | 18.7 | Safari | 26.5 | 702 |
| /driver/ | mobile | Android | 11 | Chrome | 149.0.0.0 | 688 |
| /driver/ | mobile | iOS | 18.6 | Safari | 26.2 | 611 |
| /driver/ | mobile | iOS | 18.3 | Safari | 18.3 | 611 |
| /driver/ | mobile | Android | 15 | Samsung Internet | 29.0 | 611 |
| /driver/ | desktop | Windows | 10 | Chrome | 150.0.0.0 | 611 |
| /carriers/ | desktop | Macintosh | 10.15 | Safari | 26.4 | 604 |
| /driver/ | mobile | iOS | 26.5 | Chrome | 150.0.7871.51 | 603 |
| /carriers/ | mobile | Android | 16 | Chrome | 150.0.0.0 | 588 |
| /driver/ | mobile | Android | 13 | Chrome | 148.0.0.0 | 517 |
| /carriers/ | desktop | Macintosh | 10.15 | Chrome | 150.0.0.0 | 511 |
| /driver/ | mobile | iOS | 26.4 | Chrome | 149.0.7827.102 | 488 |
| /driver/ | mobile | iOS | 26.4 | Safari (in-app) | (not set) | 412 |
| /driver/ | mobile | Android | 10 | Chrome | 148.0.0.0 | 412 |
| /driver/ | mobile | iOS | 18.6 | Safari | 26.1 | 402 |
| /driver/ | mobile | iOS | 16.6 | Safari | 16.6 | 402 |
| /driver/ | mobile | Android | 14 | Samsung Internet | 28.0 | 402 |
| /driver/ | desktop | Windows | 10 | Edge | 149.0.0.0 | 402 |
| /driver/ | mobile | iOS | 18.1 | Safari | 18.1 | 388 |
| /driver/ | mobile | Android | 14 | Chrome | 147.0.0.0 | 388 |
| /driver/ | mobile | Android | 16 | Android Webview | 150.0.7871.63 | 388 |
| /carriers/ | desktop | Windows | 11 | Firefox | 151.0 | 388 |
| /driver/ | mobile | iOS | 18.7 | Chrome | 150.0.7871.51 | 377 |
| /driver/ | mobile | Android | 9 | Chrome | 138.0.0.0 | 371 |
| /driver/ | mobile | Android | 15 | Samsung Internet | 28.0 | 344 |
| /driver/ | mobile | iOS | 15.8 | Chrome | 125.0.6422.80 | 338 |
| /driver/ | mobile | Android | 15 | Android Webview | 149.0.7827.91 | 304 |
| /driver/ | mobile | iOS | 18.7 | Safari (in-app) | (not set) | 296 |

… (63 more rows in the original file)
