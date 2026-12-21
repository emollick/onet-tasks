# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NCAOA\_agreement\_exhibit\_C.pdf

[Open the file](inputs/NCAOA_agreement_exhibit_C.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
NCAOA-27-0418, Exhibit C
Page 1
EXHIBIT C
Electronic Service Verification and Handling of Client Information
to Provider Agreement NCAOA-27-0418 between the North Coast Area Office on Aging ("NCAOA")
and Doan Brook Senior Meals, Inc. ("Provider")
Term: January 1, 2027 through December 31, 2028. Executed October 9, 2026.
C-1   Definitions
1.1     "Participant" means a person receiving home-delivered meals under the Agreement.
1.2     "Service Date" means the calendar day on which a meal is delivered, in Eastern Time.
1.3     "Client Information" means information about an identified or identifiable Participant, in three
classes:
(a) Class 1: name and service address.
(b) Class 2: telephone number, emergency contact, meal type, allergies, and delivery
instructions.
(c) Class 3: entry codes, key-box codes and the whereabouts of hidden keys; diagnoses; physical,
functional or cognitive condition; case notes; and any comment, in whatever form, on a
Participant's condition or circumstances.
1.4     Route numbers, stop numbers and the Provider's internal reference numbers are not Client
Information if they stand alone.
1.5     "Provider Device" means a device owned or leased by the Provider, encrypted, and managed so
that the Provider can erase it from a distance. Every other device is a "Personal Device", whoever
carries it.
C-2   Verification of service
2.1     The Provider shall keep a verification record for each meal reported as a unit of service.
2.2     A verification record states: the Participant reference; the date and time the meal was handed over;
the service address, or the position of the device when the record was made; the name or number
of the person who delivered; and either the Participant's signature or the deliverer's attestation
that the meal was handed to the Participant or to a person authorized to receive it.
2.3     A record is electronic if it was made on a device at the time of service and reached the Provider's
system before the end of the Service Date. A record keyed in afterward from paper, or received
on a later day, is a paper record.
2.4     For Service Dates on and after April 1, 2027, at least 90 percent of units in each calendar month
shall be supported by electronic records. The remainder may be supported by paper records.
Below 90 percent, NCAOA may withhold payment for the units short of that level.
2.5     Each meal is reported once. Units reported more than once are disallowed and repaid, and the
Provider shall explain in writing how the duplication occurred.

--- page 2 of 3 ---
NCAOA-27-0418, Exhibit C
Page 2
2.6     The Provider shall send NCAOA a verification file for each calendar month by the tenth day of the
following month, beginning with the file for April 2027.
C-3   Where Client Information may be kept
3.1     Client Information shall be made available only to persons who need it for the service they are
performing on that Service Date.
3.2     Class 1 and Class 2 information may be stored on a Personal Device only if it is (a) limited to the
route assigned to that person on that Service Date; (b) encrypted while stored; and (c) deleted, or
made unreadable, no later than 11:59 p.m. on that Service Date.
3.3     Class 3 information shall not be stored on a Personal Device in any form or for any length of time.
It may be shown on the screen of a Personal Device at the moment it is needed for the service, if
it was obtained from the Provider's system for that purpose.
3.4     Class 1, 2 and 3 information may be stored on a Provider Device for the route assigned, subject to
3.2(b) and (c).
3.5     Class 3 information shall not be printed on a paper route sheet. Paper route sheets are to be
returned on the Service Date and destroyed after the records have been keyed.
3.6     If a device holding Client Information is lost or stolen the Provider shall end its access on learning
of the loss and notify NCAOA within 24 hours.
C-4   Access
4.1     Every person who sees Client Information shall be individually identified to the Provider's system.
Shared sign-ins are not permitted.
4.2     An application that displays Client Information on a Personal Device shall lock after no more than
15 minutes without use and shall require the person to authenticate again before Client
Information is shown.
4.3     The Provider shall record each display of Class 3 information: by whom, for which Participant,
and when.
C-5   Participant safety
5.1     When a Participant does not answer at the time of delivery, the fact shall reach the Provider's office
within 15 minutes of the attempt.
5.2     When delivery to a Participant has not been confirmed, the Provider shall have begun to contact
the Participant, or the Participant's emergency contact, within 60 minutes after the scheduled
time.
5.3     For the purposes of 5.2 a delivery that cannot be shown in the Provider's system as made is a
delivery not confirmed.
C-6   Messages
6.1     Text messages, electronic mail and device notices sent to any person in connection with the service
shall not contain Client Information of any class.

--- page 3 of 3 ---
NCAOA-27-0418, Exhibit C
Page 3
C-7   Records
7.1     Verification records, and the records required by 4.3, shall be kept for six years after the end of the
Term and produced within five business days of a request.
C-8   Approval and interpretation
8.1     The Provider shall give NCAOA a written description of how any electronic verification system
stores, protects and deletes Client Information at least 45 days before the system is first used in
service. A trial notified to NCAOA before the Term began is not affected.
8.2     Questions on the meaning of this Exhibit are answered by NCAOA in writing. NCAOA aims to
reply within 15 business days.
```

## PlateRoute\_Connect\_guide\_rev14.pdf

[Open the file](inputs/PlateRoute_Connect_guide_rev14.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
PlateRoute Connect 3.2, revision 14, June 2026
Page 1
PlateRoute Connect
Integration guide for customers on the Standard plan. Connect version 3.2. Document revision 14, June
2026.
PlateRoute is a product of Norwalk Meal Systems, Norwalk, Ohio.
1. What Connect does
Connect lets your own software read routes and clients from PlateRoute and record what happened at each
stop. It is a JSON interface over HTTPS. Everything that can be done through Connect can also be done by a
person in the PlateRoute office screens. The reverse is not true: see section 8.
2. Access
Connect uses a client ID and secret issued to your organization. Exchange them for an access token, which
lasts 60 minutes. Connect is meant for use between servers. Do not place the secret or a token in a web
page or on a phone: a token opens every client record you have, and there is no way to limit one to a route or
a person.
3. Limits on the Standard plan
Limit
Value
Notes
Requests
30 in any 60 seconds
Counted for the customer account as a whole: all client IDs, all
software, and PlateRoute display products.
Over the limit
Status 429
The refused request still counts. The Retry-After header gives
the number of seconds to wait.
Sustained excess
Account paused for 15
minutes
Happens after more than 5 minutes in a row over the limit.
During the pause every request is refused, including those
from display products.
Request size
256 KB
Response time
Typically 1 to 3 seconds
Requests that have not finished after 30 seconds return status
504. See section 7.
Maintenance
2:00 to 4:00 a.m. Eastern,
daily
Connect is not available.
The Plus plan allows 300 requests in 60 seconds. Contact your account manager.
4. Reading the day
4.1 Route for a date
GET /v3/routes/{route_no}/days/{date}
Returns the stops on one route in order, with stop ID, client reference, name, address, scheduled time and
meal code. One request per route. Before the route is locked the list is a draft and carries "locked":
false. Once it is locked the list carries "locked": true with the time of the lock.
{
  "route": "12", "date": "2026-05-06", "locked": true,
  "locked_at": "2026-05-06 09:30",
  "stops": [
    { "stop_id": "12050601", "seq": 1, "client_ref": "C100217",

--- page 2 of 3 ---
PlateRoute Connect 3.2, revision 14, June 2026
Page 2
      "name": "M. Okafor", "address": "22 Sample St",
      "scheduled": "2026-05-06 11:05", "meal_code": "REG-HOT" }, ...
  ]
}
4.2 Client detail
GET /v3/clients/{client_ref}
One client per request. There is no call that returns several clients together. The whole record is returned and
fields cannot be selected.
{
  "client_ref": "C100217", "name": "M. Okafor",
  "phone": "419-555-0143", "emergency_contact": "419-555-0188",
  "diet": ["low sodium"], "allergies": [],
  "delivery_instructions": "Side door, not the porch. Dog in yard.",
  "entry_code": "4471#", "key_box": null,
  "conditions": ["CHF", "mild cognitive impairment"],
  "case_note_latest": "Daughter moved out in July. ...",
  "updated_at": "2026-05-05 16:05"
}
4.3 Changes
GET /v3/changes?since={date and time}
Returns, in one request, every stop that was added, removed or held and every client record that was edited
since the time given, for all routes. References only. Read the route or the client again to see the new values.
5. Recording results
Recording one stop takes two requests, in this order.
5.1 Outcome
POST /v3/stops/{stop_id}/outcomes
{ "outcome": "DELIVERED", "at": "2026-05-06 11:09" }
Outcome is one of DELIVERED, NO_ANSWER, REFUSED, MISSED. Every successful call adds an
outcome to the stop and returns its outcome_id. Each DELIVERED outcome produces one unit of service.
An outcome cannot be changed or removed through Connect.
5.2 Verification
POST /v3/outcomes/{outcome_id}/verification
{ "delivered_by": "driver-17", "attested": true, "lat": 41.24, "lon": -82.61 }
Position is optional. A second verification for the same outcome replaces the first.
5.3 Reading back
GET /v3/stops/{stop_id}/outcomes
Returns the outcomes held for a stop, oldest first. An empty list means none.
6. Closing the day
The service day closes at 2:30 p.m. local time. Outcomes sent after the close, for that day or an earlier one,
are accepted with status 202 and placed in the exceptions list. They do not produce a unit until somebody in
your office opens each one and confirms it.

--- page 3 of 3 ---
PlateRoute Connect 3.2, revision 14, June 2026
Page 3
7. Errors
Status
Meaning
What to do
400
The request is malformed
Correct it. Do not send it again unchanged.
401
Token missing or expired
Get a new token.
404
No such route, client or stop
The stop may have been removed since you read the
route.
409
Route is being locked
Wait 30 seconds.
429
Over the limit, or account paused
Wait for the time in Retry-After.
504
PlateRoute did not finish in 30 seconds
The work may or may not have been done.
8. What Connect does not do
•  It does not call your software when something changes. Your software has to ask.
•  It does not accept results for several stops in one request.
•  It does not recognize a request it has already received. Two identical outcome requests produce two
outcomes.
•  It does not merge or cancel duplicate units. Use Units > Corrections in the office screens.
9. Dates and times
All dates and times are the local time of the customer account, written without an offset. Connect does not
adjust for daylight saving. A time sent in UTC is stored as if it were local.
10. Changes since revision 13
Section
Change
3
Account pause raised from 10 to 15 minutes.
4.3
Edits to client records are now included.
5.2
Latitude and longitude made optional.
6
Close of day is now fixed at 2:30 p.m. for Standard plan customers.
```

## WT-04\_requirements\_standard.docx

[Open the file](inputs/WT-04_requirements_standard.docx) · Word document, 38 KB

**WT-04: How we write technical requirements**

Web Team standard. Version 3, approved by the steering committee March 2025. Owner: Ryan Espinoza.

#### What the document is for

A requirements specification says what the system has to do and how well, so that whoever builds it and whoever pays for it have agreed on the same thing. It is signed by the steering committee before any hours are booked. The committee is not technical and reads the summary. The developers read everything.

#### Each requirement

- Has its own number, TR-001 onward, and one obligation, written with "shall".

- Can be shown to be met or not met. "Fast", "secure", "easy", "reliable" and "real time" are not requirements until there is a number or a yes-or-no condition behind them.

- Says where it comes from: interview paragraph, agreement clause, guide section, or a figure from the data. If it comes from your own professional knowledge, say that.

- Says which release it belongs to and which sizing item pays for it.

- Describes what is needed, not what to build it with. Languages, frameworks, database design and hosting products are decided later, in another document.

#### Each request

People are owed an answer. Every request made in the interviews is listed with one outcome: accepted, changed, deferred or declined. Anything other than accepted needs a reason the person who asked would understand, and what they get instead.

#### Numbers

A limit, a time or a capacity that somebody will design to has its working in the workbook, from the source figures to the result. State the assumption where you had to make one. Figures are for the full service, not for a trial.

#### What is still open

A decision that is not ours to make is listed with the person who makes it, the date it is needed by, and what we will do if no answer comes.

#### Summary

One page, first in the document. What will be built, what will not, what it depends on, and what the committee is being asked to decide.

## incident\_log\_2026.xlsx

[Open the file](inputs/incident_log_2026.xlsx) · Excel workbook, 10 KB

**Sheet: 2026 home delivery**

| Incident log 2026 - home-delivered meals. January 1 to November 13. Extract, client names removed. |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Incident | Date | Route | Type (front desk) | Scheduled | When it happened | When the office knew | What happened | Outcome | Logged by |
| INC-26-004 | 2026-01-08 | R-12 | No answer | 11:20 | 11:24 | 13:40 | Driver wrote "no ans" on the sheet and carried on. We saw it when the sheet came back with the carriers. | Client at daughter's. Meal re-sent Friday. | M. Rahman |
| INC-26-006 | 2026-01-13 | R-31 | Change not passed on | 11:42 |   | 12:30 | Client went into Fairview overnight, son called 9:58. Left a voicemail for the driver. Meal carried to an empty house. | Meal wasted. | B. Stone |
| INC-26-009 | 2026-01-21 | R-58 | Driver whereabouts | 12:02 | 12:09 | 14:05 | Client Services asked at 1:00 whether R-58 had been to the door yet and nobody could say. Sheet shows driver was there 12:09, no answer. Neighbor had already driven client to clinic. | Contact made 2:30 pm. | B. Stone |
| INC-26-011 | 2026-01-29 | R-20 | Access | 11:35 | 11:37 | 11:52 | Door code on sheet was the old one. Driver called dispatch, 15 minutes outside at 9 degrees. | Delivered late. Code corrected in PlateRoute. | M. Rahman |
| INC-26-013 | 2026-02-03 | R-45 | Late route | 12:15 | 13:20 | 12:50 | Lake effect, I-90 closed at Dead Man's Curve. Driver phoned in, knew he was an hour behind. | All delivered. Two clients phoned us first. | M. Rahman |
| INC-26-016 | 2026-02-10 | R-07 | No answer | 11:08 | 11:15 | 13:22 | Driver knocked twice, left. Reported when she got back to the dock. | Client had not heard. Hearing aid battery. | B. Stone |
| INC-26-018 | 2026-02-12 | R-66 | Change not passed on | 11:50 |   | 13:30 | Client moved to the 2nd floor unit at her sister's for two weeks. Note entered 10:05 after sheets printed. | Delivered next day. | M. Rahman |
| INC-26-020 | 2026-02-18 | R-25 | Diet or count | 11:31 | 11:31 | 11:45 | Regular meal left for a renal client. Label and sheet disagreed. | Swapped by kitchen runner. | M. Rahman |
| INC-26-023 | 2026-02-24 | R-31 | Driver whereabouts | 12:20 |   | 13:10 | Trying to reach driver to say skip the last stop (client at dialysis). Phone off, as he should when driving. Could not get the message to him. | Meal wasted. | front desk |
| INC-26-026 | 2026-03-03 | R-49 | No answer | 12:11 | 12:14 | 14:10 | No answer at the door. Written on sheet. Sheet handed in with three others at 2:10. | Client in shower. Fine. | M. Rahman |
| INC-26-031 | 2026-03-10 | R-63 | Driver whereabouts | 11:46 | 11:52 | 14:20 | Driver at the door 11:52, knocked, waited, no answer, wrote it on the sheet and finished the route. Sheet came in at 1:48, was read at 2:20. Wellness call made 2:24, no reply. Cleveland EMS found client on kitchen floor, conscious, about 2:50. Board asked whether we knew where the driver was. | Hospitalized, broken hip. Home April 2. Reported to funder. | front desk |
| INC-26-033 | 2026-03-12 | R-14 | Change not passed on | 11:22 |   | 12:40 | Hold requested 10:12. Driver had left at 10:45 with the old sheet. | Meal wasted. | B. Stone |
| INC-26-036 | 2026-03-19 | R-27 | Access | 11:38 | 11:41 | 12:05 | New driver had no code for S-2704 and no signal in the lot to call from. Walked back to the street. | Delivered late, 4 clients. | front desk |
| INC-26-038 | 2026-03-25 | R-52 | Missed meal | 12:24 |   | 15:30 | Last stop on page two of the sheet. Driver did not turn the page. | Client called us. Frozen meal taken out by staff. | B. Stone |
| INC-26-041 | 2026-04-02 | R-83 | No answer | 11:50 | 11:55 | 13:10 | Reported at the dock. | Client asleep. | B. Stone |
| INC-26-043 | 2026-04-09 | R-09 | Driver whereabouts | 11:12 | 11:16 | 13:31 | Niece phoned noon to ask if lunch had come. We could not tell her. Driver had been at 11:16 and got no answer. | Niece went over. Client had fallen, not hurt. | M. Rahman |
| INC-26-045 | 2026-04-14 | R-71 | Change not passed on | 11:29 |   | 12:15 | Add-on for today entered 9:56. Not on the sheet. | Frozen meal taken out by staff. | B. Stone |
| INC-26-048 | 2026-04-22 | R-16 | Diet or count | 11:15 | 11:15 | 11:20 | Short one pureed meal at the dock. Found out at the door. | Runner took it out. | M. Rahman |
| INC-26-050 | 2026-04-28 | R-36 | No answer | 12:05 | 12:07 | 14:02 | Two no-answers on one sheet, both the same building. Fire alarm test, everyone was outside. | Both fine. | B. Stone |
| INC-26-053 | 2026-05-05 | R-22 | Change not passed on | 10:58 |   | 12:20 | Client died over the weekend. Family told us 9:50 Tuesday. Driver knocked. | Director called family to apologize. | M. Rahman |
| INC-26-055 | 2026-05-07 | R-61 | Access | 12:16 | 12:20 | 12:45 | Entry code changed by building May 1. Nobody told us. S-6109, no bars in the loading court. | 3 clients late. | M. Rahman |
| INC-26-058 | 2026-05-14 | R-80 | Late route | 12:28 | 13:12 | 12:40 | Started 40 minutes late, carriers not ready. Driver told us at the dock. | All delivered. | M. Rahman |
| INC-26-060 | 2026-05-20 | R-41 | No answer | 11:06 | 11:10 | 13:15 | Client had asked us to ring twice and wait. Driver was a floater, did not know. Left after a minute. | Client upset, meal re-sent. | B. Stone |
| INC-26-062 | 2026-05-28 | R-05 | Missed meal | 11:24 |   | 14:40 | Two brothers, two meals, same address. One delivered. | Second taken out by staff. | front desk |
| INC-26-065 | 2026-06-04 | R-39 | Driver whereabouts | 12:10 |   | 13:05 | Wanted to turn the driver round for an added meal near Kinsman. No way to get word to her. | Staff drove it. | M. Rahman |
| INC-26-068 | 2026-06-11 | R-18 | No answer | 11:53 | 11:58 | 13:38 | Door open, no reply, driver did not go in (correct). Told us at the dock. | Client in the garden. | front desk |
| INC-26-071 | 2026-06-17 | R-77 | Driver whereabouts | 12:06 |   | 12:55 | Van died on Kinsman Rd. Driver's phone was dead too. He borrowed one to call at 12:55. Seven meals past temperature. | Replacement meals sent 2:10. | front desk |
| INC-26-073 | 2026-06-23 | R-02 | Change not passed on | 11:05 |   | 12:00 | Client phoned 10:02 to cancel, out for the day. | Meal wasted. | M. Rahman |
| INC-26-076 | 2026-06-30 | R-34 | Access | 11:19 | 11:22 | 11:40 | Key box code missing from sheet. | Delivered late. | M. Rahman |
| INC-26-079 | 2026-07-08 | R-55 | Driver whereabouts | 12:11 | 12:20 | 14:12 | Heat advisory day. Client Services wanted to know who had been seen by noon. Driver had been and got no answer. | Client had moved to cooling center. | M. Rahman |
| INC-26-082 | 2026-07-15 | R-13 | No answer | 11:28 | 11:31 | 13:20 | Reported at the dock. | Client at barber. | M. Rahman |
| INC-26-085 | 2026-07-21 | R-47 | Change not passed on | 11:33 |   | 13:00 | Allergy added (shellfish) 10:08, kitchen had it, driver did not. Driver handed over the wrong of two meals. | Not eaten. Near miss. | B. Stone |
| INC-26-087 | 2026-07-29 | R-60 | Diet or count | 11:40 | 11:40 | 11:44 | Two diabetic meals short. | Runner. | front desk |
| INC-26-090 | 2026-08-05 | R-72 | Access | 11:48 | 11:50 | 12:10 | Code correct, panel broken. Super let driver in. | Delivered late. | M. Rahman |
| INC-26-092 | 2026-08-11 | R-29 | Change not passed on | 12:07 |   | 13:25 | Client home from hospital early, restart entered 9:52. | Frozen meal. | front desk |
| INC-26-095 | 2026-08-18 | R-88 | No answer | 11:42 | 11:48 | 14:00 | On the sheet. Sheet came back in the driver's bag next morning for two of the stops. | Client fine, slept in. | B. Stone |
| INC-26-097 | 2026-08-26 | R-11 | Late route | 12:20 | 13:05 | 13:15 | Train across E. 55th, then a second one. | All delivered. | front desk |
| INC-26-099 | 2026-09-02 | R-53 | Change not passed on | 11:54 |   | 12:45 | Hold put in 10:20. | Meal wasted. | front desk |
| INC-26-102 | 2026-09-10 | R-27 | Access | 11:40 | 11:44 | 12:15 | Substitute driver, S-2704. Code was on the regular driver's own card, not on the sheet. | 4 clients late. | front desk |
| INC-26-105 | 2026-09-16 | R-42 | No answer | 12:09 | 12:13 | 13:49 | Reported at the dock. | Client at pharmacy. | front desk |
| INC-26-107 | 2026-09-22 | R-19 | Missed meal | 11:17 |   | 15:05 | Page lost. Client did not call because she "didn't want to be a bother". | Staff visit, apology. | M. Rahman |
| INC-26-110 | 2026-09-30 | R-68 | Change not passed on | 12:13 |   | 13:20 | Daughter asked us to use the side door, porch being torn out. Entered 10:15. | Driver gave up, no meal. | B. Stone |
| INC-26-112 | 2026-10-06 | R-35 | Late route | 12:27 | 13:10 | 12:35 | Funeral procession and road works. | All delivered. | front desk |
| INC-26-114 | 2026-10-14 | R-03 | Diet or count | 11:27 | 11:27 | 11:31 | Extra meal on the route, no client for it. | None. | front desk |
| INC-26-117 | 2026-10-22 | all | System |   | 9:53 | 9:55 | Production board at Main kitchen blank for 15 minutes from 9:53. Came back by itself. Plating went by shouting. | 12 carriers repacked. IT told. | B. Stone |
| INC-26-119 | 2026-10-27 | R-30 | No answer | 12:17 | 12:22 | 14:00 | Not a pilot route. On the sheet. | Client fine. | front desk |
| INC-26-121 | 2026-11-04 | R-61 | Access | 12:43 | 12:30 | 12:41 | Pilot driver. Code page would not load in the court. Read it off an old paper sheet. | Delivered. | front desk |
| INC-26-124 | 2026-11-10 | R-38 | Missed meal | 11:20 |   | 13:15 | Pilot route. No entry made and nobody looked, we assumed the phone had not caught up. Meal found in the carrier. | Frozen meal taken 2:45 pm. | front desk |

## pilot\_log\_readme.txt

[Open the file](inputs/pilot_log_readme.txt) · text, 1 KB

```
PILOT STOP LOG - what is in the file
Gabriel Pierce, IT. November 13, 2026

pilot_stop_log_2026-10-19_to_11-13.csv
One line per stop on the 14 pilot routes, 19 service days. No service on
Veterans Day, November 11. Stops on hold that day are not in the file, so the
numbers in "seq" can skip.

service_date      day of service
route, seq        route number, position on the route
stop_id           PlateRoute stop ID
client_ref        PlateRoute client reference
site_id           our own number for the building or house
site_type         House / Apartment building
entry_code        Y if the building has an entry code or key box
scheduled_local   scheduled time, Eastern
recorded_local    when the driver pressed the button, from the phone's clock
received_utc      when our server got it, UTC
outcome           DELIVERED / NO ANSWER / REFUSED
                  MISSED was filled in by the office afterward
signal_curb       data signal when the stop was opened on arrival (ok/weak/none)
signal_door       data signal when the button was pressed (ok/weak/none)
driver_id         volunteer who was signed in
phone             system version the phone reported
remarks           office remarks

The page checked the signal by asking our server for a small file. "weak" is
more than 4 seconds. "none" is no answer.

Pilot drivers were whoever normally drives those routes. We did not choose them
for their phones.
```

## pilot\_stop\_log\_2026-10-19\_to\_11-13.csv

[Open the file](inputs/pilot_stop_log_2026-10-19_to_11-13.csv) · CSV table, 524 KB

| service\_date | route | seq | stop\_id | client\_ref | site\_id | site\_type | entry\_code | scheduled\_local | recorded\_local | received\_utc | outcome | signal\_curb | signal\_door | driver\_id | phone |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-10-19 | R-04 | 1 | 04101901 | C20601 | S-0401 | Apartment building | N | 2026-10-19 10:42 | 2026-10-19 10:48:56 | 2026-10-19T14:49:25Z | DELIVERED | ok | ok | V-0258 | Android 13 |
| 2026-10-19 | R-04 | 2 | 04101902 | C18483 | S-0402 | House | N | 2026-10-19 10:50 | 2026-10-19 10:54:39 | 2026-10-19T14:58:39Z | DELIVERED | weak | none | V-0258 | Android 13 |
| 2026-10-19 | R-04 | 3 | 04101903 | C14419 | S-0403 | Apartment building | Y | 2026-10-19 10:57 | 2026-10-19 11:00:28 | 2026-10-19T15:07:00Z | DELIVERED | ok | none | V-0258 | Android 13 |
| 2026-10-19 | R-04 | 4 | 04101904 | C33983 | S-0403 | Apartment building | Y | 2026-10-19 11:05 | 2026-10-19 11:04:48 | 2026-10-19T15:06:24Z | DELIVERED | ok | none | V-0258 | Android 13 |
| 2026-10-19 | R-04 | 5 | 04101905 | C31247 | S-0404 | Apartment building | Y | 2026-10-19 11:12 | 2026-10-19 11:17:25 | 2026-10-19T15:36:28Z | NO ANSWER | ok | none | V-0258 | Android 13 |
| 2026-10-19 | R-04 | 6 | 04101906 | C34994 | S-0404 | Apartment building | Y | 2026-10-19 11:20 | 2026-10-19 11:24:53 | 2026-10-19T15:37:04Z | DELIVERED | ok | none | V-0258 | Android 13 |
| 2026-10-19 | R-04 | 7 | 04101907 | C36473 | S-0404 | Apartment building | Y | 2026-10-19 11:28 | 2026-10-19 11:33:28 | 2026-10-19T15:38:20Z | DELIVERED | weak | none | V-0258 | Android 13 |
| 2026-10-19 | R-04 | 8 | 04101908 | C37468 | S-0405 | House | N | 2026-10-19 11:35 | 2026-10-19 11:38:36 | 2026-10-19T15:39:12Z | DELIVERED | ok | ok | V-0258 | Android 13 |
| 2026-10-19 | R-04 | 9 | 04101909 | C48903 | S-0406 | House | N | 2026-10-19 11:43 | 2026-10-19 11:48:33 | 2026-10-19T15:49:03Z | DELIVERED | ok | ok | V-0258 | Android 13 |
| 2026-10-19 | R-04 | 10 | 04101910 | C42014 | S-0407 | House | N | 2026-10-19 11:50 | 2026-10-19 11:56:48 | 2026-10-19T15:57:25Z | DELIVERED | ok | ok | V-0258 | Android 13 |
| 2026-10-19 | R-04 | 11 | 04101911 | C13192 | S-0408 | House | N | 2026-10-19 11:58 | 2026-10-19 12:03:02 | 2026-10-19T16:03:34Z | DELIVERED | ok | weak | V-0258 | Android 13 |
| 2026-10-19 | R-04 | 12 | 04101912 | C36162 | S-0409 | Apartment building | Y | 2026-10-19 12:06 | 2026-10-19 12:11:25 | 2026-10-19T16:21:25Z | DELIVERED | ok | none | V-0258 | Android 13 |
| 2026-10-19 | R-04 | 13 | 04101913 | C26616 | S-0409 | Apartment building | Y | 2026-10-19 12:13 | 2026-10-19 12:17:04 | 2026-10-19T16:20:17Z | DELIVERED | ok | none | V-0258 | Android 13 |
| 2026-10-19 | R-04 | 14 | 04101914 | C18558 | S-0410 | Apartment building | Y | 2026-10-19 12:21 | 2026-10-19 12:25:10 | 2026-10-19T16:25:50Z | DELIVERED | weak | ok | V-0258 | Android 13 |
| 2026-10-19 | R-04 | 15 | 04101915 | C22163 | S-0411 | Apartment building | Y | 2026-10-19 12:28 | 2026-10-19 12:35:59 | 2026-10-19T16:38:27Z | DELIVERED | ok | none | V-0258 | Android 13 |
| 2026-10-19 | R-09 | 2 | 09101902 | C11958 | S-0902 | Apartment building | N | 2026-10-19 11:20 | 2026-10-19 11:23:39 | 2026-10-19T15:24:14Z | DELIVERED | weak | weak | V-0425 | Android 15 |
| 2026-10-19 | R-09 | 3 | 09101903 | C45908 | S-0903 | House | N | 2026-10-19 11:27 | 2026-10-19 11:34:57 | 2026-10-19T15:35:34Z | DELIVERED | ok | ok | V-0425 | Android 15 |
| 2026-10-19 | R-09 | 4 | 09101904 | C24856 | S-0904 | House | N | 2026-10-19 11:35 | 2026-10-19 11:42:49 | 2026-10-19T15:43:21Z | DELIVERED | ok | ok | V-0425 | Android 15 |
| 2026-10-19 | R-09 | 5 | 09101905 | C16467 | S-0905 | Apartment building | N | 2026-10-19 11:42 | 2026-10-19 11:46:13 | 2026-10-19T15:46:41Z | DELIVERED | ok | ok | V-0425 | Android 15 |
| 2026-10-19 | R-09 | 6 | 09101906 | C23456 | S-0906 | House | N | 2026-10-19 11:50 | 2026-10-19 11:55:05 | 2026-10-19T15:55:31Z | DELIVERED | ok | ok | V-0425 | Android 15 |
| 2026-10-19 | R-09 | 7 | 09101907 | C38894 | S-0907 | Apartment building | Y | 2026-10-19 11:58 | 2026-10-19 12:00:45 | 2026-10-19T16:49:36Z | DELIVERED | ok | none | V-0425 | Android 15 |
| 2026-10-19 | R-09 | 8 | 09101908 | C44787 | S-0907 | Apartment building | Y | 2026-10-19 12:05 | 2026-10-19 12:06:23 | 2026-10-19T16:06:34Z | DELIVERED | ok | weak | V-0425 | Android 15 |
| 2026-10-19 | R-09 | 9 | 09101909 | C46185 | S-0908 | House | N | 2026-10-19 12:13 | 2026-10-19 12:46:31 | 2026-10-19T16:46:43Z | DELIVERED | ok | ok | V-0425 | Android 15 |
| 2026-10-19 | R-09 | 10 | 09101910 | C10208 | S-0909 | House | N | 2026-10-19 12:20 | 2026-10-19 12:53:15 | 2026-10-19T16:53:24Z | DELIVERED | ok | ok | V-0425 | Android 15 |
| 2026-10-19 | R-09 | 11 | 09101911 | C19019 | S-0910 | Apartment building | Y | 2026-10-19 12:28 | 2026-10-19 12:58:03 | 2026-10-19T17:15:05Z | DELIVERED | ok | none | V-0425 | Android 15 |
| 2026-10-19 | R-09 | 12 | 09101912 | C10183 | S-0910 | Apartment building | Y | 2026-10-19 12:36 | 2026-10-19 13:10:48 | 2026-10-19T17:15:18Z | DELIVERED | weak | none | V-0425 | Android 15 |
| 2026-10-19 | R-09 | 13 | 09101913 | C33467 | S-0911 | Apartment building | Y | 2026-10-19 12:43 | 2026-10-19 13:17:45 | 2026-10-19T17:18:02Z | DELIVERED | weak | weak | V-0425 | Android 15 |
| 2026-10-19 | R-13 | 1 | 13101901 | C17743 | S-1301 | House | N | 2026-10-19 10:42 | 2026-10-19 10:40:42 | 2026-10-19T14:41:00Z | DELIVERED | ok | ok | V-0140 | Android 13 |
| 2026-10-19 | R-13 | 2 | 13101902 | C30911 | S-1302 | House | N | 2026-10-19 10:50 | 2026-10-19 10:50:01 | 2026-10-19T14:50:11Z | DELIVERED | ok | ok | V-0140 | Android 13 |
| 2026-10-19 | R-13 | 3 | 13101903 | C44524 | S-1303 | House | N | 2026-10-19 10:57 | 2026-10-19 10:56:21 | 2026-10-19T14:56:56Z | DELIVERED | ok | ok | V-0140 | Android 13 |
| 2026-10-19 | R-13 | 4 | 13101904 | C24808 | S-1304 | Apartment building | N | 2026-10-19 11:05 | 2026-10-19 11:10:11 | 2026-10-19T15:10:48Z | NO ANSWER | ok | ok | V-0140 | Android 13 |
| 2026-10-19 | R-13 | 5 | 13101905 | C13147 | S-1305 | Apartment building | Y | 2026-10-19 11:12 | 2026-10-19 11:16:03 | 2026-10-19T15:18:17Z | REFUSED | ok | none | V-0140 | Android 13 |
| 2026-10-19 | R-13 | 7 | 13101907 | C30883 | S-1306 | Apartment building | Y | 2026-10-19 11:28 | 2026-10-19 11:31:52 | 2026-10-19T15:36:55Z | DELIVERED | ok | none | V-0140 | Android 13 |
| 2026-10-19 | R-13 | 8 | 13101908 | C21358 | S-1307 | House | N | 2026-10-19 11:35 | 2026-10-19 11:39:11 | 2026-10-19T15:39:35Z | DELIVERED | ok | ok | V-0140 | Android 13 |
| 2026-10-19 | R-13 | 9 | 13101909 | C40427 | S-1308 | Apartment building | Y | 2026-10-19 11:43 | 2026-10-19 11:43:03 | 2026-10-19T15:43:16Z | DELIVERED | ok | ok | V-0140 | Android 13 |
| 2026-10-19 | R-13 | 10 | 13101910 | C47575 | S-1308 | Apartment building | Y | 2026-10-19 11:50 | 2026-10-19 11:48:14 | 2026-10-19T15:48:42Z | DELIVERED | ok | ok | V-0140 | Android 13 |
| 2026-10-19 | R-13 | 11 | 13101911 | C26157 | S-1308 | Apartment building | Y | 2026-10-19 11:58 | 2026-10-19 11:54:53 | 2026-10-19T15:55:26Z | DELIVERED | ok | ok | V-0140 | Android 13 |
| 2026-10-19 | R-13 | 12 | 13101912 | C47963 | S-1309 | House | N | 2026-10-19 12:06 | 2026-10-19 12:02:52 | 2026-10-19T16:03:08Z | NO ANSWER | weak | ok | V-0140 | Android 13 |
| 2026-10-19 | R-13 | 13 | 13101913 | C14477 | S-1310 | House | N | 2026-10-19 12:13 | 2026-10-19 12:12:11 | 2026-10-19T16:12:14Z | DELIVERED | ok | weak | V-0140 | Android 13 |
| 2026-10-19 | R-13 | 14 | 13101914 | C14269 | S-1311 | Apartment building | Y | 2026-10-19 12:21 | 2026-10-19 12:19:37 | 2026-10-19T16:23:52Z | DELIVERED | ok | none | V-0140 | Android 13 |
| 2026-10-19 | R-18 | 1 | 18101901 | C18020 | S-1801 | Apartment building | Y | 2026-10-19 11:12 | 2026-10-19 11:15:13 | 2026-10-19T15:28:37Z | DELIVERED | ok | none | V-0741 | iOS 17.7 |
| 2026-10-19 | R-18 | 2 | 18101902 | C20429 | S-1801 | Apartment building | Y | 2026-10-19 11:20 | 2026-10-19 11:20:48 | 2026-10-19T15:27:16Z | DELIVERED | ok | none | V-0741 | iOS 17.7 |
| 2026-10-19 | R-18 | 3 | 18101903 | C39076 | S-1802 | House | N | 2026-10-19 11:27 | 2026-10-19 11:30:45 | 2026-10-19T15:39:13Z | DELIVERED | ok | none | V-0741 | iOS 17.7 |
| 2026-10-19 | R-18 | 4 | 18101904 | C43802 | S-1803 | House | N | 2026-10-19 11:35 | 2026-10-19 11:41:56 | 2026-10-19T15:42:07Z | DELIVERED | ok | ok | V-0741 | iOS 17.7 |
| 2026-10-19 | R-18 | 5 | 18101905 | C44658 | S-1804 | House | N | 2026-10-19 11:42 | 2026-10-19 11:51:22 | 2026-10-19T15:51:35Z | DELIVERED | ok | ok | V-0741 | iOS 17.7 |
| 2026-10-19 | R-18 | 6 | 18101906 | C33065 | S-1805 | House | N | 2026-10-19 11:50 | 2026-10-19 11:54:36 | 2026-10-19T15:54:38Z | DELIVERED | ok | ok | V-0741 | iOS 17.7 |
| 2026-10-19 | R-18 | 7 | 18101907 | C29480 | S-1806 | Apartment building | Y | 2026-10-19 11:58 | 2026-10-19 12:01:28 | 2026-10-19T16:01:55Z | DELIVERED | ok | ok | V-0741 | iOS 17.7 |
| 2026-10-19 | R-18 | 8 | 18101908 | C35562 | S-1806 | Apartment building | Y | 2026-10-19 12:05 | 2026-10-19 12:09:44 | 2026-10-19T16:21:18Z | DELIVERED | ok | none | V-0741 | iOS 17.7 |
| 2026-10-19 | R-18 | 9 | 18101909 | C12753 | S-1806 | Apartment building | Y | 2026-10-19 12:13 | 2026-10-19 12:15:47 | 2026-10-19T16:20:59Z | DELIVERED | ok | none | V-0741 | iOS 17.7 |
| 2026-10-19 | R-18 | 10 | 18101910 | C33911 | S-1807 | Apartment building | Y | 2026-10-19 12:20 | 2026-10-19 12:22:52 | 2026-10-19T16:39:59Z | DELIVERED | weak | none | V-0741 | iOS 17.7 |
| 2026-10-19 | R-18 | 11 | 18101911 | C48104 | S-1807 | Apartment building | Y | 2026-10-19 12:28 | 2026-10-19 12:26:49 | 2026-10-19T16:27:26Z | DELIVERED | ok | ok | V-0741 | iOS 17.7 |
| 2026-10-19 | R-27 | 1 | 27101901 | C44309 | S-2701 | House | N | 2026-10-19 11:12 | 2026-10-19 11:25:44 | 2026-10-19T15:26:14Z | DELIVERED | ok | ok | V-0441 | Android 13 |
| 2026-10-19 | R-27 | 2 | 27101902 | C38507 | S-2702 | House | N | 2026-10-19 11:20 | 2026-10-19 11:28:38 | 2026-10-19T15:29:06Z | DELIVERED | ok | ok | V-0441 | Android 13 |
| 2026-10-19 | R-27 | 3 | 27101903 | C29169 | S-2703 | House | N | 2026-10-19 11:27 | 2026-10-19 11:37:51 | 2026-10-19T15:38:24Z | DELIVERED | ok | ok | V-0441 | Android 13 |
| 2026-10-19 | R-27 | 4 | 27101904 | C27511 | S-2704 | Apartment building | Y | 2026-10-19 11:35 | 2026-10-19 11:50:07 | 2026-10-19T16:14:51Z | DELIVERED | none | none | V-0441 | Android 13 |
| 2026-10-19 | R-27 | 5 | 27101905 | C11731 | S-2704 | Apartment building | Y | 2026-10-19 11:42 | 2026-10-19 11:55:51 | 2026-10-19T16:14:01Z | DELIVERED | none | none | V-0441 | Android 13 |
| 2026-10-19 | R-27 | 6 | 27101906 | C30711 | S-2704 | Apartment building | Y | 2026-10-19 11:50 | 2026-10-19 12:03:00 | 2026-10-19T16:16:31Z | DELIVERED | none | none | V-0441 | Android 13 |
| 2026-10-19 | R-27 | 7 | 27101907 | C26944 | S-2704 | Apartment building | Y | 2026-10-19 11:58 | 2026-10-19 12:11:05 | 2026-10-19T16:12:56Z | DELIVERED | none | none | V-0441 | Android 13 |
| 2026-10-19 | R-27 | 8 | 27101908 | C14214 | S-2705 | House | N | 2026-10-19 12:05 | 2026-10-19 12:18:37 | 2026-10-19T16:18:57Z | DELIVERED | ok | weak | V-0441 | Android 13 |

… (3,502 more rows and more columns in the original file)

## ride\_along\_notes.docx

[Open the file](inputs/ride_along_notes.docx) · Word document, 38 KB

**Ride-along notes, October pilot**

Nadia Lindqvist, Volunteer Services. Three rides. Typed up from my notebook, times are from my watch.

#### Ride 1. R-27 with Thomas Jimenez. Wednesday, October 21. iPhone.

- 10:26 Dock. Signed in on the pilot page, code came by text in under a minute. He scrolls the whole list once and counts carriers against it. "If it's not here when I'm loading it's no good to me."

- 11:00 Rolling. Apple Maps on, phone goes in the cup holder, screen goes dark after a minute or so. It talks, he listens. The pilot page is somewhere behind it.

- Houses: pulls up, opens the pilot page, looks at the name, carries the meal, taps Delivered at the door or back in the car. I timed eleven of them. 14 to 26 seconds with the phone, most about 20.

- S-2704. You park round the back in the loading court between two walls. No bars at all, car or door. The code box is there. Page with the code just spins. He turned down the visor and he has an index card with the codes for four buildings on it, in pen. I did not say anything. He says it is the same every time.

- Inside, elevator and 6th floor, still nothing. Four clients. Taps Delivered four times, page says "saved", and nothing has gone anywhere. Back on E. 55th he opened the page for the next address and I saw all four go at once.

- One lady took a while. She uses a walker and he knows it, so he waits. Somebody new would have gone. Nothing on the page says so.

- Last stop just after one, a tower, no signal in the hall. Tap, "saved", phone in pocket, down the stairs, home. He dropped me at my car and did not touch it again.

#### Ride 2. R-61 with a married couple, she drives, he does the phone. Monday, November 2. Android.

- Two people, one sign-in, his phone. He asked what happens when he is away and she brings hers.

- S-6109. Another loading court, another nothing. The page could not load the code. They press the buzzer for the super, who was there. "He's not there Thursdays."

- It was more than half an hour from signing in at the dock to the first house. When he opened the page there it wanted a new text code. He had signal, so it was only annoying.

- One no-answer in that same building, 5th floor, about 12:50. He pressed No answer and said "good, they know now." His phone had no bars. I said are you sure. He was not.

- After the last of the three he locked the phone and put it in his jacket. We drove out of the court and I had the office screen open on my own phone. All three came in within a few minutes, his phone still in his jacket. I thought it was nice that it works by itself.

#### Ride 3. R-09, a newer driver. Friday, October 30. iPhone with the text turned up very large.

- At her text size the Delivered and No answer buttons sit half on top of each other. She pressed the wrong one once and could not find a way to undo it. She called the office.

- She also has the brightness at full and still held the phone under her coat to read it. Gray on white.

- A change came in: client on stop 8 in the hospital. Bruce phoned her twice, she was driving. She saw the missed calls at stop 8, with the meal in her hand. Bruce had already taken the stop off the list at his end.

- Asked whether she would let it use her location. "When I'm at the door, sure. Otherwise it's my own business."

- Same question I get every ride: do we still get the sheet? They like having it. I said that is not up to me.

## route\_roster\_nov2026.xlsx

[Open the file](inputs/route_roster_nov2026.xlsx) · Excel workbook, 10 KB

**Sheet: Routes Nov 2026**

| Doan Brook Senior Meals - route roster, effective Monday, November 2, 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Weekday hot-meal routes. "Stops" is the number of active clients on the route, holds included. |   |   |   |   |   |   |   |
| Route | Kitchen | Area | Leaves dock | Stops | Stops at buildings with an entry code | In October-November pilot | Roster note |
| R-01 | Main kitchen, E. 79th St | Hough | 10:30 | 14 | 4 |   |   |
| R-02 | Main kitchen, E. 79th St | Glenville | 10:45 | 15 | 5 |   |   |
| R-03 | Main kitchen, E. 79th St | Fairfax | 11:00 | 17 | 6 |   |   |
| R-04 | Main kitchen, E. 79th St | Collinwood | 10:30 | 15 | 9 | Yes |   |
| R-05 | Main kitchen, E. 79th St | St. Clair-Superior | 10:45 | 14 | 4 |   |   |
| R-06 | Main kitchen, E. 79th St | Slavic Village | 11:00 | 13 | 4 |   |   |
| R-07 | Main kitchen, E. 79th St | Mount Pleasant | 10:30 | 15 | 3 |   |   |
| R-08 | Main kitchen, E. 79th St | Kinsman | 10:45 | 13 | 4 |   |   |
| R-09 | Main kitchen, E. 79th St | Buckeye-Woodhill | 11:00 | 13 | 5 | Yes |   |
| R-10 | Main kitchen, E. 79th St | Downtown / Central | 10:30 | 14 | 3 |   |   |
| R-11 | Main kitchen, E. 79th St | Union-Miles | 10:45 | 14 | 10 |   |   |
| R-12 | Main kitchen, E. 79th St | Garfield Heights | 11:00 | 15 | 0 |   | Regular driver out until January, floaters covering. |
| R-13 | Main kitchen, E. 79th St | Maple Heights | 10:30 | 14 | 7 | Yes |   |
| R-14 | Main kitchen, E. 79th St | Hough | 10:45 | 13 | 2 |   |   |
| R-15 | Main kitchen, E. 79th St | Glenville | 11:00 | 15 | 4 |   |   |
| R-16 | Main kitchen, E. 79th St | Fairfax | 10:30 | 17 | 1 |   |   |
| R-17 | Main kitchen, E. 79th St | Collinwood | 10:45 | 12 | 3 |   |   |
| R-18 | Main kitchen, E. 79th St | St. Clair-Superior | 11:00 | 12 | 8 | Yes |   |
| R-19 | Main kitchen, E. 79th St | Slavic Village | 10:30 | 11 | 3 |   |   |
| R-20 | Main kitchen, E. 79th St | Mount Pleasant | 10:45 | 14 | 3 |   |   |
| R-21 | Main kitchen, E. 79th St | Kinsman | 11:00 | 12 | 6 |   |   |
| R-22 | Main kitchen, E. 79th St | Buckeye-Woodhill | 10:30 | 13 | 5 |   |   |
| R-23 | Main kitchen, E. 79th St | Downtown / Central | 10:45 | 11 | 4 |   |   |
| R-24 | Main kitchen, E. 79th St | Union-Miles | 11:00 | 16 | 7 |   |   |
| R-25 | Main kitchen, E. 79th St | Garfield Heights | 10:30 | 12 | 3 |   |   |
| R-26 | Main kitchen, E. 79th St | Maple Heights | 10:45 | 16 | 9 |   |   |
| R-27 | Main kitchen, E. 79th St | Hough | 11:00 | 16 | 5 | Yes | 16 stops, long. Split under review for spring. |
| R-28 | Main kitchen, E. 79th St | Glenville | 10:30 | 13 | 3 |   |   |
| R-29 | Main kitchen, E. 79th St | Fairfax | 10:45 | 15 | 5 |   |   |
| R-30 | Main kitchen, E. 79th St | Collinwood | 11:00 | 14 | 0 |   |   |
| R-31 | Main kitchen, E. 79th St | St. Clair-Superior | 10:30 | 16 | 8 |   |   |
| R-32 | Main kitchen, E. 79th St | Slavic Village | 10:45 | 16 | 3 |   |   |
| R-33 | Main kitchen, E. 79th St | Mount Pleasant | 11:00 | 14 | 5 | Yes |   |
| R-34 | Main kitchen, E. 79th St | Kinsman | 10:30 | 12 | 2 |   |   |
| R-35 | Main kitchen, E. 79th St | Buckeye-Woodhill | 10:45 | 16 | 7 |   |   |
| R-36 | Main kitchen, E. 79th St | Downtown / Central | 11:00 | 15 | 2 |   |   |
| R-37 | Main kitchen, E. 79th St | Union-Miles | 10:30 | 15 | 0 |   |   |
| R-38 | Main kitchen, E. 79th St | Garfield Heights | 10:45 | 13 | 2 | Yes |   |
| R-39 | Main kitchen, E. 79th St | Maple Heights | 11:00 | 11 | 2 |   |   |
| R-40 | Main kitchen, E. 79th St | Hough | 10:30 | 11 | 4 |   |   |
| R-41 | Westside kitchen, Lorain Ave | Detroit-Shoreway | 10:30 | 15 | 1 |   |   |
| R-42 | Westside kitchen, Lorain Ave | Old Brooklyn | 10:45 | 15 | 9 | Yes |   |
| R-43 | Westside kitchen, Lorain Ave | West Park | 11:00 | 13 | 4 |   |   |
| R-44 | Westside kitchen, Lorain Ave | Lakewood | 10:30 | 16 | 7 |   | Two-person route (stairs). |
| R-45 | Westside kitchen, Lorain Ave | Parma | 10:45 | 13 | 6 |   |   |
| R-46 | Westside kitchen, Lorain Ave | Cudell | 11:00 | 16 | 2 |   |   |
| R-47 | Westside kitchen, Lorain Ave | Clark-Fulton | 10:30 | 15 | 5 |   |   |
| R-48 | Westside kitchen, Lorain Ave | Brooklyn | 10:45 | 11 | 2 |   |   |
| R-49 | Westside kitchen, Lorain Ave | Rocky River | 11:00 | 12 | 4 | Yes |   |
| R-50 | Westside kitchen, Lorain Ave | Detroit-Shoreway | 10:30 | 16 | 4 |   |   |
| R-51 | Westside kitchen, Lorain Ave | Old Brooklyn | 10:45 | 14 | 3 |   |   |
| R-52 | Westside kitchen, Lorain Ave | West Park | 11:00 | 10 | 3 |   |   |
| R-53 | Westside kitchen, Lorain Ave | Lakewood | 10:30 | 13 | 5 |   |   |
| R-54 | Westside kitchen, Lorain Ave | Parma | 10:45 | 13 | 0 |   |   |
| R-55 | Westside kitchen, Lorain Ave | Cudell | 11:00 | 14 | 4 | Yes |   |
| R-56 | Westside kitchen, Lorain Ave | Clark-Fulton | 10:30 | 14 | 6 |   |   |
| R-57 | Westside kitchen, Lorain Ave | Brooklyn | 10:45 | 16 | 3 |   |   |

… (32 more rows in the original file)

## sizing\_and\_hours.xlsx

[Open the file](inputs/sizing_and_hours.xlsx) · Excel workbook, 10 KB

**Sheet: Sizing**

| Route web app - rough sizing by Ryan Espinoza, November 12, 2026 |   |   |   |   |
|---|---|---|---|---|
| Hours are build, review and fixing, for one release-quality version. This lists everything anyone has mentioned to me. It is not a recommendation. |   |   |   |   |
| Item | What | Notes | Hours | Needs first |
| W-01 | Volunteer sign-in | Volunteers are not in the staff directory. Sized for any method that does not need them to be. | 22 |   |
| W-02 | Idle lock and unlock | Sized for the hard version. | 18 | W-01 |
| W-03 | Morning load from PlateRoute | Getting the day's routes into our own server. | 20 |   |
| W-04 | Route sheet screens | Start of route, stop list, stop detail, link out to the phone's own map app, end of route. | 28 | W-01, W-03 |
| W-05 | Route sheet usable with no signal | Keeping it on the phone, protecting it, clearing it. | 38 | W-03, W-04 |
| W-06 | Recording a stop and sending it in | With or without signal. Delivered, no answer, refused, other. | 34 | W-04 |
| W-07 | Entry code display |   | 10 | W-04 |
| W-08 | Office board | Today's stops by route, for dispatch and Client Services. Reads from our own server. | 34 | W-06 |
| W-09 | Alerts to Client Services | Whatever rule is agreed. | 18 | W-08 |
| W-10 | Writing results back to PlateRoute | See the Connect guide. Not the easy part. | 30 | W-06 |
| W-11 | Notices to drivers by text message | Includes the opt-in and opt-out handling. | 16 | W-01 |
| W-12 | Notices to drivers by push |   | 26 | W-01 |
| W-13 | Location stamp when a stop is recorded | One reading, at the moment of recording. | 6 | W-06 |
| W-14 | Live map with moving position | As Donald described it to the board. I have sized the server and the map, not whether a phone will do it. | 58 | W-08 |
| W-15 | Signature on the screen |   | 28 | W-06 |
| W-16 | Photo of the meal handed over | Includes shrinking, storing and sending. | 24 | W-06 |
| W-17 | Monthly verification file for NCAOA |   | 20 | W-10 |
| W-18 | Spanish screens | Driver side only. Translation itself is donated. | 22 | W-04 |
| W-19 | Driver observations to Client Services | Typed comments about a client. | 14 | W-08 |
| W-20 | Shift swap between volunteers |   | 44 | W-01 |
| W-21 | Mileage claim |   | 20 | W-01 |
| W-22 | Access log and audit records |   | 12 | W-01 |
| W-23 | Paper fallback | Printed sheet, and an office screen to key it in. | 14 | W-08 |
| W-24 | Readability and assistive technology work, all driver screens |   | 16 | W-04 |
| W-25 | Release setup, monitoring, launch week support |   | 14 |   |
|   | All items |   | 586 |   |

**Sheet: Hours available**

| Hours we can put on this, both developers together, after support duty and leave |   |   |
|---|---|---|
| Week beginning | Hours | Note |
| 2026-12-07 | 44 | Start after steering committee Dec 1 |
| 2026-12-14 | 44 |   |
| 2026-12-21 | 20 | Office closed from noon Dec 24 |
| 2026-12-28 | 0 | Office closed through Jan 1 |
| 2027-01-04 | 44 |   |
| 2027-01-11 | 44 |   |
| 2027-01-18 | 36 | Martin Luther King Jr. Day |
| 2027-01-25 | 44 |   |
| 2027-02-01 | 44 |   |
| 2027-02-08 | 44 |   |
| 2027-02-15 | 36 | Presidents' Day. Code freeze Friday, February 19 |
| The week of February 22 is for driver training and is not build time. |   |   |
| Steering committee rule for every web project: plan no more than 90% of the hours. The rest is held back for what nobody thought of. |   |   |

## stakeholder\_interviews.docx

[Open the file](inputs/stakeholder_interviews.docx) · Word document, 41 KB

**Route web app: stakeholder interviews**

Notes by Ryan Espinoza, Web Team. Interviews held October 26 to November 12, 2026. Close to verbatim. Paragraphs are numbered so they can be cited.

#### Cheryl Sorensen, Director of Nutrition Programs (October 26)

**CS-1** We carry hot lunch to 1,232 people on 88 weekday routes. Everything the driver knows is on a printed sheet, and everything we learn back is on the same sheet when it comes home at about two. I want the sheet replaced by a page on the driver's own phone, and the results in front of the office while the driver is still out.

**CS-2** Release 1 goes live on Monday, March 1, 2027, on all 88 routes. Not a second pilot. The drivers will be trained the week before.

**CS-3** I want dispatch to see today's count as it stands: delivered, no answer, refused, not yet. One screen. If it is five minutes behind, fine. If it is an hour behind, it is the paper sheet again.

**CS-4** A photograph of the meal in the client's hands would be very nice for the annual appeal, and it would be proof. I know some of the county programs do it.

**CS-5** The same features for every driver. I do not want to be telling people that their phone gets less than somebody else's phone.

**CS-6** We have about a dozen drivers who would rather read Spanish. I would like the screens in Spanish on day one.

**CS-7** The paper sheet goes away on March 1. I have been saying that for two years.

#### Donald Harris, Executive Director (October 28)

**DH-1** What I told the board on October 21 is a live map. Every car on it, moving, position every two minutes from the time they leave the dock until the last meal is handed over. Like when you order a pizza. That is the piece they remember and the piece they will ask me about.

**DH-2** The reason is March 10. A woman lay on her kitchen floor for nearly three hours. A board member asked me if we knew where our driver was, and I had to say that we did not. I do not intend to say it again.

**DH-3** Second, a signature. Every client, every meal, with a finger on the glass. Our old auditors loved signatures.

**DH-4** What the board has already settled: this is a website that opens in the phone's browser. Nothing from an app store, nothing that lets us manage a volunteer's own phone. They voted on it in September and it is closed. Volunteers own their phones and some of them walked out of their last employer over that sort of thing.

**DH-5** Past that, do not lose me volunteers. We are forty short as it is.

#### Maxine Rahman, Client Services Manager (October 29)

**MR-1** I want an alert when a client has not been marked delivered ten minutes after the scheduled time. Ten. I have asked for this since before Cheryl was here.

**MR-2** There are three of us on phones between eleven and two. The no-answers come to us already and they always will, call it thirty a day. Each one is eight to ten minutes by the time it is written up. On top of those we can do about fifteen new ones a day properly. After fifteen we are leaving voicemails and hoping.

**MR-3** A no-answer is the thing I need fastest. The driver is standing at the door, that is the moment. Not when he gets back to his car, not when the page gets around to it.

**MR-4** The drivers should see the diagnosis. If they knew a client had dementia or is deaf they would wait longer and knock harder, and I would get fewer false no-answers. Put it at the top of the page.

**MR-5** I would also like a box where the driver can type what they noticed. "Seemed confused", "had not changed her clothes since Monday". The drivers see these people more often than anybody does.

**MR-6** When the screen says nothing about a client, I need to know what nothing means. With paper I know: it means the sheet is not back. In the pilot I had a client showing blank at 1:30, I called her, and she was eating. I had four of those on one day. Then on November 10 we had one blank that was a real one and nobody had looked.

#### Bruce Stone, Kitchen and Dispatch Manager (November 2)

**BS-1** We lock the routes at 9:45. Before that the list is moving, people cancel, people come home from the hospital. Nothing that happens at 9:30 can be on a list you pulled at 9:00, so don't give me a page with a 9:00 list on it.

**BS-2** Drivers start loading at 10:15 and the first routes roll at 10:30, then 10:45 and 11:00. They look at the sheet while they load, so it has to be there at 10:15.

**BS-3** After 9:45 we still get changes, maybe thirty a week that matter. Today I phone the driver and hope. I want it to pop up on the phone, "skip Mrs. So-and-so, she is at dialysis", whatever the phone is doing at the time.

**BS-4** The last meal has to be handed over within two and a half hours of leaving the dock, or it is out of temperature and it is garbage. Most routes run an hour forty-five. I can give the phone half a minute a door. I can't give it two.

**BS-5** The production board on the wall is how we plate. It went dark on October 22 for fifteen minutes at the worst time of the morning and that had never happened before. Whatever you build, that board does not go dark.

**BS-6** I get about 1,200 stops to look after and two dispatchers. I look at problems, I don't look at maps.

#### Samantha Boyd, Compliance and Grants Manager (November 4)

**SB-1** The new agreement with the North Coast Area Office on Aging starts January 1. Exhibit C is the part that concerns this. It is signed. Nobody here can waive a line of it, and that includes Donald.

**SB-2** Ninety percent of meals must be electronically verified, month by month, from April. It is written out in the exhibit what counts and what does not. Please read what does not.

**SB-3** Duplicate units are my nightmare. In 2024 we had 212 meals reported twice after a keying mess and paid the money back with a letter. If a delivery can ever be counted twice by a computer retrying something, I want that engineered out, not cleaned up.

**SB-4** They audit. They will ask who looked at a client's door code and when. I need to be able to answer from a record, not from memory.

**SB-5** If something in the exhibit can be read two ways, tell me what you want to ask and I will get it from them in writing. I need to know before the holidays.

#### Gabriel Pierce, IT Manager (November 5 and 12)

**GP-1** PlateRoute is the system of record for clients, routes and units, and it stays that way. Your page gets the day from it and gives the results back. We are on the standard Connect plan. I asked about the next plan up and it is not in the 2027 budget.

**GP-2** The production board reads from PlateRoute too, on the same account. It asks every four seconds from 5:00 in the morning to 1:30 in the afternoon. It is a sealed box from the vendor and I can't change how often it asks.

**GP-3** I would like everybody signing in through our staff directory, with the same password rules and the second factor. One front door. Volunteers are not in the directory today and each account costs us \$6 a month.

**GP-4** On the pilot: 14 routes, simple page, one button for each stop. When there is no signal the entry waits on the phone and goes when it can. A few come in hours late, sometimes the next morning. I have put it down to dead zones in the buildings and I don't think there is much to be done about those. Otherwise it ran fine.

**GP-5** After the October 22 business I had the pilot pull its morning routes more slowly, spread over twenty minutes. No trouble since. That was 14 routes.

**GP-6** For notices, use push. It is free, the browser does it, and texts cost money and need paperwork.

**GP-7** The pilot signed people out after thirty minutes with nothing pressed, and they had to get a new code by text to get back in. I set that. I gather it was not popular.

**GP-8** We do have eight agency phones in the cabinet from the 2023 wellness-call project. They are ours, managed, encrypted, I can wipe them from my desk, and the data plan is paid through June 2027. Nobody has asked for them.

#### Nadia Lindqvist, Volunteer Services Coordinator (November 6)

**NL-1** About 940 active volunteers, some six hundred of them drive. Nearly all drive one or two days a week and the pairs change. Do not think of a route as belonging to a person or a phone.

**NL-2** The September survey is in the folder. Please use the drivers, not everybody. The packers have very different phones.

**NL-3** Two out of three drivers are past 65. The pilot ones told me the buttons were too close together, and several have the letters on their phone turned up as far as they go and then half the page fell off the side.

**NL-4** I helped the pilot drivers get started. Putting an icon on the home screen took me a whole Saturday for fourteen people, and three of them had lost it again by Wednesday.

**NL-5** Some drivers have no smartphone and they are among the best we have. One has driven since 1998. I will not tell her she is done.

**NL-6** For Spanish, I asked around. Fourteen would rather read it. Five of them really could not manage in English, and those five drive with a partner who can.

**NL-7** Later, not now: swapping shifts, and the mileage claim. People ask me about both every week.

#### Thomas Jimenez, volunteer driver, nine years, pilot route R-27 (November 9)

**TJ-1** I have the map going on my phone to get to the next house, then I lock it and it sits in the cup holder. I don't look at your page while I drive and you would not want me to.

**TJ-2** The door code I need at the front door. Not before, not after. Once I am in, the phone is dead in half of those towers anyway.

**TJ-3** It threw me out most weeks between the dock and the first house, and I had to start over with the number by text. Once it did it in a hallway, after a lady who takes her time. There was no text coming because there is no signal in a hallway. So I wrote it on my hand.

**TJ-4** At the last stop I press done, put the phone in my pocket and go home. I am finished. I am not going to look at it again until the next time I drive.

**TJ-5** Some gets sent back to me as if I did not do it. Nadia called me on a Friday about a lady I had fed on Wednesday.

**TJ-6** I don't mind the office knowing that I was at the door. I do mind it knowing where I am the rest of the day. My wife said the same.

**TJ-7** Gloves, sun, one hand because the other has a carrier in it. That's the job. Whatever you make, make it for that.

#### Not interviewed

PlateRoute support declined a call and sent the Connect guide. NCAOA was not approached; anything for them goes through Samantha Boyd.

## volunteer\_phone\_survey\_sept2026.xlsx

[Open the file](inputs/volunteer_phone_survey_sept2026.xlsx) · Excel workbook, 30 KB

**Sheet: Responses**

| Received | Volunteer ID | What do you do for us? | What phone do you carry? | Software version (Settings &gt; About) | Would you add our icon to your home screen and turn on notices? | OK to get texts from us about your route? | Do you have an email address you check at least weekly? | Would you let the route page use your location? | Do you use larger text on your phone? | Age group | Language you would rather read | Anything else? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-09-14 13:04 | V-0280 | Driver | iphone 13 | iOS 18.5 | Yes | Yes | Yes | When I record a stop only | No | 75 or over | English |   |
| 2026-09-14 13:28 | V-0667 | Driver | TCL 30 | Android 15 | Yes | Yes | No | When I record a stop only | No | 75 or over | English |   |
| 2026-09-14 13:35 | V-0738 | Kitchen helper | TCL 30 | Android 15 | No | Yes | No | No | No | 65 to 74 | English |   |
| 2026-09-14 14:45 | V-0108 | Driver | iPhone 12 | 26.1 | Yes | Yes | Yes | When I record a stop only | No | 55 to 64 | English |   |
| 2026-09-14 15:21 | V-0653 | Driver | Pixel 7 | Android 13 | Yes | Yes | Yes | When I record a stop only | Yes | 75 or over | English |   |
| 2026-09-14 15:59 | V-0961 | Driver | iphone 12 mini | iOS 18.5 | No | No | Yes | No | No | 55 to 64 | English |   |
| 2026-09-14 16:48 | V-0263 | Driver and packer | Pixel 8a | Android 12 | Yes | Yes | Yes | When I record a stop only | Yes | 65 to 74 | English |   |
| 2026-09-14 17:19 | V-0737 | Driver | iphone 13 | 18.6 | Not sure | Yes | Yes | When I record a stop only | Yes | 75 or over | English |   |
| 2026-09-14 17:46 | V-0142 | Driver | iPhone 12 | 26.1 | Not sure | Yes | Yes | When I record a stop only | No | 65 to 74 | English |   |
| 2026-09-14 18:39 | V-0402 | Driver, substitute | Pixel 8a | Android 13 | Yes | Yes | Yes | No | No | 45 to 54 | English |   |
| 2026-09-14 19:38 | V-0338 | Driver, substitute | OnePlus | Android 12 | Yes | Yes | Yes | No | Yes | 65 to 74 | English |   |
| 2026-09-14 19:47 | V-0615 | Kitchen helper | iPhone SE | 26.0 | No | Yes | Yes | When I record a stop only | No | Under 45 | English |   |
| 2026-09-14 20:22 | V-0245 | Driver, substitute | Galaxy S22 | Android 12 | Yes | Yes | Yes | When I record a stop only | No | 65 to 74 | English |   |
| 2026-09-14 21:08 | V-1052 | Driver | iPhone 8 | iOS 16.3 | No | Yes | Yes | When I record a stop only | No | 75 or over | English |   |
| 2026-09-14 21:19 | V-0998 | Driver | iPhone 16 | 26.1 | No | Yes | Yes | When I record a stop only | No | 45 to 54 | English | Screen impossible to read in the sun |
| 2026-09-14 21:33 | V-0952 | Driver | iPhone 11 | 26.1 | Not sure | Yes | Yes | When I record a stop only | Yes | 55 to 64 | English |   |
| 2026-09-14 21:43 | V-0655 | Driver and packer | iPhone SE | 18.6.2 | Yes | Yes | No | When I record a stop only | No | 65 to 74 | English |   |
| 2026-09-15 08:15 | V-0323 | Office | iPhone 16 | iOS 18.5 | No | Yes | No | When I record a stop only | Yes | 55 to 64 | English |   |
| 2026-09-15 09:10 | V-0319 | Driver | iPhone XR | iOS 16.7 | Yes | Yes | Yes | When I record a stop only | Yes | 45 to 54 | English |   |
| 2026-09-15 09:23 | V-0726 | Driver | iphone SE (first one) | iOS 15.8.3 | No | Yes | Yes | When I record a stop only | No | 65 to 74 | English |   |
| 2026-09-15 09:28 | V-0167 | Driver, substitute | iphone 13 | iOS 26.0.1 | No | Yes | Yes | No | No | 65 to 74 | English |   |
| 2026-09-15 09:50 | V-0120 | Driver | OnePlus | Android 14 | Yes | Yes | Yes | Any time during my route | No | 45 to 54 | English |   |
| 2026-09-15 10:29 | V-0786 | Driver | Iphone 14 | iOS 18.7 | No | Yes | Yes | Any time during my route | No | 55 to 64 | English |   |
| 2026-09-15 10:45 | V-0995 | Driver | apple iphone 14 plus | iOS 18.7 | Yes | Yes | Yes | When I record a stop only | Yes | 65 to 74 | English |   |
| 2026-09-15 11:31 | V-1033 | Driver | flip phone | n/a | n/a | Yes | Yes | n/a | n/a | Under 45 | English |   |
| 2026-09-15 13:08 | V-0735 | Driver | iPhone 12 | 26.1 | Not sure | Yes | Yes | No | No | 55 to 64 | English |   |
| 2026-09-15 14:16 | V-0701 | Driver | iPhone 16 | iOS 27.0.1 | Yes | Yes | Yes | When I record a stop only | Yes | Under 45 | English |   |
| 2026-09-15 14:40 | V-0611 | Driver | none, landline only | n/a | n/a | No | Yes | n/a | n/a | 75 or over | English |   |
| 2026-09-15 14:46 | V-0557 | Kitchen helper | flip phone | n/a | n/a | Yes | Yes | n/a | n/a | 55 to 64 | English |   |
| 2026-09-15 15:16 | V-1065 | Driver | Galaxy A54 | 16 | Not sure | Yes | Yes | No | Yes | Under 45 | English | I have 2 GB a month, will this use it up? |
| 2026-09-15 16:48 | V-0974 | Kitchen helper | iPhone 16 | iOS 18.5 | No | Yes | Yes | No | Yes | 65 to 74 | English |   |
| 2026-09-15 16:50 | V-0817 | Driver | Iphone 14 | 16.7.10 | No | Yes | Yes | No | Yes | 65 to 74 | English | Work phone, IT will not let me add anything |
| 2026-09-15 16:55 | V-0580 | Driver and packer | Samsung galaxy s21 | 13 | Not sure | Yes | Yes | No | Yes | 75 or over | English |   |
| 2026-09-15 17:26 | V-0704 | Driver | Pixel 7 | Android 13 | Yes | Yes | Yes | When I record a stop only | Yes | 75 or over | English |   |
| 2026-09-15 18:10 | V-1084 | Driver | iPhone XR | iOS 18.5 | No | Yes | Yes | When I record a stop only | Yes | 75 or over | English |   |
| 2026-09-15 18:41 | V-0746 | Driver | Pixel 8a | 16 | Not sure | Yes | No | When I record a stop only | No | 55 to 64 | English | Gloves in winter!! |
| 2026-09-15 18:45 | V-0533 | Packer | apple iphone 14 plus | 18.6 | Yes | Yes | Yes | No | Yes | 75 or over | English |   |
| 2026-09-15 19:51 | V-1025 | Driver, substitute | Samsung galaxy s21 | Android 15 | Yes | Yes | Yes | When I record a stop only | No | 75 or over | English |   |
| 2026-09-15 20:08 | V-0346 | Driver | iPhone SE | 18.6.2 | No | Yes | Yes | When I record a stop only | No | 45 to 54 | English |   |
| 2026-09-15 20:31 | V-0181 | Driver | iphone 13 | iOS 27.0.1 | Not sure | Yes | Yes | When I record a stop only | Yes | 45 to 54 | English |   |
| 2026-09-15 20:46 | V-0423 | Driver and packer | flip phone | n/a | n/a | Yes | Yes | n/a | n/a | 65 to 74 | English |   |
| 2026-09-15 21:34 | V-0202 | Driver | Iphone 14 | iOS 16.7 | Not sure | Yes | Yes | No | No | 65 to 74 | English |   |
| 2026-09-16 07:54 | V-0344 | Driver | iphone 12 mini | 27.0 | Not sure | Yes | Yes | Any time during my route | Yes | 55 to 64 | English |   |
| 2026-09-16 10:34 | V-0620 | Driver | iPhone 7 Plus | 15.8 | Not sure | Yes | Yes | Any time during my route | Yes | 65 to 74 | Arabic |   |
| 2026-09-16 10:58 | V-0171 | Driver | Samsung galaxy s21 | Android 14 | Yes | Yes | Yes | When I record a stop only | No | 65 to 74 | English |   |
| 2026-09-16 11:06 | V-0674 | Driver | TCL 30 | Android 12 | No | Yes | Yes | Any time during my route | No | 65 to 74 | English |   |
| 2026-09-16 11:38 | V-0377 | Driver | iPhone XR | 18.6 | Yes | Yes | Yes | When I record a stop only | Yes | 65 to 74 | English |   |
| 2026-09-16 11:52 | V-0614 | Driver and packer | Samsung A15 | 16 | Yes | Yes | Yes | Any time during my route | No | 55 to 64 | Spanish |   |
| 2026-09-16 12:58 | V-0504 | Driver | Galaxy S22 | 16 | Yes | Yes | Yes | When I record a stop only | No | 65 to 74 | English |   |
| 2026-09-16 14:28 | V-0733 | Driver | iphone 13 | 26.0 | Yes | Yes | Yes | When I record a stop only | Yes | 65 to 74 | English |   |
| 2026-09-16 14:51 | V-0947 | Driver | iPhone 12 | 18.6 | Yes | Yes | Yes | When I record a stop only | No | 75 or over | English |   |
| 2026-09-16 17:23 | V-0276 | Driver | iPhone 12 | 18.6 | Yes | Yes | No | When I record a stop only | Yes | 55 to 64 | English |   |
| 2026-09-16 17:24 | V-0407 | Packer | Galaxy S22 | Android 15 | Yes | Yes | Yes | No | No | 65 to 74 | English |   |
| 2026-09-16 18:05 | V-0964 | Driver | apple iphone 14 plus | iOS 18.5 | Yes | Yes | Yes | When I record a stop only | No | 65 to 74 | English |   |
| 2026-09-16 18:50 | V-0732 | Driver | Galaxy A54 | 15 | Yes | Yes | Yes | When I record a stop only | Yes | 55 to 64 | English |   |
| 2026-09-16 18:54 | V-0839 | Driver | iPhone 16 | iOS 18.5 | Yes | Yes | Yes | No | Yes | 65 to 74 | English |   |
| 2026-09-16 19:43 | V-0720 | Office | flip phone | n/a | n/a | Yes | No | n/a | n/a | 55 to 64 | English |   |
| 2026-09-16 21:46 | V-0382 | Driver, substitute | iphone SE (first one) | iOS 15.8.3 | No | Yes | Yes | When I record a stop only | Yes | 65 to 74 | English |   |
| 2026-09-16 21:59 | V-0230 | Driver | Galaxy A54 | 16 | Not sure | Yes | Yes | When I record a stop only | Yes | 55 to 64 | English |   |

… (357 more rows in the original file)

**Sheet: About this survey**

- Volunteer phone survey, September 14 to 30, 2026. Run by Nadia Lindqvist, Volunteer Services.
- Sent to 940 active volunteers by text, email and paper. 412 people answered. Paper answers were keyed in by the front desk.
- If someone answered twice, the later answer is the one to use. The earlier one was left in.
- "Software version" was typed by the volunteer, or read off the phone by whoever was helping.
- Pilot drivers answered like everybody else. Their phones are not marked here.
