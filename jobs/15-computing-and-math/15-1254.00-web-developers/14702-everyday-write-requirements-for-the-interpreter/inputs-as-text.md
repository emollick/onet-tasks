# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## request-form\_current.html

[Open the file](inputs/request-form_current.html) · web page, 3 KB

```
Request an Interpreter | Judah Street Interpreting 

  Judah Street Interpreting  (415) 555-0148  |  bookings@judahinterpreting.com 

 Request an Interpreter

 Fill in the form and a coordinator will be in touch.  * required 

       On-site  Remote   

   I'm not a robot   (reCAPTCHA)

      There was a problem. Please try again.  

 For urgent requests please call. Rush and after-hours rates may apply.
```

## request-page-analytics\_2026-Q3.xlsx

[Open the file](inputs/request-page-analytics_2026-Q3.xlsx) · Excel workbook, 8 KB

**Sheet: Browsers**

| Request an Interpreter page - 1 Jul to 30 Sep 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Sessions. form\_submit = sessions that sent the form at least once; several sends in one session count once. |   |   |   |   |   |   |
| device | os | browser | version | sessions | form\_start | form\_submit |
| desktop | Windows | Edge | 144 and later | 212 | 134 | 118 |
| desktop | Windows | Edge | 138-143 | 121 | 76 | 66 |
| desktop | Windows | Chrome | 144 and later | 118 | 52 | 42 |
| desktop | Windows | Chrome | 138-143 | 17 | 7 | 5 |
| desktop | Windows | Chrome | 109 | 4 | 2 | 1 |
| desktop | Windows | Firefox | 140 and later | 13 | 5 | 4 |
| desktop | macOS | Safari | 26 | 33 | 11 | 9 |
| desktop | macOS | Safari | 18 | 11 | 4 | 3 |
| desktop | macOS | Chrome | 144 and later | 31 | 10 | 8 |
| desktop | ChromeOS | Chrome | 144 and later | 26 | 12 | 9 |
| desktop | ChromeOS | Chrome | 138-143 | 8 | 3 | 2 |
| mobile | iOS | Safari | 26 | 187 | 79 | 35 |
| mobile | iOS | Safari | 18 | 61 | 26 | 12 |
| mobile | iOS | Safari | 17 | 19 | 8 | 4 |
| mobile | iOS | Safari | 16 | 5 | 2 | 0 |
| mobile | iOS | Safari | 15 | 3 | 1 | 0 |
| mobile | iOS | Chrome | 144 and later | 22 | 9 | 3 |
| mobile | Android | Chrome | 144 and later | 96 | 40 | 17 |
| mobile | Android | Chrome | 138-143 | 14 | 6 | 6 |
| mobile | Android | Samsung Internet | 28 and later | 21 | 9 | 3 |
| tablet | iPadOS | Safari | 26 | 12 | 6 | 2 |
| tablet | iPadOS | Safari | 17 | 4 | 2 | 0 |
| Total |   |   |   | 1038 | 504 | 349 |

**Sheet: Viewports**

| Viewport width (CSS px), all sessions |   |   |
|---|---|---|
| device | width | sessions |
| mobile | 360 | 71 |
| mobile | 375 | 48 |
| mobile | 384-393 | 158 |
| mobile | 402-414 | 96 |
| mobile | 428-440 | 55 |
| tablet | 744-834 | 16 |
| desktop | 1280 | 74 |
| desktop | 1366 | 241 |
| desktop | 1440-1536 | 138 |
| desktop | 1680-1920 | 97 |
| desktop | over 1920 | 44 |

**Sheet: Speed**

| Real-user speed, 75th percentile, same page and dates |   |   |
|---|---|---|
| metric | mobile | desktop |
| Largest Contentful Paint (s) | 4.8 | 2.9 |
| Interaction to Next Paint (ms) | 310 | 120 |
| Cumulative Layout Shift | 0.21 | 0.04 |
| Page weight and requests (lab, cold cache) |   |   |
| transferred | 3.1 MB |   |
| requests | 71 |   |
| third-party scripts | reCAPTCHA v2, map embed, font service, chat bubble |   |

## rosterline-jobs-api\_v2.3.pdf

[Open the file](inputs/rosterline-jobs-api_v2.3.pdf) · PDF, 11 KB

```
--- page 1 of 3 ---
Rosterline Jobs API 2.3  |  Rev. 2026-07-14
Page 1
Rosterline Jobs API
Version 2.3 reference. Revision of 14 July 2026. Halvorsen Software, Portland, OR.
1. Basics
Item
Value
Live
https://api.halvorsen-rosterline.com/v2
Sandbox
https://sandbox-api.halvorsen-rosterline.com/v2. Same rules, no e-mail is sent, emptied every Sunday.
Authentication
Authorization: Bearer <key>. Keys are for server use. Cross-origin browser calls are refused.
Transport
HTTPS only, TLS 1.2 or later
Format
JSON, UTF-8, for jobs and accounts. Multipart for files.
Response time
Typically under 1 second. Connections close after 30 seconds.
Maintenance
Sundays 2:00 to 3:00 am Pacific. Calls return 503.
2. Create a job: POST /jobs
One call creates one job for one date. Send an Idempotency-Key header (up to 64 characters) with every call. A
repeat with the same key within 24 hours returns the first result and creates nothing. Text longer than its limit is
rejected, not cut.
Field
Type
Required
Notes
account_code
string 10
yes
From GET /accounts, or UNASSIGNED. An UNASSIGNED job goes to
the New Client queue and cannot be offered to interpreters until a
coordinator sets the account.
requester_name
string 80
yes
requester_org
string 80
no
Organization as the requester gives it
requester_email
string 120
yes
requester_phone
string 20
no
+ and country code, digits only, e.g. +14155550148
contact_pref
enum
no
EMAIL (default), VOICE, TEXT, VRS
setting
enum
yes
MED, LEG, EDU, BUS
setting_detail
string 60
no
Type of appointment, e.g. Deposition, IEP meeting
mode
enum
yes
ONSITE, VIDEO, PHONE
language_code
string 3
yes
Appendix A. und when not known.
dialect
string 40
no
Dialect, region or a note on what is known
start_utc
date-time
yes
ISO 8601 in UTC ending in Z. In the future and at most 365 days
ahead.
tz
string
yes
IANA name of the zone the client works in. Used on e-mails and the
assignment sheet.
duration_min
integer
yes
15 to 600, multiple of 15
interpreters_needed
integer
no
1 to 4, default 1
credential
enum
no
STD (default), MED_CERT, COURT, RID. COURT means certified, or
registered where the language has no certification.
gender_pref
enum
no
NONE (default), F, M
preferred_interpreter
string 80
no
Shown to the coordinator. Not a guarantee.
consumer_ref
string 60
no
Name or reference of the patient, client or student. Shown on the
assignment sheet.
site_name
string 80
if ONSITE

--- page 2 of 3 ---
Rosterline Jobs API 2.3  |  Rev. 2026-07-14
Page 2
Field
Type
Required
Notes
site_address
string 100
if ONSITE
Street number and name
site_unit
string 40
no
Floor, suite, room or department
site_city
string 40
if ONSITE
site_state
string 2
if ONSITE
site_zip
string 10
if ONSITE
5 digits or ZIP+4
site_contact_name
string 80
if ONSITE
Who meets the interpreter
site_contact_phone
string 20
if ONSITE
Same form as requester_phone
site_instructions
string 250
no
Parking, entrance, badge
link_source
enum
if VIDEO
CLIENT or AGENCY
video_url
string 300
no
https only. If link_source is CLIENT and this is empty, the job is marked
Link Pending and the coordinator is reminded one business day
before.
dial_number
string 40
if PHONE
Number to call, with any access code
billing_ref
string 30
no
Claim, matter or PO number
billing_ref_pending
boolean
no
Default false. True marks the job Reference Pending.
series_ref
string 36
no
Same value on every job of a series. At most 52 jobs.
rush
boolean
no
Default false. Set by the sender. Rosterline does not work it out.
after_hours
boolean
no
Default false. Set by the sender. Rosterline does not work it out.
notes
string 500
no
notify_requester
boolean
no
Default false. See section 6.
source
string 20
no
Free label, e.g. WEB
3. Example
POST /v2/jobs
Authorization: Bearer rl_sbx_...
Idempotency-Key: 5b0e6c1e-03
{ "account_code": "UNASSIGNED", "requester_name": "Dana Example",
  "requester_email": "dana@example.org", "setting": "BUS", "mode": "PHONE",
  "language_code": "vie", "start_utc": "2026-08-12T17:00:00Z",
  "tz": "America/Los_Angeles", "duration_min": 30,
  "dial_number": "+14155550111", "source": "WEB" }
201 Created
{ "job_no": "R-104417", "status": "RECEIVED", "created_utc": "2026-08-10T16:20:07Z" }
4. Find an account: GET /accounts?email_domain=
Returns a list of active accounts whose contact domain matches, each with account_code and name. The list may
be empty or hold more than one account. Public mail domains (gmail.com, yahoo.com and the like) always return an
empty list.
5. Attach a file: POST /jobs/{job_no}/files
One file per call, multipart field file. PDF, DOCX, JPG or PNG. Up to 10 MB a file and 3 files a job. Files belong to
one job; for a series, send the file to each job that needs it. Files are virus-scanned; an infected file returns 422
file_rejected.

--- page 3 of 3 ---
Rosterline Jobs API 2.3  |  Rev. 2026-07-14
Page 3
6. E-mail from Rosterline
With notify_requester true, the requester is e-mailed when an interpreter is assigned, when the job changes and
when it is cancelled. The assigned e-mail carries a calendar file (.ics). These messages show the job number, date,
time, mode, site name and interpreter first name. They never show consumer_ref, notes or files. Nothing is sent
when a job is first created.
7. Errors
Code
Meaning
What to do
401 / 403
Key missing, wrong, or lacks the scope
Do not retry
409
Same Idempotency-Key sent with different content
Do not retry
413
File too large
Do not retry
422
A field failed a rule. The body lists each field, the rule and the value
that was sent.
Correct and resend
429
Over the rate limit. Retry-After gives seconds.
Wait, then retry with the same key
500 / 503
Fault or maintenance
Retry with the same key, at growing intervals
8. Limits
60 calls a minute for each key, counting every call of any kind. No daily limit.
9. Not available in version 2.3
Reading interpreter names, calendars or availability. Reading, changing or cancelling a job after it is created. Listing
past jobs. Webhooks. Draft jobs.
Appendix A. Language codes switched on for your account
Code
Language
Code
Language
Code
Language
ase
American Sign Language
jpn
Japanese
rus
Russian
amh
Amharic
quc
K'iche'
smo
Samoan
arb
Arabic
khm
Khmer
som
Somali
hye
Armenian
kor
Korean
spa
Spanish
mya
Burmese
lao
Lao
tgl
Tagalog / Filipino
yue
Cantonese
mam
Mam
tha
Thai
prs
Dari
cmn
Mandarin
tir
Tigrinya
pes
Farsi
khk
Mongolian
ukr
Ukrainian
fra
French
npi
Nepali
vie
Vietnamese
hat
Haitian Creole
pbu
Pashto
yua
Yucatec Maya
hin
Hindi
por
Portuguese
und
Not known
ilo
Ilocano
pan
Punjabi
Toishanese has no code of its own. Send yue with dialect "Toishanese".
```

## service-terms\_2026.docx

[Open the file](inputs/service-terms_2026.docx) · Word document, 38 KB

Judah Street Interpreting, LLC \| 1427 Judah Street, San Francisco, CA 94122 \| (415) 555-0148, voice or text  
In effect from January 1, 2026. Hourly rates are in each client's agreement. A client accepts these terms by placing a request.

##### 1. Desk hours

The bookings desk is staffed Monday to Friday, 8:00 am to 6:00 pm, except company holidays (section 9). Outside those hours the same number reaches the on-call coordinator.

##### 2. Minimum charge

| **Service** | **Minimum** | **After the minimum** |
|-------------|-------------|-----------------------|
| On-site     | 2 hours     | 15-minute steps       |
| Video       | 1 hour      | 15-minute steps       |
| Telephone   | 30 minutes  | 15-minute steps       |

Tell us the length you expect even if it is below the minimum. We schedule to the expected length and bill the minimum.

##### 3. Rush charge

A request received less than 24 hours before the start time is a rush request. Hours that fall on a Saturday, a Sunday or a company holiday are not counted. The charge is 30% of the fee for the whole assignment. Exactly 24 hours is not rush.

| **Received** | **Starts**   | **Counted** | **Rush?** |
|--------------|--------------|-------------|-----------|
| Tue 10:00 am | Wed 9:30 am  | 23 h 30 min | Yes       |
| Thu 10:00 am | Fri 10:00 am | 24 h        | No        |
| Fri 3:00 pm  | Mon 2:00 pm  | 23 h        | Yes       |
| Fri 3:00 pm  | Mon 4:00 pm  | 25 h        | No        |
| Sat 11:00 am | Mon 3:00 pm  | 15 h        | Yes       |

##### 4. Short notice

A request with fewer than 4 desk hours between receipt and the start time must be made by phone or text. It cannot be made by e-mail or on the website.

| **Received** | **Starts**   | **Desk hours between** | **How**                 |
|--------------|--------------|------------------------|-------------------------|
| Mon 9:00 am  | Mon 1:00 pm  | 4 h                    | Website accepted (rush) |
| Tue 4:30 pm  | Wed 9:00 am  | 2 h 30 min             | Phone or text           |
| Wed 10:00 pm | Thu 11:00 am | 3 h                    | Phone or text           |
| Fri 3:00 pm  | Sat 10:00 am | 3 h                    | Phone or text           |

##### 5. After-hours rate

An assignment with any part before 8:00 am or after 6:00 pm, or on a Saturday, a Sunday or a company holiday, is billed at one and a half times the hourly rate for its whole length. The time is Pacific time, whatever zone the client is in. The rush charge, if there is one, is added on top.

##### 6. Teams

ASL assignments longer than 90 minutes are staffed with two interpreters. Both are billed.

##### 7. Who we send

| **Setting**                                                          | **Standard**                                                                                              | **On request**                                           |
|----------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------|----------------------------------------------------------|
| Medical                                                              | Qualified medical interpreter                                                                             | Nationally certified medical interpreter (CCHI or NBCMI) |
| Legal: court, deposition, examination under oath, medical-legal exam | California court certified interpreter, or registered interpreter where the language has no certification | None                                                     |
| Legal: client meeting or other                                       | Qualified interpreter                                                                                     | Court certified or registered                            |
| Education, business, community                                       | Qualified interpreter                                                                                     | None                                                     |
| ASL, any setting                                                     | RID certified interpreter                                                                                 | None                                                     |

##### 8. Cancellation

On-site: full charge if cancelled with less than 24 hours' notice, counted as in section 3. Video and telephone: full charge if cancelled with less than 4 desk hours' notice. Cancel by phone, text or e-mail with the job number.

##### 9. Company holidays

| **2026**                                                                                                                        | **2027**                                                                                                            |
|---------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|
| Thu Jan 1, Mon Jan 19, Mon Feb 16, Mon May 25, Fri Jul 3, Mon Sep 7, Wed Nov 11, Thu Nov 26, Fri Nov 27, Thu Dec 24, Fri Dec 25 | Fri Jan 1, Mon Jan 18, Mon Feb 15, Mon May 31, Mon Jul 5, Mon Sep 6, Thu Nov 11, Thu Nov 25, Fri Nov 26, Fri Dec 24 |

## site-and-hosting.txt

[Open the file](inputs/site-and-hosting.txt) · text, 2 KB

```
SITE AND HOSTING SHEET - judahinterpreting.com
Kept by Justin Parker. Last updated 12 Oct 2026.

SITE
  WordPress 7.0, PHP 8.3, MySQL 8.0. Custom theme (jsi-2023), no page builder.
  41 published pages. English only.
  Request page: /request-an-interpreter/
  Form plugin: "Simple Intake Forms" 4.2. Page cache on for every anonymous page,
  12 h lifetime. Pages can be excluded by URL.
  Chat bubble and map embed are site-wide footer items; can be switched off per page.

HOSTING
  Baywater Hosting, managed WordPress, Studio plan. Data center: Fremont, CA.
  HTTPS on every page, TLS 1.2 and 1.3. HTTP redirects. HSTS not set.
  Staging copy at staging.judahinterpreting.com (password).
  Cron: real system cron available, 1-minute smallest step.
  Outbound HTTPS from PHP: allowed. PHP curl: yes.
  Environment variables: yes, set in the control panel, not in the web root.
  No file storage outside the web root except the PHP temp directory.
  Limits now           Can be raised in control panel to
    upload_max_filesize   8M      64M
    post_max_size         8M      64M
    max_file_uploads      20      20
    max_execution_time    60 s    300 s
    memory_limit          256M    512M
  Backups: nightly, whole site and database, kept 30 days.
  Logs: access log 30 days (full URLs), PHP error log 14 days.
  BAA: Baywater does not sign one on any plan (asked 3 Mar 2025, ticket 88214).

FORM AS IT IS NOW
  Every entry is saved in the WordPress database, all fields, plain text.
  11,842 entries since May 2019. Never purged. Anyone with an Editor login can
  open them (5 logins).
  Each entry e-mails all fields to bookings@ and an auto-reply with all fields
  to the address the person typed.
  reCAPTCHA v2 plus the plugin's own filter. About 35 spam entries a week.
  No entry number is shown to the person who sends it.

OTHER SYSTEMS
  Rosterline (scheduling). BAA signed 18 Mar 2025. API included in our plan.
    Live key and sandbox key issued 30 Sep 2026, held by Mei. Scopes:
    jobs.write, accounts.read, files.write.
  Google Workspace (e-mail, calendar, drive). BAA accepted 18 Mar 2025. Covers
    mail inside our own domain; not what happens after it leaves.
  Transactional mail from the site: goes out through Workspace SMTP relay,
    SPF, DKIM and DMARC (p=quarantine) in place.
  Analytics: request page counts only. No ad tags.

PEOPLE WITH SITE ACCESS
  Admin: Justin, Mei.   Editor: Rosa, Tyrone, Nicole, two former temps.
```

## user-conversations\_Sept-2026.docx

[Open the file](inputs/user-conversations_Sept-2026.docx) · Word document, 40 KB

Six conversations about the web request form. Nicole took the client calls, I did the rest. Typed up the same day from notes; where it is in quotation marks it is what they said. MD

| **Date**   | **Who**                                      | **Where**                                                   |
|------------|----------------------------------------------|-------------------------------------------------------------|
| Tue 15 Sep | Regina Alvarez, scheduling lead              | Ocean Avenue Family Health Center, PT & Rehab (OAFH02)      |
| Wed 16 Sep | Bruce Butler, senior paralegal               | Harlow & Teague LLP, workers' compensation defense (HARL01) |
| Thu 17 Sep | Marilyn Morgan, special education secretary  | Crestmoor Union School District (CRUS01)                    |
| Tue 22 Sep | Jeremy Washington, ASL interpreter (RID NIC) | On our roster since 2019                                    |
| Thu 24 Sep | Tyrone Reynolds, coordinator                 | Our bookings desk                                           |
| Thu 24 Sep | Nicole Bradley, coordinator                  | Our bookings desk                                           |

#### Regina Alvarez, clinic scheduler

Books for eleven physical therapists. Works on a shared PC at the front desk, Edge, small screen, whatever the hospital IT group lets them run. Nobody can install anything. IT blocks a lot of outside services, so "the I'm-not-a-robot box is just an empty square about half the time", and then she phones.

Most of what she books is a course of treatment: one patient, same time every week. "A knee is twelve Tuesdays. So I fill in your form twelve times." She would like to put in all the dates at once, and it has to allow for a holiday in the middle. Sometimes one date lands on a Monday instead.

She is interrupted constantly. If she leaves the form for twenty minutes and comes back she wants it still there. But not left on screen for the next person on that PC the following morning.

After Send the form just goes blank. "I never know if it went. So I do it again." She wants a number she can write in the chart.

Patient names: the interpreter needs a name or a chart reference, or they stand in the wrong waiting room. Her privacy office says we may have the name because we have signed the paperwork, but it may not come back to her in ordinary e-mail, and our auto-reply does exactly that now. She has been told to raise it at renewal.

Also: a woman interpreter for pelvic floor patients, every time. The same interpreter through a course of treatment if we can, and she knows we can't promise. The rush charge surprised her twice; she wants to be told before she sends, not on the invoice. She rarely knows in advance how long an evaluation runs, "call it an hour, I just wasn't asked."

#### Bruce Butler, paralegal

Depositions, medical-legal exams and client meetings, a few a week. At least half the time he is on his phone outside a hearing room. "I pinch and zoom, I hit the wrong box, I give up and e-mail Tyrone from the car."

Needs certified interpreters for depositions and has to say so in the notice. For a client meeting he doesn't care. For languages with no state certification he takes a registered interpreter. He assumes we know the rule and would like the form to show it has understood.

Every job needs a claim number or a matter number for the bill to be paid. On a new file the adjuster takes a day or two to issue it, so don't stop him sending without one; ask him for it and let him say it's coming.

He always has the deposition notice as a PDF, sometimes with exhibits, and e-mails it after because there's nowhere to put it. Usually one file, now and then two or three.

Remote depositions: opposing counsel in New York or Denver will notice for 10:00 "their time". He has had an interpreter log in three hours late. The court reporting firm normally sends the video link, often only the day before.

Would like: something for his calendar once an interpreter is assigned. To see which interpreters are free before he picks a date. To log in and copy his last booking.

#### Marilyn Morgan, school district

Books for IEP meetings, about nine schools. Chromebook or an office PC. Meetings run 60 to 120 minutes.

The home language survey often just says "Chinese" or "Guatemalan". She has guessed and been wrong. "Give me a way to say I'm not sure and you find out." She can usually add something useful, like the town the family is from.

PO numbers are per school year and she has them by the time she books. Needs one on every request or accounts payable sends the invoice back.

Students are never named to vendors. She uses initials and the last four of the student number and wants the form to say that is fine.

Address is the school, but the meeting is in a room, and the person who meets the interpreter is that school's secretary, not her.

Accessibility: our vendor agreement with the district says web forms their staff must use have to meet WCAG 2.1 AA. One of her colleagues uses a screen reader and can't tell which box is which on our form now.

Would like: to change or cancel a booking on the website. To see everything she has booked this year in one list, for the auditor.

#### Jeremy Washington, ASL interpreter

What he needs on the assignment sheet, every time: building, floor or suite, department name, a person and a number that gets answered on the day, where to park, and who the appointment is for. "Half my late arrivals are me finding the right elevator."

Anything over an hour and a half of ASL needs two interpreters. Clients don't know that, get two on the invoice and call Mei. Say it when they book.

Deaf clients also book for themselves. The form insists on a phone number, so people type zeros. Some use a video relay number, some only want text or e-mail. "Ask how to reach them, and then do it that way."

Does not want his own name or calendar visible to the public.

#### Tyrone Reynolds, coordinator

Every web request gets typed again into Rosterline by hand, about seven minutes each, more for the weekly series. The notification e-mail comes to bookings@ with everything in it.

New clients: he wants to see at once that it's a new client, so he can set up the account before anyone works the job. People never know their account code; don't ask them for it. Ocean Avenue has two accounts on one e-mail domain and they bill separately.

Short-notice requests arrive on the form at night or an hour before the appointment. Nobody is looking. He wants the form to refuse those and say call or text, using the same four-hour rule as the terms.

Remote: "Remote what? Video and phone are different people half the time."

If Rosterline is down he would rather the client be told plainly than find out on Thursday that Monday's requests are sitting somewhere.

#### Nicole Bradley, coordinator

Wants every field in Rosterline filled in by the form where there is one for it. The Details box is where everything goes to die: address, length, patient, parking, all in one paragraph, and Rosterline's own notes field cuts you off well before some of these end.

"Chinese" is the one she calls about most. Cantonese, Mandarin and Toishanese are three different interpreters. Rosterline keeps Toishanese as Cantonese with a dialect.

People type times every possible way: 2, 2:00, 14:00, 2-3:30. Dates too. 8/9 from a client with a European keyboard was the 8th of September.

She updates the holiday list in January. She wants to do that herself, without Justin.

Spam: thirty-odd a week get through to the filter. Doesn't mind what stops them as long as it isn't a puzzle.

## web-requests\_2026-Q3.xlsx

[Open the file](inputs/web-requests_2026-Q3.xlsx) · Excel workbook, 49 KB

**Sheet: Requests Q3**

| request\_no | submitted\_at | account | email\_domain | setting | language\_typed | form\_service | lang\_code | dialect | mode | appt\_start\_local | appt\_tz | duration\_min | details\_chars | emailed\_file\_mb | followups |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WF-31209 | 2026-07-01 07:59 | HARL01 | harlowteague.com | LEG | Mandarin | On-site | cmn |   | ONSITE | 2026-07-13 14:45 | America/Los\_Angeles | 90 | 163 |   | 0 |
| WF-31211 | 2026-07-01 08:40 | OAFH01 | oceanavehealth.org | MED | Spanish | On-site | spa |   | ONSITE | 2026-07-06 09:30 | America/Los\_Angeles | 90 | 68 |   | 2 |
| WF-31212 | 2026-07-01 09:17 | IND001 | gmail.com | MED | Spanish | On-site | spa |   | ONSITE | 2026-07-06 08:00 | America/Los\_Angeles | 60 | 120 |   | 1 |
| WF-31213 | 2026-07-01 10:41 | OAFH01 | oceanavehealth.org | MED | SPANISH | On-site | spa |   | ONSITE | 2026-07-16 15:30 | America/Los\_Angeles | 60 | 393 |   | 1 |
| WF-31215 | 2026-07-01 10:56 | GSEN01 | glenparkseniors.org | MED | Spanish | On-site | spa |   | ONSITE | 2026-07-22 14:00 | America/Los\_Angeles | 60 | 292 |   | 0 |
| WF-31216 | 2026-07-01 11:12 | OAFH01 | oceanavehealth.org | MED | Spanish | On-site | spa |   | ONSITE | 2026-07-10 08:00 | America/Los\_Angeles | 60 | 84 |   | 2 |
| WF-31217 | 2026-07-01 13:38 | HARL01 | harlowteague.com | LEG | Spanish | Remote | spa |   | VIDEO | 2026-07-06 07:30 | America/Los\_Angeles | 180 | 213 | 1.1 | 1 |
| WF-31219 | 2026-07-01 15:12 | HARL01 | harlowteague.com | LEG | chinese | Remote | cmn |   | VIDEO | 2026-07-02 10:00 | America/New\_York | 240 | 99 | 1.3 | 2 |
| WF-31220 | 2026-07-01 22:07 | NTJC01 | northtowerjustice.org | LEG | Mandarin | On-site | cmn |   | ONSITE | 2026-07-22 13:45 | America/Los\_Angeles | 180 | 124 | 0.6 | 1 |
| WF-31221 | 2026-07-02 08:28 | OAFH01 | oceanavehealth.org | MED | ASL | On-site | ase |   | ONSITE | 2026-07-13 11:00 | America/Los\_Angeles | 90 | 111 |   | 0 |
| WF-31223 | 2026-07-02 08:30 | OAFH01 | oceanavehealth.org | MED | ASL | On-site | ase |   | ONSITE | 2026-07-13 11:00 | America/Los\_Angeles | 90 | 111 |   | 1 |
| WF-31224 | 2026-07-02 09:25 | MTWH01 | missionterracewomens.org | MED | Cantonese | Remote | yue |   | PHONE | 2026-07-17 10:45 | America/Los\_Angeles | 60 | 60 |   | 0 |
| WF-31225 | 2026-07-02 10:39 | BVEY01 | bayvieweye.com | MED | SPANISH | Remote | spa |   | VIDEO | 2026-07-09 10:00 | America/Los\_Angeles | 45 | 82 |   | 0 |
| WF-31226 | 2026-07-02 10:42 | BVEY01 | bayvieweye.com | MED | SPANISH | Remote | spa |   | VIDEO | 2026-07-09 10:00 | America/Los\_Angeles | 45 | 82 |   | 1 |
| WF-31227 | 2026-07-02 10:56 | HARL01 | harlowteague.com | LEG | vietnamese | Remote | vie |   | VIDEO | 2026-07-06 17:30 | America/New\_York | 90 | 0 |   | 1 |
| WF-31228 | 2026-07-02 15:32 | CRUS01 | crestmoorusd.org | EDU | chinese | On-site | cmn |   | ONSITE | 2026-07-14 13:00 | America/Los\_Angeles | 150 | 251 |   | 3 |
| WF-31229 | 2026-07-02 17:55 | MTWH01 | missionterracewomens.org | MED | Cantonese | On-site | yue |   | ONSITE | 2026-07-09 11:00 | America/Los\_Angeles | 120 | 21 |   | 2 |
| WF-31230 | 2026-07-03 18:47 | PACA01 | pacificalderclaims.com | LEG | Spanish | Remote | spa |   | VIDEO | 2026-07-06 09:30 | America/Los\_Angeles | 60 | 126 | 0.6 | 1 |
| WF-31231 | 2026-07-04 13:56 | SORE01 | sorensonvidal.com | LEG | Spanish | Remote | spa |   | VIDEO | 2026-07-07 14:30 | America/Los\_Angeles | 60 | 528 |   | 1 |
| WF-31232 | 2026-07-05 15:26 | PDCO01 | potrerodental.com | MED | Cantonese | On-site | yue |   | ONSITE | 2026-08-14 09:30 | America/Los\_Angeles | 90 | 203 |   | 0 |
| WF-31235 | 2026-07-06 09:37 | CRUS01 | crestmoorusd.org | EDU | Español | Remote | spa |   | VIDEO | 2026-07-21 10:00 | America/Los\_Angeles | 120 | 0 |   | 3 |
| WF-31236 | 2026-07-06 11:12 | PACA01 | pacificalderclaims.com | LEG | Spanish | On-site | spa |   | ONSITE | 2026-07-13 09:30 | America/Los\_Angeles | 480 | 136 | 0.5 | 1 |
| WF-31239 | 2026-07-06 13:19 | CRUS01 | crestmoorusd.org | EDU | Yucatec Maya | On-site | yua |   | ONSITE | 2026-07-13 10:00 | America/Los\_Angeles | 60 | 59 |   | 0 |
| WF-31240 | 2026-07-06 14:58 | LKKC01 | lakesidekidney.com | MED | Spanish | On-site | spa |   | ONSITE | 2026-07-07 10:30 | America/Los\_Angeles | 90 | 66 |   | 0 |
| WF-31242 | 2026-07-06 15:19 | HARL01 | harlowteague.com | LEG | Spanish | Remote | spa |   | VIDEO | 2026-08-03 13:00 | America/Chicago | 180 | 551 | 2 | 1 |
| WF-31243 | 2026-07-07 09:36 | SORE01 | sorensonvidal.com | LEG | Chinese | On-site | yue | Toishanese | ONSITE | 2026-07-11 09:30 | America/Los\_Angeles | 360 | 36 | 3.9 | 2 |
| WF-31244 | 2026-07-07 09:36 | IND001 | gmail.com | BUS | Mandarin | Remote | cmn |   | VIDEO | 2026-07-16 10:00 | America/Los\_Angeles | 90 | 93 |   | 2 |
| WF-31247 | 2026-07-07 10:16 | GSEN01 | glenparkseniors.org | MED | spanish | Remote | spa |   | PHONE | 2026-07-22 08:45 | America/Los\_Angeles | 60 | 61 |   | 1 |
| WF-31248 | 2026-07-07 14:09 | OAFH01 | oceanavehealth.org | MED | Brazilian Portuguese | Remote | por |   | VIDEO | 2026-07-20 09:30 | America/Los\_Angeles | 60 | 186 |   | 0 |
| WF-31250 | 2026-07-07 14:17 | SORE01 | sorensonvidal.com | LEG | Spanish | Remote | spa |   | VIDEO | 2026-07-16 09:30 | America/Los\_Angeles | 480 | 171 | 4.8 | 0 |
| WF-31251 | 2026-07-08 08:44 | OAFH01 | oceanavehealth.org | MED | Chinese (not sure which) | On-site | cmn |   | ONSITE | 2026-07-15 13:15 | America/Los\_Angeles | 90 | 133 |   | 2 |
| WF-31254 | 2026-07-08 10:21 | DPBI01 | dogpatchbio.com | BUS | ASL | On-site | ase |   | ONSITE | 2026-07-10 16:00 | America/Los\_Angeles | 120 | 356 |   | 0 |
| WF-31256 | 2026-07-08 14:04 | OAFH02 | oceanavehealth.org | MED | Spanish | On-site | spa |   | ONSITE | 2026-07-15 13:00 | America/Los\_Angeles | 45 | 155 |   | 0 |
| WF-31258 | 2026-07-08 14:07 | GSEN01 | glenparkseniors.org | MED | Sign language | Remote | ase |   | VIDEO | 2026-07-13 15:00 | America/Los\_Angeles | 90 | 44 |   | 0 |
| WF-31259 | 2026-07-08 23:33 | HARL01 | harlowteague.com | LEG | Korean | Remote | kor |   | VIDEO | 2026-07-13 10:30 | America/Los\_Angeles | 240 | 554 |   | 0 |
| WF-31260 | 2026-07-09 08:04 | OAFH02 | oceanavehealth.org | MED | Chinese (not sure which) | Remote | cmn |   | PHONE | 2026-07-16 14:30 | America/Los\_Angeles | 60 | 279 |   | 1 |
| WF-31261 | 2026-07-09 10:08 | GSEN01 | glenparkseniors.org | MED | Russian | On-site | rus |   | ONSITE | 2026-07-20 15:00 | America/Los\_Angeles | 60 | 298 |   | 1 |
| WF-31264 | 2026-07-09 10:55 | OAFH01 | oceanavehealth.org | MED | Russian | Remote | rus |   | VIDEO | 2026-07-13 09:30 | America/Los\_Angeles | 120 | 301 |   | 0 |
| WF-31266 | 2026-07-09 11:51 | DPBI01 | dogpatchbio.com | BUS | ASL | On-site | ase |   | ONSITE | 2026-07-13 14:00 | America/Los\_Angeles | 120 | 139 |   | 0 |
| WF-31269 | 2026-07-09 13:23 | CRUS01 | crestmoorusd.org | EDU | asl | On-site | ase |   | ONSITE | 2026-07-13 09:00 | America/Los\_Angeles | 120 | 58 | 1.1 | 2 |
| WF-31271 | 2026-07-09 16:29 | LKKC01 | lakesidekidney.com | MED | Spanish | On-site | spa |   | ONSITE | 2026-07-13 17:45 | America/Los\_Angeles | 60 | 163 |   | 0 |
| WF-31273 | 2026-07-09 16:30 | LKKC01 | lakesidekidney.com | MED | Spanish | On-site | spa |   | ONSITE | 2026-07-13 17:45 | America/Los\_Angeles | 60 | 163 |   | 1 |
| WF-31276 | 2026-07-10 09:00 | TRLT01 | terralinehomes.org | BUS | ASL | On-site | ase |   | ONSITE | 2026-07-31 14:30 | America/Los\_Angeles | 120 | 107 |   | 0 |
| WF-31277 | 2026-07-10 10:11 | HARL01 | harlowteague.com | LEG | Spanish | On-site | spa |   | ONSITE | 2026-07-27 09:00 | America/Los\_Angeles | 180 | 62 | 2.2 | 3 |
| WF-31278 | 2026-07-10 13:14 | SORE01 | sorensonvidal.com | LEG | SPANISH | Remote | spa |   | VIDEO | 2026-07-27 09:30 | America/Los\_Angeles | 480 | 336 |   | 2 |
| WF-31280 | 2026-07-11 08:42 | HARL01 | harlowteague.com | LEG | Mandarin | On-site | cmn |   | ONSITE | 2026-07-14 13:00 | America/Los\_Angeles | 90 | 166 |   | 1 |
| WF-31281 | 2026-07-12 08:26 | HARL01 | harlowteague.com | LEG | spanish | Remote | spa |   | VIDEO | 2026-08-03 11:45 | America/Los\_Angeles | 120 | 155 |   | 0 |
| WF-31283 | 2026-07-13 08:19 | SORE01 | sorensonvidal.com | LEG | vietnamese | Remote | vie |   | VIDEO | 2026-07-15 09:30 | America/New\_York | 480 | 213 |   | 2 |
| WF-31286 | 2026-07-13 08:28 | OAFH02 | oceanavehealth.org | MED | Spanish | Remote | spa |   | PHONE | 2026-07-28 14:00 | America/Los\_Angeles | 60 | 173 |   | 1 |
| WF-31289 | 2026-07-13 11:07 | CRUS01 | crestmoorusd.org | EDU | Arabic | On-site | arb |   | ONSITE | 2026-08-03 08:45 | America/Los\_Angeles | 150 | 42 | 0.3 | 1 |
| WF-31292 | 2026-07-13 15:31 | BRGY01 | bridgewayregional.org | EDU | Spanish | On-site | spa |   | ONSITE | 2026-07-17 11:45 | America/Los\_Angeles | 90 | 123 |   | 0 |
| WF-31293 | 2026-07-14 07:41 | HARL01 | harlowteague.com | LEG | Farsi | Remote | pes |   | VIDEO | 2026-07-21 09:30 | America/Chicago | 360 | 60 |   | 1 |
| WF-31296 | 2026-07-14 08:30 | LKKC01 | lakesidekidney.com | MED | Spanish | Remote | spa |   | VIDEO | 2026-07-20 14:00 | America/Los\_Angeles | 90 | 39 |   | 0 |
| WF-31297 | 2026-07-14 09:34 | PACA01 | pacificalderclaims.com | LEG | Vietnamese | Remote | vie |   | VIDEO | 2026-07-23 08:15 | America/Denver | 60 | 84 |   | 2 |
| WF-31299 | 2026-07-14 11:24 | LKKC01 | lakesidekidney.com | MED | Spanish | Remote | spa |   | PHONE | 2026-07-23 09:00 | America/Los\_Angeles | 60 | 331 |   | 0 |
| WF-31301 | 2026-07-14 12:03 | OAFH01 | oceanavehealth.org | MED | SPANISH | On-site | spa |   | ONSITE | 2026-07-21 08:00 | America/Los\_Angeles | 45 | 89 |   | 2 |
| WF-31303 | 2026-07-14 14:30 | OAFH01 | oceanavehealth.org | MED | Spanish | On-site | spa |   | ONSITE | 2026-07-27 14:00 | America/Los\_Angeles | 90 | 476 |   | 0 |
| WF-31305 | 2026-07-15 06:37 | CRUS01 | crestmoorusd.org | EDU | Spanish | On-site | spa |   | ONSITE | 2026-07-24 10:30 | America/Los\_Angeles | 60 | 190 | 9.6 | 0 |
| WF-31307 | 2026-07-15 08:34 | OAFH01 | oceanavehealth.org | MED | Spanish | On-site | spa |   | ONSITE | 2026-07-20 14:15 | America/Los\_Angeles | 60 | 625 |   | 1 |

… (365 more rows and more columns in the original file)

**Sheet: Key**

| Web form requests, 1 Jul - 30 Sep 2026. Pulled 6 Oct 2026 from the form entries and Rosterline, then matched by request number. Contact names, patient names and the details text were taken out. |   |
|---|---|
| Column | Meaning |
| request\_no | Number the form plugin gives each entry. Gaps are spam entries deleted by the filter. |
| submitted\_at | Pacific time. |
| account | Rosterline account code, added by the coordinator. IND001 is the shared account for individuals. |
| email\_domain | Domain of the address the requester typed. |
| setting | MED medical, LEG legal, EDU education, BUS business/community. Set by the coordinator. |
| language\_typed | What the requester typed in the language box, as typed. |
| form\_service | What the requester picked on the form (On-site / Remote). |
| lang\_code, dialect, mode | What was actually staffed. |
| appt\_start\_local, appt\_tz | Start time on the client's own clock, and the zone that clock is in. |
| duration\_min | Booked length, after any follow-up. |
| details\_chars | Length of what was typed in the Details box. |
| emailed\_file\_mb | Size of a document the client e-mailed separately for the job (one per request at most). |
| followups | Calls or e-mails needed before the request could be staffed. |
| followup\_reasons | Why. Codes below, split by semicolons. One request can have several. |
| desk\_hrs\_to\_confirm | Desk hours from submission to our confirmation. |
| status | Filled = interpreter assigned. Duplicate = same request sent twice; closed by the coordinator. |
| coord | TR Tyrone Reynolds, NB Nicole Bradley. |
| Reason | Meaning |
| LANG | Language unclear (which Chinese language, which Mayan language) |
| DUR | No length or end time given |
| ADDR | Suite, floor, department or full street address missing |
| CONT | No on-site contact or no number for them |
| CERT | Certification level for a legal job not stated |
| REF | Claim, matter or PO number missing |
| LINK | No video link, and not clear who supplies it |
| MODE | Remote picked, not clear whether video or telephone |
| TZ | Start time given without a time zone, client outside Pacific |
| RATE | Client disputed or asked about the rush or after-hours charge after booking |
| DUP | Sent twice; had to check with client which one to keep |
| CHG | Client changed or corrected the job after sending |
