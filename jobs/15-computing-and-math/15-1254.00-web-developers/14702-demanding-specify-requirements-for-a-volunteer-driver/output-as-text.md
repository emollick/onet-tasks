# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WEB-1187\_requirements\_workbook.xlsx

[Open the file](output/WEB-1187_requirements_workbook.xlsx) · Excel workbook, 1.2 MB

**Sheet: Read me**

| WEB-1187: Route web app, release 1. Requirements workbook |   |
|---|---|
| Version 1.0, November 24, 2026. Goes with the technical requirements specification. |   |
| Sheet | What is in it |
| Requirements | Every requirement with source, release, sizing item, the requests it answers, and the test. |
| Requests | Every interview request with outcome, reason and what the person gets. |
| Scope and hours | Release 1 against the hours, in build order, and what was left out. |
| Numbers | Every number in the specification, linked to its working. |
| Open and assumed | Decisions still open, and assumptions. |
| Calc 1 Alerts | The 50-minute rule. |
| Calc 2 Late entries | Why entries arrived late, and the 90 percent rule. |
| Calc 3 PlateRoute | The request limit, the morning load and the midday queue. |
| Calc 4 Phones | System versions, agency phones, texts or notices, location. |
| Calc 5 Doors and map | Signature time, what replaces the map, door codes, 2026 incidents. |
| Calc 6 Other | Capacity, data, downtime, records, dates. |
| Data pilot, survey, roster | The source files with added formula columns. Client references, comments and other personal answers were left out. |
| Colors |   |
| 123 | Blue figure: taken from a source file or stated by someone |
| 123 | Yellow: an assumption or a limit I set. Change it and everything that depends on it changes. |
| 123 | Green: a result used in the specification |
| Source codes |   |
| CS-1, DH-1, ... | Interview paragraph |
| C-3.2, ... | NCAOA agreement, Exhibit C, clause |
| Guide 4.1, ... | PlateRoute Connect guide, revision 14, section |
| N-1, ... | Sheet "Numbers" |
| INC-26-..., Survey, Ride-along | Incident log 2026, phone survey September 2026, ride-along notes October 2026 |
| W-01, ... | Sizing item |

**Sheet: Requirements**

| Requirements |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every requirement in the specification. Release 1 is March 1, 2027. Release 2 is the monthly file, ready by April 30, 2027. |   |   |   |   |   |   |   |
| No. | Section | Requirement | Release | Sizing item | Source | Requests it answers | How it is shown to be met |
| TR-001 | A. Signing in and access | Every volunteer and every member of staff shall sign in under their own name, never under a shared one. | Release 1 | W-01 | C-4.1; ride-along 2 | Ride-along 2 | Two people on one route sign in on two phones; each appears by name in the records. |
| TR-002 | A. Signing in and access | A volunteer shall be able to sign in without an account in the staff directory. | Release 1 | W-01 | GP-3; N-34 | GP-3 | A test volunteer with no directory account signs in. |
| TR-003 | A. Signing in and access | Volunteer sign-in shall require the volunteer number and a one-time code sent to the mobile number or email address Volunteer Services holds, or read out by dispatch for an agency phone. | Release 1 | W-01 | GP-3; N-30; professional knowledge | GP-3 | Sign-in without the code fails. Each of the three ways of getting it is tried. |
| TR-004 | A. Signing in and access | After one sign-in the page shall not ask for another one-time code on that phone that day. | Release 1 | W-01 | TJ-3; GP-7; ride-along 2 | DH-5, TJ-3 | Sign in at 10:15, work to 2:00 p.m. with idle gaps of 40 minutes; no second code is asked for. |
| TR-005 | A. Signing in and access | Office staff shall sign in through the staff directory with its second factor. | Release 1 | W-08 | GP-3 | GP-3 | Directory sign-in with and without the second factor. |
| TR-006 | A. Signing in and access | Volunteer Services and dispatch shall be able to assign up to two named volunteers to a route for a date, and to change them while the route is out. | Release 1 | W-01 | C-3.2(a); NL-1 | NL-1, Ride-along 2 | Change the driver at 11:30; the new driver sees the route, the old one does not. |
| TR-007 | A. Signing in and access | A volunteer shall see client information only for the route and date assigned to them. | Release 1 | W-01 | C-3.1; C-3.2(a) | NL-1 | Ask for another route with a valid sign-in; it is refused. |
| TR-008 | A. Signing in and access | The page shall lock after 15 minutes without use, hiding all client information. | Release 1 | W-02 | C-4.2 | SB-1, GP-7 | Leave for 15 minutes with the phone awake and asleep; page is locked both times. |
| TR-009 | A. Signing in and access | The locked page shall reopen with a code of at least four digits that the driver chose at sign-in, with no signal and no text message. | Release 1 | W-02 | C-4.2; TJ-3; ride-along 2 | GP-7, TJ-3 | Switch off all signal, wait 15 minutes, unlock. |
| TR-010 | A. Signing in and access | After five wrong unlock codes the page shall require a full sign-in. | Release 1 | W-02 | Professional knowledge |   | Enter five wrong codes. |
| TR-011 | A. Signing in and access | When the office ends a volunteer's access, the server shall refuse that volunteer's requests within one minute. | Release 1 | W-01 | C-3.6 |   | End access, then ask for a route and a door code from that phone. |
| TR-012 | B. Getting the day from PlateRoute | Every request to PlateRoute shall come from our own server. | Release 1 | W-03 | Guide 2 | GP-1 | Watch what a phone connects to through a full route. |
| TR-013 | B. Getting the day from PlateRoute | No PlateRoute secret or access token shall be sent to a phone. | Release 1 | W-03 | Guide 2 |   | Inspect everything a phone receives. |
| TR-014 | B. Getting the day from PlateRoute | From 4:00 a.m. to 1:45 p.m. the system shall send PlateRoute no more than 12 requests in any 60 seconds, all purposes together. | Release 1 | W-03 | Guide 3; GP-2; BS-5; N-13 | BS-5, GP-2 | Log of requests over a full service day; highest 60-second count is 12 or less. |
| TR-015 | B. Getting the day from PlateRoute | At other times the system shall send PlateRoute no more than 24 requests in any 60 seconds. | Release 1 | W-03 | Guide 3; N-13 |   | Same log. |
| TR-016 | B. Getting the day from PlateRoute | After a "429" refusal the system shall send PlateRoute nothing until the waiting time given in the refusal has passed. | Release 1 | W-03 | Guide 3 | BS-5 | Simulated refusal. |
| TR-017 | B. Getting the day from PlateRoute | The day's draft routes and client records shall be read between 4:05 and 6:00 a.m. | Release 1 | W-03 | Guide 3, 4.2; N-15 | GP-5 | Log of a full load for 88 routes and 1,232 clients. |
| TR-018 | B. Getting the day from PlateRoute | All 88 routes, read again after the 9:45 lock, shall be ready for drivers by 10:10 a.m. | Release 1 | W-03 | BS-1; BS-2; N-16 | BS-1, BS-2, GP-5 | Full-size rehearsal on a service morning (see TR-107). |
| TR-019 | B. Getting the day from PlateRoute | A route shall not be shown to a driver until PlateRoute reports it as locked. | Release 1 | W-03 | BS-1; Guide 4.1 | BS-1 | Try to open a route at 9:40 a.m. |
| TR-020 | B. Getting the day from PlateRoute | From 6:00 a.m. to 2:30 p.m. the system shall ask PlateRoute for changes at least every two minutes. | Release 1 | W-03 | BS-3; Guide 4.3, 8 |   | Log of requests. |
| TR-021 | B. Getting the day from PlateRoute | If any route is not ready at 10:05 a.m. the office board shall name it to dispatch. | Release 1 | W-03 | BS-2; professional knowledge | BS-2 | Hold back one route in test. |
| TR-022 | B. Getting the day from PlateRoute | Diagnoses, case notes, client telephone numbers and emergency contacts shall never be sent to a phone. | Release 1 | W-03 | C-3.1; C-3.3; Guide 4.2 | MR-4 | Inspect everything a phone receives for a client who has all four. |
| TR-023 | C. The driver's route page | The page shall open in the phone's browser with nothing installed, no home-screen icon and no browser notices turned on. | Release 1 | W-04 | DH-4; NL-4; N-31 | CS-1, DH-4, DH-5, NL-4 | New phone, link from a text message, full route completed. |
| TR-024 | C. The driver's route page | The first screen shall show the number of meals on the route by meal type. | Release 1 | W-04 | Ride-along 1; BS-2 | Ride-along 1 | Compare with PlateRoute for five routes. |
| TR-025 | C. The driver's route page | Each stop shall show name, address, scheduled time, meal type, allergies, delivery instructions and whether there is an entry code. | Release 1 | W-04 | CS-1; C-1.3 | CS-1, MR-4 | Compare with PlateRoute for five routes. |
| TR-026 | C. The driver's route page | A press on the address shall open that street address, without name or unit, in the phone's own map app. | Release 1 | W-04 | TJ-1; C-3.2 | TJ-1 | Press on an iPhone and an Android phone; check what is passed. |
| TR-027 | C. The driver's route page | Every stop screen shall have a button that telephones the office. | Release 1 | W-04 | MR-5; ride-along 3 | MR-5 | Press it on both kinds of phone. |
| TR-028 | D. Working with no signal | Once loaded, the whole route shall open and accept entries with no signal until the route is finished. | Release 1 | W-05 | TJ-2; N-10 |   | Load at the dock, switch off all signal, complete a 17-stop route. |
| TR-029 | D. Working with no signal | Client information kept on a phone shall be encrypted while it is stored. | Release 1 | W-05 | C-3.2(b) | SB-1 | Examine the phone's storage with the page locked and open. |
| TR-030 | D. Working with no signal | Client information kept on a phone shall be unreadable after 11:59 p.m. that day, even if the phone is off or the page is never opened again. | Release 1 | W-05 | C-3.2(c); TJ-4 | SB-1 | Close the page at 1:00 p.m.; next day examine storage before opening the page, with signal off. |
| TR-031 | D. Working with no signal | An entry still waiting after 11:59 p.m. shall hold only the stop number, outcome, time and volunteer number. | Release 1 | W-05 | C-1.4; C-3.2(c) |   | Examine storage the next day with one entry unsent. |
| TR-032 | D. Working with no signal | The page shall use no more than 2 MB of data per driver per day. | Release 1 | W-05 | Survey; N-38 | Survey | Measured on a 17-stop route with two door codes. |
| TR-033 | E. Recording a stop | The driver shall be able to record each stop as Delivered, No answer, Refused or Not delivered. | Release 1 | W-06 | CS-3; Guide 5.1 |   | Record each and read it back on the board and in PlateRoute, where Not delivered is sent as MISSED. |
| TR-034 | E. Recording a stop | Recording a delivery shall take no more than two presses after the page is opened. | Release 1 | W-06 | BS-4; TJ-7 | BS-4 | Count presses from a phone that was just unlocked. |
| TR-035 | E. Recording a stop | Phone handling shall take no more than 30 seconds a stop in at least 95 percent of stops. | Release 1 | W-06 | BS-4; ride-along 1 | BS-4, TJ-7 | Timed test: 10 drivers, at least 6 aged 65 or over, gloves on, 10 stops each. |
| TR-036 | E. Recording a stop | Pressing Delivered shall record the driver's statement, shown on the button screen, that the meal was handed to the client or a person allowed to receive it. | Release 1 | W-06 | C-2.2; DH-3 | CS-4, DH-3 | Read the screen; read the stored record. |
| TR-037 | E. Recording a stop | Each delivery record shall hold the client reference, date and time, service address, volunteer number and that statement. | Release 1 | W-06 | C-2.2 | CS-4, DH-3 | Read 20 stored records. |
| TR-038 | E. Recording a stop | The page shall show each entry as "Waiting on this phone" until our server has confirmed it, and only then as "Received by the office". | Release 1 | W-06 | Ride-alongs 1 and 2; N-8 | GP-4, TJ-5, Ride-along 2 | Record with signal off, then on. |
| TR-039 | E. Recording a stop | An entry shall stay on the phone through locking, closing the page and restarting, until our server has confirmed it. | Release 1 | W-06 | N-8; GP-4 | TJ-3 | Do each of the three with entries waiting. |
| TR-040 | E. Recording a stop | While the page is open and has signal, waiting entries shall be sent within 10 seconds, oldest first. | Release 1 | W-06 | N-8; MR-3 |   | Record four with signal off; restore signal. |
| TR-041 | E. Recording a stop | Nothing on the page shall depend on sending while the page is closed or the phone is locked. | Release 1 | W-06 | N-8; professional knowledge |   | All section E tests are run on an iPhone. |
| TR-042 | E. Recording a stop | At the end of the route the page shall say "Keep this page open" until every entry is confirmed, and then "All received. You can close the page." | Release 1 | W-06 | TJ-4; TJ-5; N-8 | SB-2, GP-4, TJ-4, TJ-5 | Finish a route in a place with no signal, then walk outside. |
| TR-043 | E. Recording a stop | If the last stop has no entry 30 minutes after its scheduled time and the phone has been out of contact for 15 minutes, the system shall text the signed-in driver to open the page. | Release 1 | W-11 | TJ-4; N-9 | SB-2, GP-4, TJ-4 | Close the page with one entry waiting. |
| TR-044 | E. Recording a stop | When No answer is pressed with no signal, the page shall at once show "Not sent", the office number, and the instruction to get signal or telephone before leaving the building. | Release 1 | W-06 | C-5.1; MR-3; ride-along 2; N-5 | DH-2, MR-3, Ride-along 2 | Press with signal off. |
| TR-045 | E. Recording a stop | The driver shall be able to change an entry until the route is finished. | Release 1 | W-06 | Ride-along 3 | Ride-along 3 | Change No answer to Delivered and the reverse. |
| TR-046 | E. Recording a stop | If the driver records a stop while an earlier one is empty, the page shall ask for the earlier one. | Release 1 | W-06 | INC-26-124; INC-26-038; N-3 |   | Skip stop 4, record stop 5. |
| TR-047 | E. Recording a stop | Each time the page reaches our server it shall report which past stops have no entry on the phone. | Release 1 | W-06 | MR-6 | MR-6 | Skip a stop; the board shows "No entry made", not "Phone out of contact". |
| TR-048 | E. Recording a stop | If a phone's clock differs from our server's by more than 60 seconds, the record shall carry the corrected time and the phone's time. | Release 1 | W-06 | C-2.2; N-11 |   | Set a phone six minutes ahead. |
| TR-049 | E. Recording a stop | If the driver has agreed, the page shall take one location reading at the moment a stop is recorded. | Release 1 | W-13 | DH-2; TJ-6; N-23 | DH-1, TJ-6 | Record with permission given; position is in the record. |
| TR-050 | E. Recording a stop | The page shall take no location reading at any other time. | Release 1 | W-13 | TJ-6; ride-along 3 | DH-1, DH-5, TJ-6 | Watch the phone's location indicator through a full route. |
| TR-051 | E. Recording a stop | An entry shall be accepted without a location if the driver refuses it or no reading comes within three seconds. | Release 1 | W-13 | C-2.2; N-23 |   | Refuse permission; record a stop. |
| TR-052 | F. Door codes | An entry code or key-box code shall come to a phone only when the driver asks for it, for one stop on their own route. | Release 1 | W-07 | C-3.1; C-3.3; TJ-2 | TJ-2 | Inspect what is received before and after asking. |
| TR-053 | F. Door codes | On a volunteer's own phone a code shall not be written to storage. | Release 1 | W-07 | C-3.3 | SB-1 | Examine storage while a code is showing. |
| TR-054 | F. Door codes | A code shall disappear five minutes after it appears, or when the driver records the stop, whichever is first. | Release 1 | W-07 | C-3.3; TJ-2 | TJ-2 | Time it. |
| TR-055 | F. Door codes | If a code has not arrived in 8 seconds the page shall say so and show the office number. | Release 1 | W-07 | Ride-along 1; INC-26-121 |   | Ask with signal off. |
| TR-056 | F. Door codes | For a building the office has marked as having no signal, the page shall tell the driver on the way there to open the code in the street before turning in. | Release 1 | W-07 | N-26; ride-alongs 1 and 2 | TJ-2 | Mark S-2704; open the stop. |
| TR-057 | F. Door codes | On an agency phone, codes for the assigned route shall be available with no signal, encrypted and cleared as in TR-029 and TR-030. | Release 1 | W-07 | C-3.4; GP-8 | DH-5, SB-2, GP-8, NL-5 | Agency phone, signal off, at the code screen. |

… (55 more rows in the original file)

**Sheet: Requests**

| Requests |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Every request made in the interviews, with the outcome. Requests from the ride-alongs, the survey and the agreement follow below. |   |   |   |   |   |   |
| Paragraph | Who asked | What they asked for | Outcome | Reason | What they get | Requirements |
| CS-1 | Cheryl Sorensen | Replace the printed sheet with a page on the driver's own phone, and put results in front of the office while the driver is out. | Accepted |   | As asked. | TR-023, TR-025, TR-065, TR-066 |
| CS-2 | Cheryl Sorensen | Live on all 88 routes on March 1, 2027, with drivers trained the week before. | Accepted | Fits the hours only because the items below are left out. | As asked. | TR-100, TR-107 |
| CS-3 | Cheryl Sorensen | One screen with today's count, no more than five minutes behind. | Accepted |   | One minute after the entry reaches us. | TR-065, TR-066 |
| CS-4 | Cheryl Sorensen | A photograph of the meal in the client's hands. | Declined | A photograph identifies the client and can show their condition. The agreement forbids keeping that on a volunteer's phone (C-3.3), and one entry in three is made with no signal, so it would have to be kept there. NCAOA does not ask for it. | The delivery record is the proof NCAOA accepts. For the appeal, Volunteer Services can arrange a few photographs with clients who give written consent. | TR-036, TR-037 |
| CS-5 | Cheryl Sorensen | The same features for every driver. | Changed | The agreement allows door codes to be kept only on phones we own. Everything else is the same for everyone. | Same screens and functions on 99 percent of drivers' smartphones. A driver whose phone is too old, or who has none, gets an agency phone or a sheet. | TR-089, TR-090 |
| CS-6 | Cheryl Sorensen | Screens in Spanish on day one. | Accepted |   | Screens and texts. Delivery instructions stay in the language the office typed them in. | TR-099 |
| CS-7 | Cheryl Sorensen | The paper sheet goes away on March 1. | Changed | About six routes a day are driven by someone with no usable phone. We have six agency phones for them, and on some days that will not be enough. We also need something to hand out if the page or PlateRoute is down. | Paper stops being the normal way of working. Expect about one route a day on paper, without door codes. | TR-086, TR-087, TR-088 |
| DH-1 | Donald Harris | A live map: every car, moving, position every two minutes. | Declined | It cannot be done on a web page. Drivers lock the phone or have the map app in front, and a web page cannot read the location then. An installed app could, and the board has ruled that out. Only 17 percent of drivers would allow it. And none of this year's seven "where is the driver" incidents … | For every route, the last door reached, what happened there and when. Half the stops come within 8 minutes of the one before and 97 percent within 15. Where the driver agrees, the record carries the position at that door. | TR-068, TR-049, TR-050 |
| DH-2 | Donald Harris | Never again have to say we did not know, as on March 10. | Accepted |   | A no-answer reaches Client Services within 15 minutes. On March 10 it took 148. | TR-044, TR-071, TR-072, TR-068 |
| DH-3 | Donald Harris | A signature from every client for every meal. | Declined | The new agreement accepts the driver's own statement instead (C-2.2). At one minute a signature, about 8 routes a day would go past the two-and-a-half-hour food limit, against 2 now. | Each delivery carries the driver's name, the time, the address and a statement that the meal was handed over. That is what NCAOA will audit. | TR-036, TR-037 |
| DH-4 | Donald Harris | A website in the phone's browser. No app store, nothing that manages a volunteer's phone. | Accepted |   | As asked. | TR-023 |
| DH-5 | Donald Harris | Do not lose volunteers. | Accepted |   | Nothing to install, no tracking, no second text code in mid-route, and a way to keep driving without a smartphone. | TR-023, TR-050, TR-004, TR-057 |
| MR-1 | Maxine Rahman | An alert when a client is not marked delivered ten minutes after the scheduled time. | Changed | At ten minutes 88 routes would give about 400 alerts a day, and nearly all of those clients are about to be served. Three people can take 15. | The board marks the stop Late at 10 minutes. A missed stop is flagged as soon as two later stops are in. The alert comes at 50 minutes: about 11 a day, with ten minutes left to start the call. | TR-067, TR-073, TR-072 |
| MR-2 | Maxine Rahman | No more than about fifteen new cases a day. | Accepted |   | About 11 a day on average, besides the no-answers. One badly late route, about every third day, can push it over 15. Those alerts are grouped. | TR-072, TR-074 |
| MR-3 | Maxine Rahman | A no-answer at the moment the driver is at the door. | Accepted | With no signal nothing can leave the phone. | On your screen within 30 seconds when there is signal. With none, the driver is told at once to get signal or telephone you. | TR-071, TR-044 |
| MR-4 | Maxine Rahman | Show the driver the diagnosis at the top of the page. | Declined | A diagnosis may not be kept on a volunteer's phone in any form (C-3.3). What helps at the door is knowing what to do, and that we can show. | The delivery instruction says what to do: "Knock hard. Wait three minutes." It is on the page with or without signal. | TR-025, TR-022 |
| MR-5 | Maxine Rahman | A box where the driver types what they noticed. | Declined | A comment on a client's condition may not be kept on a volunteer's phone for any length of time (C-3.3), and one door in three has no signal to send it. | A button on every stop that telephones the office. Client Services writes the note. | TR-027 |
| MR-6 | Maxine Rahman | Know what a blank means. | Accepted |   | Every blank is one of five named states. | TR-067, TR-047 |
| BS-1 | Bruce Stone | No list older than the 9:45 lock. | Accepted |   | As asked. | TR-019, TR-018 |
| BS-2 | Bruce Stone | The list is there at 10:15. | Accepted |   | Ready by 10:10. | TR-018, TR-021 |
| BS-3 | Bruce Stone | A late change pops up on the phone, "skip Mrs. So-and-so, she is at dialysis", whatever the phone is doing. | Changed | Texts may not contain client information (C-6.1), and the reason may not go to a phone at all. | A text that says the route has changed. The page shows which stop, marked "Do not deliver". If the driver has not opened it in 10 minutes, the board tells you to telephone. | TR-060, TR-061, TR-062, TR-063 |
| BS-4 | Bruce Stone | No more than half a minute a door on the phone. | Accepted |   | As asked. | TR-035, TR-034 |
| BS-5 | Bruce Stone | The production board never goes dark because of this. | Accepted |   | Our page uses at most 12 of the 30 requests a minute that PlateRoute allows. The board uses 15. | TR-014, TR-016, TR-107 |
| BS-6 | Bruce Stone | Show problems, not maps. | Accepted |   | As asked. | TR-069, TR-070 |
| SB-1 | Samantha Boyd | Meet Exhibit C in full. | Accepted |   | Each clause is named as a source. The one part that follows later is the monthly file, due May 10. | TR-029, TR-030, TR-053, TR-008 |
| SB-2 | Samantha Boyd | At least 90 percent of meals electronically verified each month from April. | Accepted |   | About 98 percent expected. With the pilot page and no agency phones it would have been about 91. | TR-042, TR-043, TR-057, TR-111 |
| SB-3 | Samantha Boyd | A delivery can never be counted twice by a computer retrying. | Accepted |   | As asked. | TR-076, TR-077, TR-078, TR-079 |
| SB-4 | Samantha Boyd | Show from a record who looked at a door code, and when. | Accepted |   | As asked. | TR-058, TR-109 |
| SB-5 | Samantha Boyd | Tell me what in the exhibit needs a written answer, before the holidays. | Accepted |   | Six questions are in section 7 of the specification. If they go by December 1 the reply should come by December 22. |   |
| GP-1 | Gabriel Pierce | PlateRoute stays the system of record, on the standard plan. | Accepted |   | As asked. | TR-012, TR-083 |
| GP-2 | Gabriel Pierce | Live with the board asking every four seconds. | Accepted |   | As asked. | TR-014 |
| GP-3 | Gabriel Pierce | Everyone signs in through the staff directory with a second factor. | Changed | Accounts for 600 drivers would cost \$43,200 a year. | Office staff use the directory. Volunteers sign in with their number and a one-time code, so each is still identified. | TR-002, TR-003, TR-005 |
| GP-4 | Gabriel Pierce | Accept that some entries come in late because of dead zones. | Changed | The log shows another cause. All 64 entries that waited over an hour came from iPhones whose page had been closed. Android phones in the same conditions had none out of 107. | The page stays up until everything is received, and a text goes out if it was closed too soon. | TR-042, TR-043, TR-038 |
| GP-5 | Gabriel Pierce | Spread the morning load over twenty minutes. | Changed | At 88 routes that would be about 81 requests a minute with the board, against a limit of 30. | Client records are read before 6:00 a.m. Only the routes and the changes are read after the lock. | TR-017, TR-018 |
| GP-6 | Gabriel Pierce | Use browser push for notices. | Declined | On an iPhone it needs an icon on the home screen. Only 47 percent of drivers would add the icon and turn notices on. 95 percent accept texts. | Text messages, at about \$90 a month at my estimated price. | TR-060, TR-064 |
| GP-7 | Gabriel Pierce | Sign out after thirty minutes, with a new text code to get back in. | Changed | The agreement says 15 minutes at most (C-4.2), and there is no text in a hallway with no signal. | The page locks at 15 minutes and opens again with the driver's own code, with or without signal. | TR-008, TR-009 |
| GP-8 | Gabriel Pierce | Eight agency phones are available. | Accepted |   | Two for R-27 and R-61, six for drivers without a usable phone. | TR-057 |
| NL-1 | Nadia Lindqvist | Do not tie a route to a person or a phone. | Accepted |   | As asked. | TR-006, TR-007 |
| NL-2 | Nadia Lindqvist | Use the survey answers of drivers, not of everybody. | Accepted |   | 320 drivers, each counted once. | TR-089 |
| NL-3 | Nadia Lindqvist | Buttons further apart, and a page that survives the largest letters. | Accepted |   | As asked. | TR-096, TR-095, TR-094 |
| NL-4 | Nadia Lindqvist | No home-screen icon to set up. | Accepted |   | As asked. | TR-023 |
| NL-5 | Nadia Lindqvist | Keep drivers who have no smartphone. | Accepted |   | An agency phone, or a sheet for those who prefer it. Please plan no more than seven of these drivers on one day: six with phones, one on paper. Drivers on paper telephone their results every four stops. | TR-057, TR-086, TR-088 |
| NL-6 | Nadia Lindqvist | Spanish for the fourteen who would rather read it. | Accepted |   | See CS-6. | TR-099 |
| NL-7a | Nadia Lindqvist | Later: swapping shifts. | Deferred | Asked for later, and 44 hours do not fit before March 1. | Shifts are swapped through Volunteer Services as now. To be sized again after launch. |   |
| NL-7b | Nadia Lindqvist | Later: the mileage claim. | Deferred | Asked for later, and 20 hours do not fit before March 1. | Claims are made as now. To be sized again after launch. |   |
| TJ-1 | Thomas Jimenez | Nothing to look at while driving, and keep my own map app. | Accepted |   | As asked. | TR-026, TR-060 |
| TJ-2 | Thomas Jimenez | The door code at the front door, not before and not after. | Accepted |   | Ask for it when you pull up. It stays on the screen for five minutes, with or without signal. | TR-052, TR-054, TR-056 |
| TJ-3 | Thomas Jimenez | Stop throwing me out and making me start over with a text. | Changed | The agreement makes us lock the page after 15 minutes. | You open it again with your own short code. No text, no signal needed, nothing lost. | TR-009, TR-004, TR-039 |
| TJ-4 | Thomas Jimenez | At the last stop I press done, pocket the phone and go home. | Changed | An iPhone cannot send once the page is closed. Meals you delivered would arrive days later. | One more step: leave the page open until it says "All received". If you forget, you get one text. | TR-042, TR-043 |
| TJ-5 | Thomas Jimenez | Do not call me about meals I delivered. | Accepted |   | As asked. | TR-042, TR-038 |
| TJ-6 | Thomas Jimenez | Know that I was at the door, not where I am the rest of the day. | Accepted |   | NCAOA is not sent your position either. | TR-049, TR-050, TR-112 |
| TJ-7 | Thomas Jimenez | Made for gloves, sun and one hand. | Accepted |   | As asked. | TR-093, TR-096, TR-097, TR-035 |
| From the ride-alongs, the survey and the agreement |   |   |   |   |   |   |
| Ride-along 1 | R-27 driver | Count the carriers against the list at the dock. | Accepted |   | As asked. | TR-024 |
| Ride-along 2 | R-61 couple | Two people on one route, each with their own phone. | Accepted |   | Each signs in. The first entry for a stop counts. | TR-001, TR-006, TR-077 |
| Ride-along 2 | R-61 driver | Be sure the no-answer has gone. | Accepted |   | As asked. | TR-038, TR-044 |
| Ride-along 3 | R-09 driver | Undo a wrong press. | Accepted |   | Until the route is finished. | TR-045, TR-080 |

… (10 more rows in the original file)

**Sheet: Scope and hours**

| Release 1 scope against the hours we have |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Hours per item and per week are R. Espinoza's figures of November 12, 2026. Items are in build order. |   |   |   |   |   |   |   |
| Hours available |   |   |   |   |   |   |   |
| Week of | Note | Hours | Running total | 90 percent of running total |   |   |   |
| 2026-12-07 | Start after steering committee Dec 1 | 44 | 44 | 39.6 |   |   |   |
| 2026-12-14 |   | 44 | 88 | 79.2 |   |   |   |
| 2026-12-21 | Office closed from noon Dec 24 | 20 | 108 | 97.2 |   |   |   |
| 2026-12-28 | Office closed through Jan 1 | 0 | 108 | 97.2 |   |   |   |
| 2027-01-04 |   | 44 | 152 | 136.8 |   |   |   |
| 2027-01-11 |   | 44 | 196 | 176.4 |   |   |   |
| 2027-01-18 | Martin Luther King Jr. Day | 36 | 232 | 208.8 |   |   |   |
| 2027-01-25 |   | 44 | 276 | 248.4 |   |   |   |
| 2027-02-01 |   | 44 | 320 | 288 |   |   |   |
| 2027-02-08 |   | 44 | 364 | 327.6 |   |   |   |
| 2027-02-15 | Presidents' Day. Code freeze Friday, February 19 | 36 | 400 | 360 |   |   |   |
|   | Hours available to the code freeze, February 19 | 400 |   |   |   |   |   |
|   | Share we may plan (steering committee rule) | 0.9 |   |   |   |   |   |
|   | Most we may plan | 360 |   |   |   |   |   |
|   | Release 1 as scoped | 352 |   |   |   |   |   |
|   | Left under the limit | 8 |   |   |   |   |   |
|   | Reserve held back by the rule | 40 |   |   |   |   |   |
|   | Release 1 with the monthly file as well | 372 |   |   |   |   |   |
|   | over the limit by | 12 |   |   |   |   |   |
|   | Everything anyone asked for | 586 |   |   |   |   |   |
| Release 1 |   |   |   |   |   |   |   |
| Item | What | Hours | Release | Needs first | Running total | Done in the week of | Note |
| W-01 | Volunteer sign-in | 22 | 1 |   | 22 | 2026-12-07 |   |
| W-03 | Morning load from PlateRoute | 20 | 1 |   | 42 | 2026-12-14 |   |
| W-04 | Route sheet screens | 28 | 1 | W-01, W-03 | 70 | 2026-12-14 |   |
| W-06 | Recording a stop and sending it in | 34 | 1 | W-04 | 104 | 2027-01-04 |   |
| W-02 | Idle lock and unlock | 18 | 1 | W-01 | 122 | 2027-01-04 |   |
| W-05 | Route sheet usable with no signal | 38 | 1 | W-03, W-04 | 160 | 2027-01-11 |   |
| W-10 | Writing results back to PlateRoute | 30 | 1 | W-06 | 190 | 2027-01-18 |   |
| W-08 | Office board | 34 | 1 | W-06 | 224 | 2027-01-25 |   |
| W-07 | Entry code display | 10 | 1 | W-04 | 234 | 2027-01-25 |   |
| W-09 | Alerts to Client Services | 18 | 1 | W-08 | 252 | 2027-02-01 |   |
| W-22 | Access log and audit records | 12 | 1 | W-01 | 264 | 2027-02-01 |   |
| W-11 | Notices to drivers by text message | 16 | 1 | W-01 | 280 | 2027-02-01 |   |
| W-13 | Location stamp when a stop is recorded | 6 | 1 | W-06 | 286 | 2027-02-01 |   |
| W-23 | Paper fallback | 14 | 1 | W-08 | 300 | 2027-02-08 |   |
| W-24 | Readability and assistive technology work, all driver screens | 16 | 1 | W-04 | 316 | 2027-02-08 |   |
| W-18 | Spanish screens | 22 | 1 | W-04 | 338 | 2027-02-15 | First to move to release 2 if the work runs over |
| W-25 | Release setup, monitoring, launch week support | 14 | 1 |   | 352 | 2027-02-15 |   |
|   | Release 1 total | 352 |   |   |   |   |   |
| Not in release 1 |   |   |   |   |   |   |   |
| Item | What | Hours | Release | Needs first |   |   | Reason |
| W-17 | Monthly verification file for NCAOA | 20 | 2 | W-10 |   |   | First file is due May 10, 2027. Release 2, 20 hours in March and April. |
| W-12 | Notices to drivers by push | 26 | None | W-01 |   |   | Declined. Text messages reach 95 percent of drivers, notices 47 percent. |
| W-14 | Live map with moving position | 58 | None | W-08 |   |   | Declined. A web page cannot follow a locked phone. |
| W-15 | Signature on the screen | 28 | None | W-06 |   |   | Declined. The driver's statement meets C-2.2. |
| W-16 | Photo of the meal handed over | 24 | None | W-06 |   |   | Declined. Could not be kept on a volunteer's phone. |
| W-19 | Driver observations to Client Services | 14 | None | W-08 |   |   | Declined. Comments on condition may not be kept on a volunteer's phone. |
| W-20 | Shift swap between volunteers | 44 | None | W-01 |   |   | Deferred, not scheduled. |
| W-21 | Mileage claim | 20 | None | W-01 |   |   | Deferred, not scheduled. |
|   | Not in release 1, total | 234 |   |   |   |   |   |
| Why Spanish is in and the monthly file is not: both do not fit. The file is first due on May 10, 2027, so it can be built in March and April without breaking the agreement. Spanish was asked for on day one. |   |   |   |   |   |   |   |
| If the work runs over: Spanish moves to release 2 first (22 hours), then the location reading (6 hours). Nothing else in release 1 can move without breaking the agreement or leaving drivers without a working page. |   |   |   |   |   |   |   |
| The running total puts the parts NCAOA must have described by January 15 (sign-in, lock, storage on the phone) ahead of the rest. "Done in the week of" uses 90 percent of the hours. |   |   |   |   |   |   |   |

**Sheet: Numbers**

| Every number in the specification |   |   |   |   |
|---|---|---|---|---|
| The value is read live from the working sheet. "As written" is the rounded figure used in the specification. |   |   |   |   |
| No. | What | Value | As written | Working |
| N-1 | Alerts a day at 50 minutes after schedule, late entries fixed | 11.2481 | about 11 | Calc 1 Alerts |
| N-1a | Alerts a day at 10 minutes, late entries fixed | 401.954 | about 400 | Calc 1 Alerts |
| N-1b | Alerts a day at 45 minutes, late entries fixed | 17.203 | 17 | Calc 1 Alerts |
| N-2 | Days between one very late route and the next | 3.0227 | about every third day | Calc 1 Alerts |
| N-3 | Missed meals a day with no entry made | 1.6541 | 1.7 | Calc 1 Alerts |
| N-4 | No-answers a day | 28.4511 | 28 | Calc 1 Alerts |
| N-5 | No-answers a day that took over 15 minutes in the pilot | 4.3007 | 4 | Calc 1 Alerts |
| N-6 | Late-route warnings a day | 3.9699 | 4 | Calc 1 Alerts |
| N-7 | iPhone share of drivers' smartphones | 0.6545 | 65 percent | Calc 4 Phones |
| N-8 | Entries waiting over an hour: iPhone, no signal to end of route | 59 | 59 of 76; Android 0 of 107 | Calc 2 Late entries |
| N-8a | Entries a day waiting over an hour if nothing changed | 31.0157 | about 31 | Calc 2 Late entries |
| N-9 | Reminder texts a day, at most | 22.1881 | about 22 | Calc 2 Late entries |
| N-10 | Entries made with no signal | 0.3119 | one in three | Calc 5 Doors and map |
| N-11 | Phone clock error found | 6.017 | six minutes | Calc 2 Late entries |
| N-12 | Entries a day after PlateRoute's 2:30 close, pilot page | 20.1804 | 20 | Calc 2 Late entries |
| N-13 | Our limit on requests to PlateRoute | 12 | 12 in 60 seconds | Calc 3 PlateRoute |
| N-14 | Requests a minute if the pilot's method were used for 88 routes | 81 | 81 against a limit of 30 | Calc 3 PlateRoute |
| N-14a | Time for a full load after the lock | 88 | 88 minutes | Calc 3 PlateRoute |
| N-15 | Early load finishes at | 05:55 | 5:55 a.m. | Calc 3 PlateRoute |
| N-16 | Routes ready after the lock at | 10:02 | before 10:03 a.m.; 10:10 required | Calc 3 PlateRoute |
| N-17 | Most outcomes waiting at the midday peak | 0 | none | Calc 3 PlateRoute |
| N-18 | All results in PlateRoute by | 14:15 | 2:15 p.m. | Calc 3 PlateRoute |
| N-19 | Entries a minute at the peak | 10.753 | 11; 40 required | Calc 3 PlateRoute |
| N-20 | Routes a day over the food limit: today | 1.985 | 2 | Calc 5 Doors and map |
| N-21 | Routes a day over the food limit: with signatures | 7.9398 | 8 | Calc 5 Doors and map |
| N-22 | Minutes between stops, half are within | 8.0667 | 8 | Calc 5 Doors and map |
| N-22a | Stops within 15 minutes of the one before | 0.966 | 97 percent | Calc 5 Doors and map |
| N-23 | Drivers who accept location when recording a stop | 0.7807 | 78 percent | Calc 4 Phones |
| N-23a | Drivers who accept it any time on the route | 0.1728 | 17 percent | Calc 4 Phones |
| N-24 | March 10: minutes until the office knew | 148 | 148 | Calc 5 Doors and map |
| N-25 | 2026 incidents where a change known before 10:30 did not reach the driver | 10 | 10 of 10 | Calc 5 Doors and map |
| N-26 | Buildings to expect where a code cannot load | 9.2593 | about nine, two known | Calc 5 Doors and map |
| N-27 | Average wait for a no-answer on paper in 2026 | 116 | 116 minutes | Calc 5 Doors and map |
| N-28 | Drivers' smartphones covered | 0.99 | 99 percent | Calc 4 Phones |
| N-29 | Routes a day driven by someone with no usable phone | 6.05 | 6 | Calc 4 Phones |
| N-29a | The same if iOS 16.4 were the oldest version | 11 | 11 | Calc 4 Phones |
| N-30 | Drivers who accept texts | 0.95 | 95 percent | Calc 4 Phones |
| N-30a | Cost of texts a month, estimate | 88.279 | about \$90 | Calc 4 Phones |
| N-31 | Drivers who would turn on browser notices | 0.4656 | 47 percent | Calc 4 Phones |
| N-32 | Electronic share expected, release 1 | 0.9792 | 98 percent | Calc 2 Late entries |
| N-32a | Electronic share with the pilot page and no agency phones | 0.9128 | 91 percent | Calc 2 Late entries |
| N-32b | Share left after one whole day on paper | 0.9316 | 93 percent | Calc 2 Late entries |
| N-33 | Routes a day left on paper | 0.9579 | about one | Calc 4 Phones |
| N-34 | Directory accounts for 600 drivers a year | 43200 | \$43,200 | Calc 4 Phones |
| N-35 | Smartphone drivers who use larger text | 0.4718 | 47 percent | Calc 4 Phones |
| N-36 | Drivers who would rather read Spanish, out of 600 | 26.25 | 14 in the survey, about 26 in all | Calc 4 Phones |
| N-37 | Phones signed in on one day, at most | 176 | 176 | Calc 6 Other |
| N-38 | Data a month, at most | 17.3333 | 17 MB | Calc 6 Other |
| N-39 | Downtime a month, at most | 28.35 | 28 minutes | Calc 6 Other |
| N-40 | Records kept until | 2034-12-31 | December 31, 2034 | Calc 6 Other |
| N-41 | Written description due at NCAOA | 2027-01-15 | January 15, 2027 | Calc 6 Other |
| N-42 | NCAOA reply expected | 2026-12-22 | December 22, 2026 | Calc 6 Other |
| Limits set from the exhibit, the guide or professional knowledge, with no calculation |   |   |   |   |
|   | Limit | Value | Source | Requirement |
|   | Idle lock | 15 minutes | C-4.2 | TR-008 |
|   | Stored information unreadable | 11:59 p.m. | C-3.2(c) | TR-030 |
|   | No-answer at the office | 15 minutes | C-5.1 | TR-044 |

… (10 more rows in the original file)

**Sheet: Open and assumed**

| Open decisions and assumptions |   |   |   |   |
|---|---|---|---|---|
| The same list as sections 7 and 8 of the specification. |   |   |   |   |
| No. | Question | Who decides | Needed by | If no answer comes |
| Q-1 | May a driver open a door code in the street and have it stay on the screen for up to five minutes, nothing stored? (C-3.3, "at the moment it is needed") | NCAOA, through S. Boyd | Jan 8 | At buildings with no signal, only agency phones show the code. Other drivers telephone the office from the street. |
| Q-2 | Does "made unreadable" include a phone that is off at 11:59 p.m., where the stored copy can no longer be opened but is erased only at the next use? (C-3.2(c)) | NCAOA, through S. Boyd | Jan 8 | We build TR-030 as written and describe it on January 15. A "no" would rule out keeping a route on volunteers' phones, so this question goes first. |
| Q-3 | Is "Knock hard. Wait three minutes" a delivery instruction (Class 2) or a comment on condition (Class 3)? (C-1.3) | NCAOA, through S. Boyd | Jan 8 | Treated as Class 2, because it says what to do and gives no reason. |
| Q-4 | May a text say "Route 27, stop 8: do not deliver"? (C-1.4, C-6.1) | NCAOA, through S. Boyd | Jan 8 | Texts give the route number only. |
| Q-5 | Does a record count as electronic if it reached our server the same day but was confirmed in PlateRoute later? (C-2.3) | NCAOA, through S. Boyd | Jan 8 | We count arrival at our server, and keep both times. |
| Q-6 | May the page pass a street address, without a name, to the phone's map app, which keeps its own history? (C-3.2) | NCAOA, through S. Boyd | Jan 8 | Built as in TR-026. If the answer is no, the address is shown but is not a link. |
| D-1 | Are all eight agency phones working and able to run iOS 15.7 or Android 12? | G. Pierce | Jan 8 | We plan with those that pass. Each one short puts one more route a day on paper. |
| D-2 | Who pays for the agency phones' data plan after June 2027? | C. Sorensen, G. Pierce | Apr 30 | The phones stop on June 30. About six routes a day go to paper, about 7 percent of meals, which leaves little of the 10 percent allowed. |
| D-3 | Price and sign-up for text messages. Carriers can take several weeks to approve a sender. | G. Pierce | Dec 11 to apply | Dispatch telephones changes as now. Sign-in codes go by email or are read out. |
| D-4 | Does any other program use our PlateRoute account between 4:00 a.m. and 2:30 p.m.? | G. Pierce | Dec 11 | We assume none. The rehearsal will show it, and the limit in TR-014 is lowered to fit. |
| D-5 | Are the delivery instructions for all 1,232 clients free of diagnoses, codes and key locations? | M. Rahman | Feb 12 | Instructions are left off the page at launch, and drivers telephone the office. |
| D-6 | Which other buildings have no signal at the code box? | N. Lindqvist, from drivers | Jan 29 | Only S-2704 and S-6109 are marked. The rest are added as drivers report them. |
| No. | Assumption |   |   |   |
| A-1 | Pilot counts are multiplied by 6.2857 (1,232 clients over 196) to reach 88 routes. Where iPhones matter the survey share, 65 percent, is used, because only 45 percent of pilot entries came from iPhones. Where door codes matter the count is scaled by coded stops, because the pilot had more of them. |   |   |   |
| A-2 | Survey answers from 320 drivers stand for all of about 600. Several volunteer numbers show a different phone in the survey than in the pilot log, so the two were not joined. |   |   |   |
| A-3 | One production board feed runs on our PlateRoute account. Three would already be over the limit. |   |   |   |
| A-4 | iPhones stop sending when the page is closed or the phone is locked. This is professional knowledge. The pilot log agrees with it. |   |   |   |
| A-5 | The end-of-route step works for nearly every driver: no more than one meal record in 100 arrives on a later day. Volunteer Services and the Web Team check this weekly from March 1. |   |   |   |
| A-6 | A signature would add one minute a stop. Texts cost two cents each. Both are my estimates. |   |   |   |
| A-7 | Assigning drivers to routes is covered by the hours for sign-in (W-01). R. Espinoza to confirm before December 7. |   |   |   |
| A-8 | Sizing is used as given. Training material, the NCAOA description, the instruction review and text sign-up are not developer hours in that sizing. |   |   |   |
| A-9 | Client telephone numbers are left off the driver's page. Nobody asked for them, C-3.1 limits the page to what the driver needs, and Client Services makes the calls. |   |   |   |
| A-10 | Training uses made-up clients. Real client data on the new page before March 1 could count as "first used in service" (C-8.1). |   |   |   |

**Sheet: Calc 1 Alerts**

| When to alert Client Services |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| How many alerts a day each rule would give on all 88 routes, against what three people can handle. |   |   |   |   |   |   |   |   |   |
| Scaling from the pilot to the full service |   |   |   |   |   |   |   |   |   |
| What | Value | Unit | Source or working |   |   |   |   |   |   |
| Clients on 88 routes | 1232 | stops | Roster, November 2026 |   |   |   |   |   |   |
| Clients on the 14 pilot routes | 196 | stops | Roster, rows marked "Yes" |   |   |   |   |   |   |
| Scale, pilot to full service | 6.2857 | times | Clients on all routes over clients on pilot routes. 88 routes over 14 gives the same figure. |   |   |   |   |   |   |
| Pilot service days | 19 | days | Pilot readme; November 11 had no service |   |   |   |   |   |   |
| Stops in the pilot log | 3561 | stops | Data pilot |   |   |   |   |   |   |
| Stops actually served per day, 88 routes | 1178.07 | a day | Roster counts holds, the log does not. Capacity figures use the higher 1,232. |   |   |   |   |   |   |
| Missed meals in the pilot (no entry made) | 5 | stops | Data pilot |   |   |   |   |   |   |
| Missed meals per day, 88 routes | 1.6541 | a day |   |   |   |   |   |   |   |
| Entries that waited over 60 minutes on the phone | 64 | entries | See Calc 2. Release 1 is designed to remove these (TR-042, TR-043). |   |   |   |   |   |   |
| New cases Client Services can handle a day, beyond no-answers | 15 | a day | MR-2 |   |   |   |   |   |   |
| Latest start of contact after the scheduled time | 60 | minutes | Exhibit C-5.2 |   |   |   |   |   |   |
| Alerts per day by waiting time |   |   |   |   |   |   |   |   |   |
| Alert when no outcome has reached the office this many minutes after schedule | Minutes | Pilot: as it ran | Note | 88 routes a day: as the pilot ran | Pilot: late iPhone entries fixed | 88 routes a day: late entries fixed | Same, weighted to the real iPhone share | Minutes left to the 60-minute limit | Within 15 a day? |
| 10 minutes after the scheduled time | 10 | 1279 | What MR-1 asked for | 423.127 | 1215 | 401.954 | 385.317 | 50 | No |
| 15 minutes after the scheduled time | 15 | 760 |   | 251.428 | 696 | 230.255 | 225.262 | 45 | No |
| 20 minutes after the scheduled time | 20 | 500 |   | 165.413 | 436 | 144.24 | 144.018 | 40 | No |
| 25 minutes after the scheduled time | 25 | 338 |   | 111.819 | 274 | 90.6464 | 92.4759 | 35 | No |
| 30 minutes after the scheduled time | 30 | 250 |   | 82.7066 | 186 | 61.5337 | 63.1734 | 30 | No |
| 35 minutes after the scheduled time | 35 | 193 |   | 63.8495 | 129 | 42.6766 | 43.89 | 25 | No |
| 40 minutes after the scheduled time | 40 | 152 |   | 50.2856 | 88 | 29.1127 | 30.6926 | 20 | No |
| 45 minutes after the scheduled time | 45 | 116 |   | 38.3759 | 52 | 17.203 | 17.1383 | 15 | No |
| 50 minutes after the scheduled time | 50 | 98 | Chosen rule: shortest wait that stays within 15 a day | 32.421 | 34 | 11.2481 | 9.8051 | 10 | Yes |
| 55 minutes after the scheduled time | 55 | 85 |   | 28.1202 | 22 | 7.2782 | 5.9356 | 5 | Yes |
| 60 minutes after the scheduled time | 60 | 81 |   | 26.7969 | 19 | 6.2857 | 5.3158 | 0 | Yes |
| Result: 45 minutes still gives more than 15 a day. 55 minutes leaves only five minutes to start a call before the 60-minute limit. 50 minutes is the shortest wait that three people can keep up with, and it leaves ten minutes to start the call. |   |   |   |   |   |   |   |   |   |
| This depends on the late iPhone entries being fixed. With the pilot page as it is, the same 50-minute rule would give the figure in column E. If one driver in four still closed the page early, add about a quarter of the difference between columns E and G. |   |   |   |   |   |   |   |   |   |
| Uneven days |   |   |   |   |   |   |   |   |   |
| What | Value | Unit | Source or working |   |   |   |   |   |   |
| Alerts from one late route: R-61, October 22 | 14 | alerts | That route ran up to 68 minutes late. It supplied most of the pilot alerts at 50 minutes. |   |   |   |   |   |   |
| Route-days in the pilot | 266 | route-days | 14 routes x 19 days |   |   |   |   |   |   |
| Alerts per day, 88 routes, without that one route-day | 6.6165 | a day | A normal day sits well under 15. |   |   |   |   |   |   |
| How often one route runs that late, 88 routes | 3.0227 | service days | One route-day in the pilot, so a rough guide. On such a day alerts pass 15, which is why TR-074 groups them and TR-070 warns dispatch at 30 minutes. |   |   |   |   |   |   |
| No-answers in the pilot | 86 | stops |   |   |   |   |   |   |   |
| No-answers per day, 88 routes | 28.4511 | a day | Agrees with "call it thirty a day" (MR-2) |   |   |   |   |   |   |
| No-answers that took over 15 minutes to reach the office | 13 | stops | Exhibit C-5.1 allows 15 minutes |   |   |   |   |   |   |
| The same per day, 88 routes | 4.3007 | a day |   |   |   |   |   |   |   |
| No-answers that took over 60 minutes | 5 | stops | The longest took a week to arrive (R-74, October 21) |   |   |   |   |   |   |
| Route-days with a stop recorded over 30 minutes late | 12 | route-days | Counted from Data pilot column T: distinct route and date with a value over 30 |   |   |   |   |   |   |
| Late-route warnings per day to dispatch, 88 routes | 3.9699 | a day |   |   |   |   |   |   |   |

**Sheet: Calc 2 Late entries**

| Why some entries arrived hours or days late |   |   |   |
|---|---|---|---|
| The cause is not the buildings. It is iPhones whose page was closed before the last entries were sent. |   |   |   |
| Same conditions, two kinds of phone |   |   |   |
| What | Value | Unit | Source or working |
| Android: entries with no signal from there to the end of the route | 107 | entries | Data pilot column W |
| of these, waited over 60 minutes | 0 | entries |   |
| iPhone: entries with no signal from there to the end of the route | 76 | entries |   |
| of these, waited over 60 minutes | 59 | entries |   |
| All entries that waited over 60 minutes | 64 | entries |   |
| of these, from iPhones | 64 | entries | All of them |
| Entries that arrived on a later day | 49 | entries |   |
| of these, arrived between 10:00 and 10:30 a.m. | 42 | entries | Counted from Data pilot column Q. This is when the same driver next signs in at the dock. |
| Reading: in the same dead hallways Android phones lost nothing and iPhones did. An Android browser can go on sending after the phone is pocketed. An iPhone browser sends only while the page is open on the screen (professional knowledge, and ride-along 1 and TJ-4 describe it). The entry leaves the … |   |   |   |
| Per day on all 88 routes |   |   |   |
| What | Value | Unit | Source or working |
| iPhone share of entries in the pilot | 0.4468 |   |   |
| iPhone share of drivers who have a smartphone | 0.6545 |   | Survey, drivers only. The pilot had too few iPhones, so late entries are weighted up. |
| Entries waiting over 60 minutes, per day, if nothing changed | 31.0157 | a day | Pilot count / 19 days x scale x (survey share / pilot share) |
| iPhone route-days with at least one such entry | 47 | route-days | Counted from Data pilot: distinct route and date with column V = 1 |
| iPhone route-days in the pilot | 122 | route-days |   |
| Most reminder texts a day, 88 routes | 22.1881 | a day | If no driver followed the screen at the end of the route (TR-043) |
| Electronic share of meals, against the 90 percent in Exhibit C-2.4 |   |   |   |
| What | Value | Unit | Source or working |
| Meals delivered in the pilot | 3453 | meals |   |
| of these, record arrived on a later day, so it counts as paper (C-2.3) | 47 | meals |   |
| Electronic share in the pilot | 0.9864 |   |   |
| Late share on iPhones | 0.0303 |   | All late records came from iPhones |
| Routes a day driven by someone with no usable phone | 6.05 | routes | Calc 4 |
| Electronic share on 88 routes: pilot page, and those drivers on paper | 0.9128 |   | Only just above 90 percent |
| Routes a day still on paper with six agency phones for drivers | 0.9579 | routes | Calc 4 |
| Late share allowed in release 1 | 0.01 |   | My target: one meal in 100, down from about two. Checked weekly from launch. |
| Electronic share expected from release 1 | 0.9792 |   |   |
| Cost of one whole-service day on paper | 0.0476 | of a month | 21 service days in a month |
| Share left after one such day | 0.9316 |   | Two such days in a month would fall below 90 percent |
| PlateRoute closes at 2:30 p.m. |   |   |   |
| What | Value | Unit | Source or working |
| Pilot entries that arrived after 2:30 p.m. on the day, or later | 61 | entries | Each would need a person to confirm it in PlateRoute (guide section 6) |
| The same per day, 88 routes | 20.1804 | a day | Before weighting for iPhones |
| A wrong phone clock |   |   |   |
| What | Value | Unit | Source or working |
| Entries "received" before they were "recorded" | 50 | entries | All from one volunteer, on four days |
| Largest error | 6.017 | minutes | The phone ran about six minutes ahead |

**Sheet: Calc 3 PlateRoute**

| Keeping inside the PlateRoute limit |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| The standard plan allows 30 requests in any 60 seconds for everything on our account, and the production board already uses half. |   |   |   |   |   |   |   |   |   |   |   |
| The limit and who uses it |   |   |   |   |   |   |   |   |   |   |   |
| What | Value | Unit | Source or working |   |   |   |   |   |   |   |   |
| Requests allowed in any 60 seconds | 30 | requests | Connect guide, section 3 |   |   |   |   |   |   |   |   |
| The production board asks every | 4 | seconds | GP-2 |   |   |   |   |   |   |   |   |
| Production board use | 15 | per 60 s | One board feed on the account: see assumption A-3 |   |   |   |   |   |   |   |   |
| Left for everything else | 15 | per 60 s |   |   |   |   |   |   |   |   |   |
| Our cap, 4:00 a.m. to 1:45 p.m. | 12 | per 60 s | Leaves three spare for timing at the edge of the minute and for any other use |   |   |   |   |   |   |   |   |
| Our cap at other times | 24 | per 60 s | The board stops at 1:30 p.m. Leaves six spare. |   |   |   |   |   |   |   |   |
| What happened on October 22, and what would happen at 88 routes |   |   |   |   |   |   |   |   |   |   |   |
| What | Value | Unit | Source or working |   |   |   |   |   |   |   |   |
| Requests in the pilot morning load | 210 | requests | One per route and one per client (guide 4.1 and 4.2) |   |   |   |   |   |   |   |   |
| Pace when spread over twenty minutes | 10.5 | per 60 s | GP-5 |   |   |   |   |   |   |   |   |
| with the board | 25.5 | per 60 s | Inside 30, so no trouble since |   |   |   |   |   |   |   |   |
| Requests in a full morning load, 88 routes | 1320 | requests |   |   |   |   |   |   |   |   |   |
| The same twenty-minute spread at 88 routes, with the board | 81 | per 60 s | Far over 30. After five minutes the account is paused and the board goes dark for 15 minutes. |   |   |   |   |   |   |   |   |
| Time for a full load after the lock, using all that is left | 88 | minutes | Routes lock at 9:45 and drivers load at 10:15, so there are 30 minutes |   |   |   |   |   |   |   |   |
| would finish at | 11:13 | a.m. |   |   |   |   |   |   |   |   |   |
| The morning load in two parts |   |   |   |   |   |   |   |   |   |   |   |
| What | Value | Unit | Source or working |   |   |   |   |   |   |   |   |
| Part 1: draft routes and client records, starting 4:05 a.m. | 110 | minutes | Maintenance ends at 4:00 a.m. |   |   |   |   |   |   |   |   |
| finishes at | 05:55 | a.m. |   |   |   |   |   |   |   |   |   |
| Client records re-read after the lock, allowance | 0.1 | of clients | No count was given of changes before 9:45. One client in ten is a generous allowance. |   |   |   |   |   |   |   |   |
| Part 2: 88 routes and changed clients, from 9:45 a.m. | 17.6833 | minutes |   |   |   |   |   |   |   |   |   |
| finishes at | 10:02 | a.m. | Requirement is 10:10, drivers look at 10:15 |   |   |   |   |   |   |   |   |
| Sending results back during the day |   |   |   |   |   |   |   |   |   |   |   |
| What | Value | Unit | Source or working |   |   |   |   |   |   |   |   |
| Requests to record one delivery | 2 | requests | Outcome, then verification (guide section 5) |   |   |   |   |   |   |   |   |
| Requests to record a full day | 2464 | requests |   |   |   |   |   |   |   |   |   |
| Other requests while routes are out | 0.6 | per 60 s | Changes every 2 minutes (0.5), access token hourly, re-reads and read-backs |   |   |   |   |   |   |   |   |
| Wait before a delivery is sent on, so a mistake can be changed | 5 | minutes | TR-080 |   |   |   |   |   |   |   |   |
| Growth test: multiply today's clients by | 1 | times | Change this to test growth. At 1.2 (about 1,480 clients) the last request goes at about 2:30 p.m., so that is the most the standard plan can carry. |   |   |   |   |   |   |   |   |
| Queue by quarter hour. Outcomes go first, verifications follow. |   |   |   |   |   |   |   |   |   |   |   |
| Quarter hour | Starts | From 10:30 routes | Limit in force | From 10:45 routes | From 11:00 routes | Entries ready to send | Requests we may send | Outcomes sent | Outcomes waiting at end | Verifications sent | Verifications waiting at end |
| 10:30 to 10:45 | 10:30 | 7.4449 | 12 in 60 seconds | 0 | 0 | 7.4449 | 171 | 7.4449 | 0 | 7.4449 | 0 |
| 10:45 to 11:00 | 10:45 | 45.1575 | 12 in 60 seconds | 6.9474 | 0 | 52.1049 | 171 | 52.1049 | 0 | 52.1049 | 0 |
| 11:00 to 11:15 | 11:00 | 55.6535 | 12 in 60 seconds | 42.14 | 6.7416 | 104.535 | 171 | 104.535 | 0 | 66.4648 | 38.0703 |
| 11:15 to 11:30 | 11:15 | 51.3819 | 12 in 60 seconds | 51.9348 | 40.8915 | 144.208 | 171 | 144.208 | 0 | 26.7919 | 155.487 |
| 11:30 to 11:45 | 11:30 | 57.1181 | 12 in 60 seconds | 47.9485 | 50.396 | 155.463 | 171 | 155.463 | 0 | 15.5374 | 295.412 |
| 11:45 to 12:00 | 11:45 | 60.6575 | 12 in 60 seconds | 53.3015 | 46.5278 | 160.487 | 171 | 160.487 | 0 | 10.5132 | 445.385 |
| 12:00 to 12:15 | 12:00 | 52.9685 | 12 in 60 seconds | 56.6043 | 51.7222 | 161.295 | 171 | 161.295 | 0 | 9.705 | 596.975 |
| 12:15 to 12:30 | 12:15 | 55.6535 | 12 in 60 seconds | 49.4291 | 54.9272 | 160.01 | 171 | 160.01 | 0 | 10.9902 | 745.995 |
| 12:30 to 12:45 | 12:30 | 29.7795 | 12 in 60 seconds | 51.9348 | 47.9646 | 129.679 | 171 | 129.679 | 0 | 41.3211 | 834.353 |
| 12:45 to 1:00 | 12:45 | 14.4016 | 12 in 60 seconds | 27.7897 | 50.396 | 92.5872 | 171 | 92.5872 | 0 | 78.4128 | 848.527 |
| 1:00 to 1:15 | 13:00 | 2.563 | 12 in 60 seconds | 13.4393 | 26.9663 | 42.9685 | 171 | 42.9685 | 0 | 128.031 | 763.464 |
| 1:15 to 1:30 | 13:15 | 0.6102 | 12 in 60 seconds | 2.3917 | 13.0411 | 16.043 | 171 | 16.043 | 0 | 154.957 | 624.55 |
| 1:30 to 1:45 | 13:30 | 0.4882 | 12 in 60 seconds | 0.5695 | 2.3209 | 3.3785 | 171 | 3.3785 | 0 | 167.621 | 460.307 |
| 1:45 to 2:00 | 13:45 | 0.122 | 24 in 60 seconds, board is off | 0.4556 | 0.5526 | 1.1302 | 351 | 1.1302 | 0 | 349.87 | 111.567 |
| 2:00 to 2:15 | 14:00 | 0 | 24 in 60 seconds, board is off | 0.1139 | 0.4421 | 0.556 | 351 | 0.556 | 0 | 112.124 | 0 |
| 2:15 to 2:30 | 14:15 | 0 | 24 in 60 seconds, board is off | 0 | 0.1105 | 0.1105 | 351 | 0.1105 | 0 | 0.1105 | 0 |
| 2:30 to 2:45 | 14:30 | 0 | 24 in 60 seconds, board is off | 0 | 0 | 0 | 351 | 0 | 0 | 0 | 0 |
| 2:45 to 3:00 | 14:45 | 0 | 24 in 60 seconds, board is off | 0 | 0 | 0 | 351 | 0 | 0 | 0 | 0 |
| Busiest quarter hour | 161.295 | entries | Pilot timing applied to the real departure times: 434 stops leave at 10:30, 405 at 10:45, 393 at 11:00 |   |   |   |   |   |   |   |   |
| Entries per minute at the peak | 10.753 | a minute |   |   |   |   |   |   |   |   |   |
| Entries per minute the server must accept | 40 | a minute | Three times the peak, rounded up, for phones that regain signal together |   |   |   |   |   |   |   |   |
| Most outcomes waiting | 0 | outcomes | Outcomes keep pace all day |   |   |   |   |   |   |   |   |
| Most verifications waiting | 848.527 |   | PlateRoute runs behind for verifications. The office board reads our own server, so it does not. |   |   |   |   |   |   |   |   |
| All sent by | 14:15 | p.m. | PlateRoute closes at 2:30 p.m. |   |   |   |   |   |   |   |   |
| If we could send only 8 in 60 seconds: requests a day could carry | 1920 | requests | 10:30 a.m. to 2:30 p.m. Less than a full day needs. The cap cannot be set much lower than 12. |   |   |   |   |   |   |   |   |

**Sheet: Calc 4 Phones**

| Phones, notices, agency phones |   |   |   |
|---|---|---|---|
| Survey of September 2026, drivers only, later answer used where someone answered twice. |   |   |   |
| Who answered |   |   |   |
| What | Value | Unit | Source or working |
| Answers received | 416 | answers |   |
| Drivers, counted once | 320 | drivers | Driver, substitute, or driver and packer |
| with an iPhone | 197 | drivers |   |
| with an Android phone | 104 | drivers |   |
| with no smartphone | 19 | drivers |   |
| Drivers with a smartphone | 301 | drivers |   |
| iPhone share of smartphones | 0.6545 |   |   |
| Oldest system version we support |   |   |   |
| What | Value | Unit | Source or working |
| iPhones below 15.7 | 3 | drivers | All three report version 12 |
| iPhones from 15.7 up to 16.3 | 18 | drivers | These could not take browser notices at all (professional knowledge) |
| Android phones below 12 | 0 | drivers |   |
| Version not known | 9 | drivers | Models named can all run iOS 15.7 or Android 12, so counted as supported |
| Smartphones covered by iOS 15.7 and Android 12 | 0.99 |   | The pilot recorded 225 stops from iOS 15.8 |
| Agency phones |   |   |   |
| What | Value | Unit | Source or working |
| Drivers with no usable phone | 22 | drivers |   |
| share of drivers | 0.0688 |   |   |
| Routes a day they would drive, average | 6.05 | routes | Assumes they drive as often as everyone else |
| Routes a day if the oldest version were 16.4 instead | 11 | routes | More than the eight phones we have |
| Agency phones in the cabinet | 8 | phones | GP-8 |
| set aside for R-27 and R-61 (no signal at the code box) | 2 | phones | Both known courts: S-2704 and S-6109. Calc 5. |
| left for drivers | 6 | phones |   |
| Routes a day left over if nobody plans around it | 0.9579 | routes | Average excess over six when drivers turn up at random |
| Share of days when more than six are needed | 0.402 |   | Volunteer Services can level this out, since nearly everyone drives one or two days a week (NL-1) |
| Drivers with a landline only | 6 | drivers | They cannot ring in a no-answer from the door, so they come first for a phone |
| Text messages or browser notices |   |   |   |
| What | Value | Unit | Source or working |
| Drivers who accept texts about the route | 304 | drivers |   |
| share | 0.95 |   |   |
| Drivers who would add an icon and turn on notices | 149 | drivers |   |
| share | 0.4656 |   |   |
| share of iPhone drivers | 0.3959 |   | An iPhone shows browser notices only if the icon is on the home screen (professional knowledge) |
| Changes a week after the lock | 30 | a week | BS-3 |
| Texts a day, highest case | 210.188 | texts | Sign-in codes for two people on every route, each change to two people, and reminders |
| Price per text, my estimate | 0.02 | dollars | Professional estimate, to be confirmed by G. Pierce. Sign-up fees not included. |
| Texts per month, cost | 88.279 | dollars |   |
| Location |   |   |   |
| What | Value | Unit | Source or working |
| Smartphone drivers who accept location any time on the route | 52 | drivers |   |
| share | 0.1728 |   |   |
| Accept it when recording a stop only | 183 | drivers |   |
| Accept it at the moment of recording, both groups | 0.7807 |   |   |
| share who refuse it altogether | 0.2193 |   |   |
| Reading and language |   |   |   |
| What | Value | Unit | Source or working |
| Smartphone drivers who use larger text | 142 | drivers |   |
| share | 0.4718 |   |   |
| Drivers who would rather read Spanish | 14 | drivers | In the survey. NL-6 gives the same number. |
| if the other drivers are the same, out of 600 | 26.25 | drivers | NL-1: some six hundred drive |
| Staff directory accounts |   |   |   |
| What | Value | Unit | Source or working |
| Cost for 600 drivers a year | 43200 | dollars | GP-3: \$6 a month each |

**Sheet: Calc 5 Doors and map**

| Time at the door, the live map, door codes |   |   |   |
|---|---|---|---|
| Time per route and what a signature would add |   |   |   |
| What | Value | Unit | Source or working |
| Longest time from dock to last meal | 150 | minutes | BS-4: two and a half hours |
| Average in the pilot | 117.556 | minutes | The pilot routes are a little longer than the 105 minutes BS-4 gives as usual |
| Pilot route-days already over the limit | 6 | route-days | Out of 266 |
| Time one signature adds | 1 | minutes | My assumption: take off a glove, hand the phone over, sign, hand it back. BS-4 can give half a minute for everything. |
| Pilot route-days over the limit with a signature at every stop | 24 | route-days |   |
| Routes over the limit a day on 88 routes: today | 1.985 | routes |   |
| Routes over the limit a day on 88 routes: with signatures | 7.9398 | routes |   |
| What the stop records show instead of a map |   |   |   |
| What | Value | Unit | Source or working |
| Half the stops came within this time of the one before | 8.0667 | minutes | Data pilot column X |
| Stops recorded within 15 minutes of the one before | 0.966 |   |   |
| March 10: driver at the door | 11:52 |   | INC-26-031 |
| March 10: office knew | 14:20 |   | INC-26-031 |
| Time lost | 148 | minutes |   |
| Latest the office would know under release 1 | 12:07 | p.m. | Exhibit C-5.1, TR-044 and TR-071 |
| The seven "Driver whereabouts" incidents of 2026: what would have helped |   |   |   |
| Incident | Date | Would help | Why |
| INC-26-009 | Jan 21 | Stop record | Driver had been at the door at 12:09, no answer. Office did not know until 2:05. |
| INC-26-023 | Feb 24 | Text to driver | Could not get a message to the driver. |
| INC-26-031 | Mar 10 | Stop record | Driver at the door at 11:52, no answer. Office knew at 2:20. |
| INC-26-043 | Apr 9 | Stop record | Driver had been at 11:16, no answer. Office could not tell the niece. |
| INC-26-065 | Jun 4 | Text to driver | Could not turn the driver round for an added meal. |
| INC-26-071 | Jun 17 | 50-minute alert | Van broke down and the driver's phone was dead. A map would have been blank as well. |
| INC-26-079 | Jul 8 | Stop record | Driver had been and got no answer. |
| Whereabouts incidents | 7 |   | Incident log |
| where the missing fact was a no-answer | 4 |   | None needed a moving position |
| No-answers on paper in 2026: how long the office waited |   |   |   |
| Incident | At the door | Office knew | Minutes |
| INC-26-004 | 11:24 | 13:40 | 136 |
| INC-26-009 | 12:09 | 14:05 | 116 |
| INC-26-016 | 11:15 | 13:22 | 127 |
| INC-26-026 | 12:14 | 14:10 | 116 |
| INC-26-031 | 11:52 | 14:20 | 148 |
| INC-26-041 | 11:55 | 13:10 | 75 |
| INC-26-043 | 11:16 | 13:31 | 135 |
| INC-26-050 | 12:07 | 14:02 | 115 |
| INC-26-060 | 11:10 | 13:15 | 125 |
| INC-26-068 | 11:58 | 13:38 | 100 |
| INC-26-079 | 12:20 | 14:12 | 112 |
| INC-26-082 | 11:31 | 13:20 | 109 |
| INC-26-095 | 11:48 | 14:00 | 132 |
| INC-26-105 | 12:13 | 13:49 | 96 |
| INC-26-119 | 12:22 | 14:00 | 98 |
| Average wait | 116 | minutes | 15 incidents |
| Changes that did not reach the driver in 2026 |   |   |   |
| Incident | Change entered or phoned in | Before first route leaves at 10:30? |   |
| INC-26-006 | 09:58 | Yes |   |
| INC-26-018 | 10:05 | Yes |   |
| INC-26-033 | 10:12 | Yes |   |
| INC-26-045 | 09:56 | Yes |   |
| INC-26-053 | 09:50 | Yes |   |
| INC-26-073 | 10:02 | Yes |   |
| INC-26-085 | 10:08 | Yes |   |
| INC-26-092 | 09:52 | Yes |   |
| INC-26-099 | 10:20 | Yes |   |
| INC-26-110 | 10:15 | Yes |   |
| Changes known before the first route left | 10 | of 10 | All came after the 9:45 lock and before 10:30. A page read at the dock would have shown them. |

… (12 more rows in the original file)

**Sheet: Calc 6 Other**

| Capacity, data use, records and dates |   |   |   |
|---|---|---|---|
| People and phones at once |   |   |   |
| What | Value | Unit | Source or working |
| Phones signed in on one day, highest case | 176 | phones | Two people on every route (R-44, R-61 and survey comments) |
| Data on the driver's plan |   |   |   |
| What | Value | Unit | Source or working |
| Limit for one driver-day | 2 | MB | My limit. Text and buttons for 17 stops, no pictures or maps. |
| Days driven a month, most | 8.6667 | days | NL-1: nearly all drive one or two days a week |
| Use per month | 17.3333 | MB | One survey driver has 2 GB a month and asked |
| share of a 2 GB plan | 0.0085 |   |   |
| Service hours and downtime |   |   |   |
| What | Value | Unit | Source or working |
| Minutes from 10:00 a.m. to 2:30 p.m., 21 days | 5670 | minutes |   |
| Share of those minutes the page must work | 0.995 |   | My limit (professional knowledge) |
| Most downtime a month | 28.35 | minutes |   |
| Records to be kept |   |   |   |
| What | Value | Unit | Source or working |
| Service days, March 1, 2027 to December 31, 2028 | 462 | days | Weekdays less 18 holidays (assumed) |
| Verification records, at most | 569184 | records |   |
| Door code displays to log, at most | 173250 | records | One per coded stop per day |
| Keep until | 2034-12-31 |   | Exhibit C-7.1: six years after the Term ends |
| Dates set by Exhibit C |   |   |   |
| What | Value | Unit | Source or working |
| First day in service | 2027-03-01 |   | CS-2 |
| Written description due at NCAOA | 2027-01-15 |   | C-8.1: at least 45 days before |
| Questions sent to NCAOA | 2026-12-01 |   | SB-5 |
| Reply expected, 15 business days later | 2026-12-22 |   | C-8.2: an aim, not a promise |
| First monthly file due | 2027-05-10 |   | C-2.6: file for April 2027 |

… (3 more sheets in the original file: Data pilot, Data survey, Data roster)

## WEB-1187\_technical\_requirements.docx

[Open the file](output/WEB-1187_technical_requirements.docx) · Word document, 55 KB

WEB-1187. Version 1.0, November 24, 2026. For signature by the steering committee on December 1, 2026. Follows WT-04.

#### 1. Summary

From Monday, March 1, 2027, drivers on all 88 weekday routes will work from a web page on their own phones instead of a printed sheet. The office will see each result while the driver is still out. The work fits: 352 hours against the 360 we may plan.

##### What will be built

- **For drivers:** today's stops by 10:10 a.m., in English or Spanish, usable with no signal. Two presses record a delivery. There is nothing to install.

- **When nobody answers the door:** Client Services knows within 15 minutes. On March 10 it took 2 hours 28 minutes.

- **For the office:** one screen that shows every stop and says what each blank means. If nothing is recorded 50 minutes after the scheduled time, Client Services is alerted. That is about 11 alerts a day besides the no-answers, and three people can handle 15.

- **For the new agreement with the North Coast Area Office on Aging (NCAOA):** each meal is counted once, each look at a door code is recorded, and about 98 percent of meals are verified electronically. The agreement requires 90.

##### What will not be built

- **No live map.** A web page cannot follow a phone that is locked or showing driving directions, and only 17 percent of drivers would allow it. It would not have helped on March 10 either: our driver was at the door at 11:52, and what we lacked was the news that nobody had answered. Section 2 has the full answer.

- **No signature and no photograph.** The agreement accepts the driver's own statement. At one minute each, signatures would push about 8 routes a day past the two-and-a-half-hour food limit, against 2 now.

- **Paper does not disappear completely.** Expect about one route a day on paper, for drivers with no usable phone.

- The monthly file for NCAOA follows in April. Shift swaps and mileage claims are not scheduled.

##### What it depends on

- A written description of the system reaches NCAOA by **January 15**. Without it we may not start on March 1.

- The eight phones we own all work, and drivers keep the page open at the last stop until it says "All received".

- Client Services checks the delivery instructions for all 1,232 clients by February 12.

##### What the committee is asked to decide on December 1

1.  Approve release 1 as listed in section 5: 17 items, 352 hours.

2.  Accept the stop record in place of the live map and the signature.

3.  Book 20 more hours in March and April for the monthly file, which is due May 10.

4.  Approve text messages to drivers, at about \$90 a month by our estimate.

5.  Accept a small paper fallback after March 1, without door codes.

#### 2. What people asked for and will not get as asked

The interviews contain 52 requests. 34 are accepted, 10 changed, 2 deferred and 6 declined. All 52 are in the workbook, sheet "Requests". Eight more from other sources are there too. This section covers the 18 that are not accepted as asked.

##### The live map: answer to Donald Harris

**There will be no live map in this release, and no later release of a web page can provide one.** The board was told on October 21 to expect every car on a map, moving every two minutes. Three things stand in the way.

- **The phone.** Drivers have their own map app in front, or the phone is locked in the cup holder (TJ-1, ride-along 1). A web page cannot read the location then. An installed app could, but the board ruled that out in September.

- **The drivers.** 17 percent would share location along the whole route. 78 percent will share it at the moment they record a stop. We are forty volunteers short.

- **The need.** In 2026 we logged seven "where is the driver" incidents. In four the driver had been to the door, had no answer, and the office did not know. In two we could not get a message to the driver. In one the van broke down and the phone was dead. None needed a moving position.

| **March 10**      | **What happened**              | **With a live map**                       | **With release 1**                                                                                                       |
|-------------------|--------------------------------|-------------------------------------------|--------------------------------------------------------------------------------------------------------------------------|
| **11:52 a.m.**    | Driver at the door, no answer  | Car shown at the address, then driving on | Driver presses No answer                                                                                                 |
| **By 12:07 p.m.** | Nobody in the office knew      | Nobody in the office knows                | Client Services has the no-answer. With no signal, the page tells the driver to find signal or telephone before leaving. |
| **2:20 p.m.**     | Sheet read. First call at 2:24 | Sheet read. First call at 2:24            | The call began more than two hours earlier                                                                               |

**What you get instead:** for every route, the last door reached, what happened there and the time, with the position where the driver agrees. Half of all stops come within 8 minutes of the one before, and 97 percent within 15.

**What can be said to the board:** "I described a live map. A web page cannot do that, and it would not have helped the woman who fell on March 10. From March 1, when a driver gets no answer, our staff will know within 15 minutes. And when you ask me whether we reached a client, I will be able to tell you when, and what happened."

If the board wants a moving map more than it wants to avoid an installed app, that is a new decision for the board and a separate project. The 58 hours sized for it cover the server and the map only.

##### Everyone else

| **Ref.** | **Request**                                              | **Outcome** | **Why**                                                                                                                                                                                                                                          | **What you get**                                                                                                                                                                                 |
|----------|----------------------------------------------------------|-------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **CS-4** | Sorensen: Photo of the meal in the client's hands        | Declined    | A photograph identifies the client and can show their condition. The agreement forbids keeping that on a volunteer's phone (C-3.3), and one entry in three is made with no signal, so it would have to be kept there. NCAOA does not ask for it. | The delivery record is the proof NCAOA accepts. For the appeal, Volunteer Services can arrange a few photographs with clients who give written consent.                                          |
| **CS-5** | Sorensen: Same features for every driver                 | Changed     | The agreement allows door codes to be kept only on phones we own. Everything else is the same for everyone.                                                                                                                                      | Same screens and functions on 99 percent of drivers' smartphones. A driver whose phone is too old, or who has none, gets an agency phone or a sheet.                                             |
| **CS-7** | Sorensen: The paper sheet goes away                      | Changed     | About six routes a day are driven by someone with no usable phone. We have six agency phones for them, and on some days that will not be enough. We also need something to hand out if the page or PlateRoute is down.                           | Paper stops being the normal way of working. Expect about one route a day on paper, without door codes.                                                                                          |
| **DH-3** | Harris: A signature for every meal                       | Declined    | The new agreement accepts the driver's own statement instead (C-2.2). At one minute a signature, about 8 routes a day would go past the two-and-a-half-hour food limit, against 2 now.                                                           | Each delivery carries the driver's name, the time, the address and a statement that the meal was handed over. That is what NCAOA will audit.                                                     |
| **MR-1** | Rahman: Alert at ten minutes                             | Changed     | At ten minutes 88 routes would give about 400 alerts a day, and nearly all of those clients are about to be served. Three people can take 15.                                                                                                    | The board marks the stop Late at 10 minutes. A missed stop is flagged as soon as two later stops are in. The alert comes at 50 minutes: about 11 a day, with ten minutes left to start the call. |
| **MR-4** | Rahman: Diagnosis at the top of the page                 | Declined    | A diagnosis may not be kept on a volunteer's phone in any form (C-3.3). What helps at the door is knowing what to do, and that we can show.                                                                                                      | The delivery instruction says what to do: "Knock hard. Wait three minutes." It is on the page with or without signal.                                                                            |
| **MR-5** | Rahman: Box for what the driver noticed                  | Declined    | A comment on a client's condition may not be kept on a volunteer's phone for any length of time (C-3.3), and one door in three has no signal to send it.                                                                                         | A button on every stop that telephones the office. Client Services writes the note.                                                                                                              |
| **BS-3** | Stone: Pop-up: "skip Mrs. So-and-so, she is at dialysis" | Changed     | Texts may not contain client information (C-6.1), and the reason may not go to a phone at all.                                                                                                                                                   | A text that says the route has changed. The page shows which stop, marked "Do not deliver". If the driver has not opened it in 10 minutes, the board tells you to telephone.                     |
| **GP-3** | Pierce: All sign in through the staff directory          | Changed     | Accounts for 600 drivers would cost \$43,200 a year.                                                                                                                                                                                             | Office staff use the directory. Volunteers sign in with their number and a one-time code, so each is still identified.                                                                           |
| **GP-4** | Pierce: Late entries are dead zones; live with them      | Changed     | The log shows another cause. All 64 entries that waited over an hour came from iPhones whose page had been closed. Android phones in the same conditions had none out of 107.                                                                    | The page stays up until everything is received, and a text goes out if it was closed too soon.                                                                                                   |
| **GP-5** | Pierce: Load the morning over twenty minutes             | Changed     | At 88 routes that would be about 81 requests a minute with the board, against a limit of 30.                                                                                                                                                     | Client records are read before 6:00 a.m. Only the routes and the changes are read after the lock.                                                                                                |
| **GP-6** | Pierce: Browser push for notices                         | Declined    | On an iPhone it needs an icon on the home screen. Only 47 percent of drivers would add the icon and turn notices on. 95 percent accept texts.                                                                                                    | Text messages, at about \$90 a month at my estimated price.                                                                                                                                      |
| **GP-7** | Pierce: Sign out at thirty minutes, new text code        | Changed     | The agreement says 15 minutes at most (C-4.2), and there is no text in a hallway with no signal.                                                                                                                                                 | The page locks at 15 minutes and opens again with the driver's own code, with or without signal.                                                                                                 |
| **NL-7** | Lindqvist: Shift swaps, later                            | Deferred    | Asked for later, and 44 hours do not fit before March 1.                                                                                                                                                                                         | Shifts are swapped through Volunteer Services as now. To be sized again after launch.                                                                                                            |
| **NL-7** | Lindqvist: Mileage claims, later                         | Deferred    | Asked for later, and 20 hours do not fit before March 1.                                                                                                                                                                                         | Claims are made as now. To be sized again after launch.                                                                                                                                          |
| **TJ-3** | Jimenez: Stop throwing me out                            | Changed     | The agreement makes us lock the page after 15 minutes.                                                                                                                                                                                           | You open it again with your own short code. No text, no signal needed, nothing lost.                                                                                                             |
| **TJ-4** | Jimenez: Press done and go home                          | Changed     | An iPhone cannot send once the page is closed. Meals you delivered would arrive days later.                                                                                                                                                      | One more step: leave the page open until it says "All received". If you forget, you get one text.                                                                                                |

#### 3. What the pilot and the files showed

Pilot: 14 routes, 19 service days, 3,561 stops. Figures below are for 88 routes unless a pilot count is stated. N-numbers refer to the workbook, sheet "Numbers".

| **Finding**                                                                                                                                                                                                                                                   | **What it means for release 1**                                                                                                                                                           |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Late entries were not caused by the buildings. At the end of a route with no signal, 59 of 76 iPhone entries waited over an hour, some for a week. Android: 0 of 107. An iPhone sends only while the page is open. Drivers had closed it and gone home. (N-8) | 65 percent of drivers' smartphones are iPhones, so this would be about 31 entries a day. Five of the pilot's late entries were no-answers. Hence TR-042 to TR-044.                        |
| The pilot's way of loading the morning would break at full size. PlateRoute allows 30 requests a minute and the production board uses 15. Going over for five minutes shuts both off for 15 minutes, as on October 22. (N-14)                                 | 88 routes need 1,320 requests, or 81 a minute with the board if spread over twenty minutes. After the 9:45 lock it would take 88 minutes at best, and we have 30. Hence TR-014 to TR-018. |
| Two buildings have no signal at the code box on any visit: S-2704 and S-6109. Expect about nine across all routes. (N-26)                                                                                                                                     | Door codes may not be kept on volunteers' phones, so agency phones go to R-27 and R-61. Hence TR-056 and TR-057.                                                                          |
| A no-answer took over 15 minutes to reach the office about 4 times a day, out of 28. (N-4, N-5)                                                                                                                                                               | The agreement allows 15 minutes. Hence TR-044 and TR-071.                                                                                                                                 |
| About six routes a day are driven by someone with no usable phone. (N-29)                                                                                                                                                                                     | Six agency phones are set aside for them. All six on paper, with late entries as in the pilot, would give 91 percent electronic, one point above the limit. (N-32a)                       |
| All ten changes that missed the driver in 2026 were known between 9:50 and 10:20 a.m. (N-25)                                                                                                                                                                  | A page read at the dock would have caught them. The text message is for what comes later.                                                                                                 |

#### 4. Requirements

112 requirements: 109 for release 1 (R1, March 1, 2027) and 3 for release 2 (R2, April 30, 2027). Each has a test in the workbook. Sources: interview paragraph (CS-1), agreement clause (C-3.2), PlateRoute guide section (Guide 3), workbook figure (N-1), incident (INC), ride-along (RA) or professional knowledge (PK). "The page" is the driver's route page. "The board" is the office screen. "Our server" is the part of the system the office runs, whatever it is built with. "With signal" means our server answers a request for a small file within 4 seconds, the measure used in the pilot.

##### A. Signing in and access

If a phone with client information is lost, the office ends its access and S. Boyd tells NCAOA within 24 hours (C-3.6).

| **No.**    | **Requirement**                                                                                                                                                                            | **Source**        | **Rel.** | **Item** |
|------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|----------|----------|
| **TR-001** | Every volunteer and every member of staff shall sign in under their own name, never under a shared one.                                                                                    | C-4.1; RA 2       | R1       | W-01     |
| **TR-002** | A volunteer shall be able to sign in without an account in the staff directory.                                                                                                            | GP-3; N-34        | R1       | W-01     |
| **TR-003** | Volunteer sign-in shall require the volunteer number and a one-time code sent to the mobile number or email address Volunteer Services holds, or read out by dispatch for an agency phone. | GP-3; N-30; PK    | R1       | W-01     |
| **TR-004** | After one sign-in the page shall not ask for another one-time code on that phone that day.                                                                                                 | TJ-3; GP-7; RA 2  | R1       | W-01     |
| **TR-005** | Office staff shall sign in through the staff directory with its second factor.                                                                                                             | GP-3              | R1       | W-08     |
| **TR-006** | Volunteer Services and dispatch shall be able to assign up to two named volunteers to a route for a date, and to change them while the route is out.                                       | C-3.2(a); NL-1    | R1       | W-01     |
| **TR-007** | A volunteer shall see client information only for the route and date assigned to them.                                                                                                     | C-3.1; C-3.2(a)   | R1       | W-01     |
| **TR-008** | The page shall lock after 15 minutes without use, hiding all client information.                                                                                                           | C-4.2             | R1       | W-02     |
| **TR-009** | The locked page shall reopen with a code of at least four digits that the driver chose at sign-in, with no signal and no text message.                                                     | C-4.2; TJ-3; RA 2 | R1       | W-02     |
| **TR-010** | After five wrong unlock codes the page shall require a full sign-in.                                                                                                                       | PK                | R1       | W-02     |
| **TR-011** | When the office ends a volunteer's access, the server shall refuse that volunteer's requests within one minute.                                                                            | C-3.6             | R1       | W-01     |

##### B. Getting the day from PlateRoute

| **No.**    | **Requirement**                                                                                                                 | **Source**                | **Rel.** | **Item** |
|------------|---------------------------------------------------------------------------------------------------------------------------------|---------------------------|----------|----------|
| **TR-012** | Every request to PlateRoute shall come from our own server.                                                                     | Guide 2                   | R1       | W-03     |
| **TR-013** | No PlateRoute secret or access token shall be sent to a phone.                                                                  | Guide 2                   | R1       | W-03     |
| **TR-014** | From 4:00 a.m. to 1:45 p.m. the system shall send PlateRoute no more than 12 requests in any 60 seconds, all purposes together. | Guide 3; GP-2; BS-5; N-13 | R1       | W-03     |
| **TR-015** | At other times the system shall send PlateRoute no more than 24 requests in any 60 seconds.                                     | Guide 3; N-13             | R1       | W-03     |
| **TR-016** | After a "429" refusal the system shall send PlateRoute nothing until the waiting time given in the refusal has passed.          | Guide 3                   | R1       | W-03     |
| **TR-017** | The day's draft routes and client records shall be read between 4:05 and 6:00 a.m.                                              | Guide 3, 4.2; N-15        | R1       | W-03     |
| **TR-018** | All 88 routes, read again after the 9:45 lock, shall be ready for drivers by 10:10 a.m.                                         | BS-1; BS-2; N-16          | R1       | W-03     |
| **TR-019** | A route shall not be shown to a driver until PlateRoute reports it as locked.                                                   | BS-1; Guide 4.1           | R1       | W-03     |
| **TR-020** | From 6:00 a.m. to 2:30 p.m. the system shall ask PlateRoute for changes at least every two minutes.                             | BS-3; Guide 4.3, 8        | R1       | W-03     |
| **TR-021** | If any route is not ready at 10:05 a.m. the office board shall name it to dispatch.                                             | BS-2; PK                  | R1       | W-03     |
| **TR-022** | Diagnoses, case notes, client telephone numbers and emergency contacts shall never be sent to a phone.                          | C-3.1; C-3.3; Guide 4.2   | R1       | W-03     |

##### C. The driver's route page

| **No.**    | **Requirement**                                                                                                                     | **Source**       | **Rel.** | **Item** |
|------------|-------------------------------------------------------------------------------------------------------------------------------------|------------------|----------|----------|
| **TR-023** | The page shall open in the phone's browser with nothing installed, no home-screen icon and no browser notices turned on.            | DH-4; NL-4; N-31 | R1       | W-04     |
| **TR-024** | The first screen shall show the number of meals on the route by meal type.                                                          | RA 1; BS-2       | R1       | W-04     |
| **TR-025** | Each stop shall show name, address, scheduled time, meal type, allergies, delivery instructions and whether there is an entry code. | CS-1; C-1.3      | R1       | W-04     |
| **TR-026** | A press on the address shall open that street address, without name or unit, in the phone's own map app.                            | TJ-1; C-3.2      | R1       | W-04     |
| **TR-027** | Every stop screen shall have a button that telephones the office.                                                                   | MR-5; RA 3       | R1       | W-04     |

##### D. Working with no signal

About one entry in three was made with no signal (N-10).

| **No.**    | **Requirement**                                                                                                                               | **Source**      | **Rel.** | **Item** |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------|-----------------|----------|----------|
| **TR-028** | Once loaded, the whole route shall open and accept entries with no signal until the route is finished.                                        | TJ-2; N-10      | R1       | W-05     |
| **TR-029** | Client information kept on a phone shall be encrypted while it is stored.                                                                     | C-3.2(b)        | R1       | W-05     |
| **TR-030** | Client information kept on a phone shall be unreadable after 11:59 p.m. that day, even if the phone is off or the page is never opened again. | C-3.2(c); TJ-4  | R1       | W-05     |
| **TR-031** | An entry still waiting after 11:59 p.m. shall hold only the stop number, outcome, time and volunteer number.                                  | C-1.4; C-3.2(c) | R1       | W-05     |
| **TR-032** | The page shall use no more than 2 MB of data per driver per day.                                                                              | Survey; N-38    | R1       | W-05     |

##### E. Recording a stop

| **No.**    | **Requirement**                                                                                                                                                                      | **Source**             | **Rel.** | **Item** |
|------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|----------|----------|
| **TR-033** | The driver shall be able to record each stop as Delivered, No answer, Refused or Not delivered.                                                                                      | CS-3; Guide 5.1        | R1       | W-06     |
| **TR-034** | Recording a delivery shall take no more than two presses after the page is opened.                                                                                                   | BS-4; TJ-7             | R1       | W-06     |
| **TR-035** | Phone handling shall take no more than 30 seconds a stop in at least 95 percent of stops.                                                                                            | BS-4; RA 1             | R1       | W-06     |
| **TR-036** | Pressing Delivered shall record the driver's statement, shown on the button screen, that the meal was handed to the client or a person allowed to receive it.                        | C-2.2; DH-3            | R1       | W-06     |
| **TR-037** | Each delivery record shall hold the client reference, date and time, service address, volunteer number and that statement.                                                           | C-2.2                  | R1       | W-06     |
| **TR-038** | The page shall show each entry as "Waiting on this phone" until our server has confirmed it, and only then as "Received by the office".                                              | RA 1, 2; N-8           | R1       | W-06     |
| **TR-039** | An entry shall stay on the phone through locking, closing the page and restarting, until our server has confirmed it.                                                                | N-8; GP-4              | R1       | W-06     |
| **TR-040** | While the page is open and has signal, waiting entries shall be sent within 10 seconds, oldest first.                                                                                | N-8; MR-3              | R1       | W-06     |
| **TR-041** | Nothing on the page shall depend on sending while the page is closed or the phone is locked.                                                                                         | N-8; PK                | R1       | W-06     |
| **TR-042** | At the end of the route the page shall say "Keep this page open" until every entry is confirmed, and then "All received. You can close the page."                                    | TJ-4; TJ-5; N-8        | R1       | W-06     |
| **TR-043** | If the last stop has no entry 30 minutes after its scheduled time and the phone has been out of contact for 15 minutes, the system shall text the signed-in driver to open the page. | TJ-4; N-9              | R1       | W-11     |
| **TR-044** | When No answer is pressed with no signal, the page shall at once show "Not sent", the office number, and the instruction to get signal or telephone before leaving the building.     | C-5.1; MR-3; RA 2; N-5 | R1       | W-06     |
| **TR-045** | The driver shall be able to change an entry until the route is finished.                                                                                                             | RA 3                   | R1       | W-06     |
| **TR-046** | If the driver records a stop while an earlier one is empty, the page shall ask for the earlier one.                                                                                  | INC-124; INC-038; N-3  | R1       | W-06     |
| **TR-047** | Each time the page reaches our server it shall report which past stops have no entry on the phone.                                                                                   | MR-6                   | R1       | W-06     |
| **TR-048** | If a phone's clock differs from our server's by more than 60 seconds, the record shall carry the corrected time and the phone's time.                                                | C-2.2; N-11            | R1       | W-06     |
| **TR-049** | If the driver has agreed, the page shall take one location reading at the moment a stop is recorded.                                                                                 | DH-2; TJ-6; N-23       | R1       | W-13     |
| **TR-050** | The page shall take no location reading at any other time.                                                                                                                           | TJ-6; RA 3             | R1       | W-13     |
| **TR-051** | An entry shall be accepted without a location if the driver refuses it or no reading comes within three seconds.                                                                     | C-2.2; N-23            | R1       | W-13     |

##### F. Door codes

| **No.**    | **Requirement**                                                                                                                                             | **Source**         | **Rel.** | **Item** |
|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|----------|----------|
| **TR-052** | An entry code or key-box code shall come to a phone only when the driver asks for it, for one stop on their own route.                                      | C-3.1; C-3.3; TJ-2 | R1       | W-07     |
| **TR-053** | On a volunteer's own phone a code shall not be written to storage.                                                                                          | C-3.3              | R1       | W-07     |
| **TR-054** | A code shall disappear five minutes after it appears, or when the driver records the stop, whichever is first.                                              | C-3.3; TJ-2        | R1       | W-07     |
| **TR-055** | If a code has not arrived in 8 seconds the page shall say so and show the office number.                                                                    | RA 1; INC-121      | R1       | W-07     |
| **TR-056** | For a building the office has marked as having no signal, the page shall tell the driver on the way there to open the code in the street before turning in. | N-26; RA 1, 2      | R1       | W-07     |
| **TR-057** | On an agency phone, codes for the assigned route shall be available with no signal, encrypted and cleared as in TR-029 and TR-030.                          | C-3.4; GP-8        | R1       | W-07     |
| **TR-058** | Every display of a code shall be recorded: who, which client, when, including displays made with no signal.                                                 | C-4.3; SB-4        | R1       | W-22     |

##### G. Changes after the lock

| **No.**    | **Requirement**                                                                                                                     | **Source**   | **Rel.** | **Item** |
|------------|-------------------------------------------------------------------------------------------------------------------------------------|--------------|----------|----------|
| **TR-059** | A change made in PlateRoute after the lock shall be on the driver's page within five minutes while the page is open and has signal. | BS-3; N-25   | R1       | W-04     |
| **TR-060** | The same change shall be texted to the route's signed-in drivers within five minutes if the stop is not yet recorded.               | BS-3; N-30   | R1       | W-11     |
| **TR-061** | A text shall contain the route number and a request to open the page, and no client information.                                    | C-6.1; C-1.4 | R1       | W-11     |
| **TR-062** | A stop taken off the route shall stay on the page, marked "Do not deliver".                                                         | RA 3         | R1       | W-04     |
| **TR-063** | If a driver has not opened the changed page within 10 minutes of the text, the board shall tell dispatch to telephone.              | BS-3         | R1       | W-11     |
| **TR-064** | A volunteer shall be able to stop texts, and the board shall then show "Telephone" for that driver.                                 | Survey; N-30 | R1       | W-11     |

##### H. Office board and alerts

| **No.**    | **Requirement**                                                                                                                                                                 | **Source**              | **Rel.** | **Item** |
|------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------|----------|----------|
| **TR-065** | One screen shall show today's Delivered, No answer, Refused, Not delivered and Not yet, in total and by route.                                                                  | CS-3                    | R1       | W-08     |
| **TR-066** | The board shall show an entry within one minute of our server receiving it.                                                                                                     | CS-3                    | R1       | W-08     |
| **TR-067** | Every stop without an outcome shall be shown as exactly one of: Not due, Late (10 minutes past schedule), No entry made, Phone out of contact since a stated time, or On paper. | MR-6; MR-1              | R1       | W-08     |
| **TR-068** | For each route the board shall show the last door reached, what happened there and the time.                                                                                    | DH-2; N-22              | R1       | W-08     |
| **TR-069** | The board shall open on the routes with an open alert, a stop with no entry made or a late-route warning, with the rest behind one press.                                       | BS-6                    | R1       | W-08     |
| **TR-070** | When a route is running more than 30 minutes behind schedule the board shall warn dispatch.                                                                                     | BS-4; N-6               | R1       | W-09     |
| **TR-071** | A No answer shall raise an alert to Client Services within 30 seconds of our server receiving it.                                                                               | MR-3; C-5.1             | R1       | W-09     |

… (the rest is in the original file)
