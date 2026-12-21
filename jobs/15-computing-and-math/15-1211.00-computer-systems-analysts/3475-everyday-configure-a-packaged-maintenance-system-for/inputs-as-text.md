# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Keystead\_8.2\_Configuration\_Workbook\_Lyngdale.xlsx

[Open the file](inputs/Keystead_8.2_Configuration_Workbook_Lyngdale.xlsx) · Excel workbook, 24 KB

**Sheet: Read me**

| Keystead Facilities | Configuration workbook, release 8.2, Professional edition |
|---|---|
| Starter set | Senior Living (SL-08) |
| Customer | Lyngdale Senior Communities, agreement KS-40718 |
| Prepared by | Gabriel Abernathy, Keystead Implementation Services, 2 March 2026 |
| What this is | Every row in this workbook is something already switched on in your new Keystead site. Change it here and we load the whole workbook at once. |
| Action column | KEEP = leave the row as delivered. EDIT = load the row with your changes. OFF = switch the row off. ADD = a new row of yours, typed under the delivered rows. Every row needs one. |
| Locked rows | Locked = Y cannot be switched off or renamed. Other columns on a locked row can be edited, except on the ADMIN role and the 24X7 calendar. |
| Please do not | add, rename, reorder or delete tabs or columns, or delete delivered rows. The loader reads them by position. |
| Tab order | Settings, Calendars, Holidays, Teams, Sites, Categories, RequestTypes, Priorities, Roles, JobTitles, Routing, Notifications, FormFields |
| Field rules | See the Configuration Guide for Professional 8.2, sections 3 to 9. |

**Sheet: Settings**

| Action | SettingCode | Setting | Value | Allowed values |
|---|---|---|---|---|
|   | SET-ORG | Organization name | Your Organization | Text, 40 |
|   | SET-TZ | Time zone | America/New\_York | IANA zone name |
|   | SET-LANG | Languages on the request form | en | en, es, fr; separate with ; |
|   | SET-SSO | Single sign-on | OFF | OFF, SAML |
|   | SET-SSODOM | Sign-in domain | example.com | Domain name |
|   | SET-TERM | Word used for a site | Property | Text, 15 |
|   | SET-PFX | Request number prefix | KS | 2 letters |
|   | SET-NEXT | Next request number | 10001 | 5 to 7 digits |
|   | SET-DEFPRI | Priority when a type has none | P3 | Priority code |
|   | SET-PORTAL | Resident portal | ON | ON, OFF |
|   | SET-PUBFORM | Request form open without sign-in | ON | ON, OFF |
|   | SET-REOPEN | Days a requester can reopen a completed request | 7 | 0 to 30 |
|   | SET-PHOTOMB | Largest photo, MB | 10 | 1 to 25 |
|   | SET-HISTMO | Months closed requests stay searchable | 60 | 12 to 84 |

**Sheet: Calendars**

| Action | CalendarCode | Name | Days | Opens | Closes | Locked |
|---|---|---|---|---|---|---|
|   | 24X7 | Around the clock | Mon-Sun | 00:00 | 24:00 | Y |
|   | STAFFED | Staffed hours | Mon-Fri | 08:00 | 17:00 | N |

**Sheet: Holidays**

| Action | Date | Holiday | CalendarCode |
|---|---|---|---|
|   | 2026-01-01 | New Year's Day | STAFFED |
|   | 2026-01-19 | Martin Luther King Jr. Day | STAFFED |
|   | 2026-02-16 | Presidents' Day | STAFFED |
|   | 2026-05-25 | Memorial Day | STAFFED |
|   | 2026-06-19 | Juneteenth | STAFFED |
|   | 2026-07-04 | Independence Day | STAFFED |
|   | 2026-09-07 | Labor Day | STAFFED |
|   | 2026-10-12 | Columbus Day | STAFFED |
|   | 2026-11-11 | Veterans Day | STAFFED |
|   | 2026-11-26 | Thanksgiving Day | STAFFED |
|   | 2026-12-25 | Christmas Day | STAFFED |

**Sheet: Teams**

| Action | TeamCode | TeamName | TeamType | LeadTitle | LeadSMS | TeamSMS | TeamEmail |
|---|---|---|---|---|---|---|---|
|   | TEAM-A | Sample crew A | CREW | Supervisor | 555-555-0100 | 555-555-0101 | team-a@example.com |
|   | TEAM-B | Sample crew B | CREW | Supervisor | 555-555-0102 | 555-555-0103 | team-b@example.com |
|   | DISPATCH | Central dispatch | DESK | Dispatcher | 555-555-0104 | 555-555-0105 | dispatch@example.com |
|   | ONCALL | On-call | ONCALL | Supervisor | 555-555-0106 | 555-555-0107 | oncall@example.com |
|   | CONTRCT | Outside contractor | CONTRACTOR | Contractor | 555-555-0108 | 555-555-0109 | contractor@example.com |

**Sheet: Sites**

| Action | SiteCode | SiteName | Address | City | State | ZIP | SiteGroup | CalendarCode | DefaultTeam | CostCenter | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
|   | SAMPLE1 | Sample Property North | 1 Main St | Anytown | NY | 10001 | NORTH | STAFFED | TEAM-A | 1000 | ACTIVE |
|   | SAMPLE2 | Sample Property South | 2 Main St | Anytown | NY | 10001 | SOUTH | STAFFED | TEAM-B | 2000 | ACTIVE |

**Sheet: Categories**

| Action | CategoryCode | CategoryName |
|---|---|---|
|   | PLM | Plumbing |
|   | ELE | Electrical |
|   | HVC | Heating and cooling |
|   | APP | Appliances |
|   | CRP | Carpentry and finishes |
|   | LCK | Locks and access |
|   | LSF | Life safety |
|   | ELV | Elevators |
|   | GRD | Grounds |
|   | HSK | Housekeeping |
|   | PST | Pest control |
|   | GEN | General |

**Sheet: RequestTypes**

| Action | TypeCode | TypeName | CategoryCode | DefaultPriority | RequesterVisible | CloseNoteRequired | PhotoRequired | LifeSafety | Locked |
|---|---|---|---|---|---|---|---|---|---|
|   | PLM-LEAK | Leak or flooding | PLM | P2 | Y | N | Y | N | N |
|   | PLM-CLOG | Clogged drain or toilet | PLM | P2 | Y | N | N | N | N |
|   | PLM-FIXT | Faucet or fixture repair | PLM | P3 | Y | N | N | N | N |
|   | PLM-HOTW | No hot water | PLM | P2 | Y | N | N | N | N |
|   | PLM-GDSP | Garbage disposal | PLM | P4 | Y | N | N | N | N |
|   | ELE-OUTL | Outlet or switch | ELE | P3 | Y | N | N | N | N |
|   | ELE-LITE | Light out | ELE | P4 | Y | N | N | N | N |
|   | ELE-POWR | Power loss | ELE | P1 | Y | N | N | N | N |
|   | ELE-GENR | Generator | ELE | P2 | N | N | N | N | N |
|   | HVC-HEAT | No heat | HVC | P1 | Y | N | N | N | N |
|   | HVC-COOL | No cooling | HVC | P3 | Y | N | N | N | N |
|   | HVC-THRM | Thermostat | HVC | P3 | Y | N | N | N | N |
|   | HVC-FILT | Filter change | HVC | P5 | Y | N | N | N | N |
|   | HVC-VENT | Ventilation or odor | HVC | P3 | Y | N | N | N | N |
|   | APP-FRDG | Refrigerator | APP | P3 | Y | N | Y | N | N |
|   | APP-RNGE | Range or oven | APP | P3 | Y | N | Y | N | N |
|   | APP-DISH | Dishwasher | APP | P4 | Y | N | Y | N | N |
|   | APP-WASH | Washer or dryer | APP | P3 | Y | N | Y | N | N |
|   | APP-MICR | Microwave | APP | P4 | Y | N | Y | N | N |
|   | CRP-DOOR | Door or hinge | CRP | P3 | Y | N | N | N | N |
|   | CRP-WIND | Window, blind or screen | CRP | P3 | Y | N | N | N | N |
|   | CRP-CABT | Cabinet or drawer | CRP | P4 | Y | N | N | N | N |
|   | CRP-PANT | Paint or drywall | CRP | P4 | Y | N | Y | N | N |
|   | CRP-FLOR | Flooring | CRP | P3 | Y | N | Y | N | N |
|   | CRP-FURN | Furniture assembly or move | CRP | P4 | Y | N | N | N | N |
|   | LCK-LOST | Lost key or lockout | LCK | P2 | Y | Y | N | N | N |
|   | LCK-RPLC | Lock repair or rekey | LCK | P3 | Y | Y | N | N | N |
|   | LCK-CARD | Card or fob | LCK | P3 | Y | N | N | N | N |
|   | LSF-ALRM | Fire alarm trouble | LSF | P1 | Y | Y | N | Y | Y |
|   | LSF-EXTG | Fire extinguisher | LSF | P3 | Y | Y | N | Y | N |
|   | LSF-SPRK | Sprinkler | LSF | P2 | Y | Y | N | Y | N |
|   | LSF-EXIT | Exit or emergency light | LSF | P3 | Y | Y | N | Y | N |
|   | LSF-GRAB | Grab bar or handrail | LSF | P3 | Y | N | N | N | N |
|   | ELV-STUC | Elevator entrapment | ELV | P1 | Y | Y | N | N | Y |
|   | ELV-SERV | Elevator service | ELV | P2 | Y | N | N | N | N |
|   | GRD-SNOW | Snow or ice | GRD | P3 | Y | N | N | N | N |
|   | GRD-LAWN | Lawn or landscaping | GRD | P4 | Y | N | N | N | N |
|   | GRD-IRRG | Irrigation | GRD | P4 | Y | N | N | N | N |
|   | GRD-POOL | Pool or spa | GRD | P3 | Y | N | N | N | N |
|   | GRD-PARK | Parking lot or sidewalk | GRD | P4 | Y | N | Y | N | N |
|   | HSK-SPIL | Spill cleanup | HSK | P2 | Y | N | N | N | N |
|   | HSK-CRPT | Carpet cleaning | HSK | P4 | Y | N | N | N | N |
|   | HSK-LAUN | Linen request | HSK | P4 | Y | N | N | N | N |
|   | PST-INSC | Insects | PST | P3 | Y | N | N | N | N |
|   | PST-RODT | Rodents | PST | P3 | Y | N | N | N | N |
|   | GEN-MOVE | Move-in or turnover | GEN | P4 | Y | N | N | N | N |
|   | GEN-EVNT | Event setup | GEN | P4 | Y | N | N | N | N |
|   | GEN-SIGN | Signage | GEN | P4 | Y | N | N | N | N |
|   | GEN-OTHR | Other | GEN | P3 | Y | N | N | N | Y |

**Sheet: Priorities**

| Action | PriorityCode | PriorityName | Clock | RespondMin | CompleteMin | RequesterCanPick |
|---|---|---|---|---|---|---|
|   | P1 | Critical | 24X7 | 60 | 480 | Y |
|   | P2 | High | STAFFED | 240 | 1440 | Y |
|   | P3 | Medium | STAFFED | 540 | 2700 | Y |
|   | P4 | Low | STAFFED | 1080 | 5400 | Y |
|   | P5 | Scheduled | STAFFED | 2700 | 10800 | N |

**Sheet: Roles**

| Action | RoleCode | RoleName | SeatType | Submit | SeeSiteRequests | Assign | ChangePriority | Close | RunReports | AdminConfig | Locked |
|---|---|---|---|---|---|---|---|---|---|---|---|
|   | ADMIN | Administrator | FULL | Y | Y | Y | Y | Y | Y | Y | Y |
|   | MANAGER | Facilities manager | FULL | Y | Y | Y | Y | Y | Y | Y | N |
|   | SUPV | Supervisor | FULL | Y | Y | Y | Y | Y | N | N | N |
|   | TECH | Technician | FULL | Y | Y | Y | Y | Y | N | N | N |
|   | CONTR | Contractor | CONTRACTOR | N | N | N | N | Y | N | N | N |
|   | VIEWER | Viewer | VIEWER | Y | Y | N | N | N | Y | N | N |
|   | REQ | Requester | FREE | Y | N | N | N | N | N | N | N |
|   | PORTAL | Resident portal user | FREE | Y | N | N | N | N | N | N | N |

**Sheet: JobTitles**

| Action | JobTitle | RoleCode | Scope |
|---|---|---|---|
|   | Sample Manager | MANAGER | ALL |
|   | Sample Technician | TECH | OWN |

**Sheet: Routing**

| Action | RuleNo | SiteGroup | CategoryCode | TypeCode | Priority | Window | AssignTeam | Note |
|---|---|---|---|---|---|---|---|---|
|   | 10 |   |   |   | P1 | AFTER | ONCALL | Critical after hours to on-call |
|   | 20 |   | HVC |   |   | ANY | CONTRCT | Heating and cooling to contractor |
|   | 30 |   | ELV |   |   | ANY | CONTRCT | Elevators to contractor |
|   | 40 |   | LSF |   |   | ANY | CONTRCT | Life safety to contractor |
|   | 90 |   |   |   |   | ANY | DISPATCH | Everything else to central dispatch |

… (2 more sheets in the original file: Notifications, FormFields)

## Keystead\_8.2\_Professional\_Configuration\_Guide.pdf

[Open the file](inputs/Keystead_8.2_Professional_Configuration_Guide.pdf) · PDF, 12 KB

```
--- page 1 of 4 ---
Keystead Facilities 8.2 Configuration Guide, Professional. KF-CG-82P rev. 3
1
Keystead Facilities 8.2
Configuration Guide, Professional edition
Document KF-CG-82P, revision 3, January 2026. For the person filling in the configuration workbook.
1. How configuration is loaded
Keystead arrives with a starter set already switched on. The configuration workbook lists every row of it. You
mark each row KEEP, EDIT, OFF or ADD and return the workbook. Implementation Services loads it to your
test site first, then to your live site. Any code you use in one tab has to exist, and be switched on, in the tab it
belongs to.
A row marked OFF stays in the system but nobody sees it. Rows can be switched back on at any time. Codes
on delivered rows cannot be changed. Sample rows cannot be deleted; mark them OFF.
2. What Professional includes
Item
Limit
Full seats (ADMIN, MANAGER, SUPV, TECH)
75 named people
Viewer seats
25 named people
Contractor logins
5
Requesters
No limit
Sites, active and planned
25
Teams switched on
30
Request types switched on
50, of which up to 10 may be your own
Categories of your own
3
Routing rules switched on
25
Form fields of your own
8
Photo storage
250 GB
Not included in Professional: Mobile Plus (offline work), Inventory, Preventive Maintenance Planner, Voice
Dispatch. Each is a separate subscription.
3. Settings, calendars and holidays
SET-TERM replaces the word “Property” everywhere it appears on screen, including the label of the site field
on the request form. SET-PORTAL and the PORTAL role go together: switch both off if residents will not sign
in. SET-PUBFORM lets anyone with the web address enter a request without signing in.
SET-SSO takes SAML. Your identity team exchanges metadata with Keystead before the test load. Job title
and home location are read from your HR record at each sign-in.
Languages: English (en), Spanish (es) and French (fr) are supplied. There are no other language packs in 8.2
and customers cannot add one. Names and labels you add or change show as you typed them in every
language until you send Keystead a translation list, which can follow the load.
Calendars set when a STAFFED clock runs and what counts as after hours. Hours use a 24-hour clock. Dates
on the Holidays tab are treated as closed all day. Enter the date that is actually taken off.

--- page 2 of 4 ---
Keystead Facilities 8.2 Configuration Guide, Professional. KF-CG-82P rev. 3
2
4. Teams and sites
Field
Rule
TeamCode
3 to 8 capital letters, digits or hyphens. The word SITE is reserved (see section 7).
TeamName
Up to 30 characters
LeadTitle, LeadSMS
The supervisor for that team. Notices sent to SUPV go to this number, or to the lead’s email
on their user record.
TeamSMS, TeamEmail
Where TEAM notices go
SiteCode
3 to 8 capital letters or digits, starting with a letter
SiteName
Up to 30 characters
SiteGroup
Up to 10 capital letters. Any grouping you like; routing and the GROUP scope use it.
DefaultTeam
The team that gets every request no routing rule has claimed
CostCenter
Up to 10 characters, copied to each request
Status
ACTIVE, or PLANNED for a site not yet open. Requests cannot be entered for a PLANNED
site.
One team may be the default for several sites. Every team of type CONTRACTOR is given one contractor
login, which sees only requests assigned to that team.
5. Categories and request types
•
Your own category codes are three capital letters. A category can be switched off once every type in it is off.
•
Your own type codes are the category code, a hyphen and four capital letters, for example PLM-SUMP.
TypeName is up to 30 characters.
•
DefaultPriority is a single value. It applies all year and to every site. Routing rules cannot change a priority.
•
RequesterVisible = N hides the type from the REQ and VIEWER roles. Staff with a full seat still see it.
•
CloseNoteRequired = Y stops a request being closed until a note is entered.
•
LifeSafety = Y puts the request in the life safety log, whatever its category.
•
Locked types (fire alarm trouble, elevator entrapment, other) must stay on under their delivered names.
Their other columns can be edited.
6. Priorities
PriorityName is up to 12 characters. Clock is 24X7 or STAFFED and applies to both timers. RespondMin runs
from entry until someone accepts the request. CompleteMin runs from entry until it is closed. Both are in
minutes. On a STAFFED clock only open minutes count: with the delivered calendar of 08:00 to 17:00, one
working day is 540. The largest value either timer takes is 43,200.
RequesterCanPick = N hides the priority on the form, and the request takes the default for its type.
7. Roles, job titles and routing
Each job title in your HR system needs one row on JobTitles, spelled as in HR. A person whose title is not
listed cannot sign in. Scope sets which sites the person sees:

--- page 3 of 4 ---
Keystead Facilities 8.2 Configuration Guide, Professional. KF-CG-82P rev. 3
3
Scope
Meaning
OWN
The person’s home location in HR. For SUPV and TECH it also takes in every other site with the
same DefaultTeam.
GROUP
Every site in one SiteGroup. For someone based away from the sites, the group is picked on the
user record after the load.
ALL
Every site
People with no site as home location and an OWN scope choose a site on the form and see only the requests
they entered.
Routing rules are read once, when a request is entered, from the lowest RuleNo up. The first rule that matches
assigns the request and the rest are skipped. Blank columns match anything. Each column takes one value.
Window is ANY, STAFFED (inside the site’s calendar) or AFTER (outside it, including holidays). If no rule
matches, the request goes to the site’s DefaultTeam. Entering SITE as AssignTeam sends a match to that
same default team. RuleNo can be changed on delivered rows and need not be consecutive.
8. Notices
Audience
Who gets it
REQUESTER
The person who entered the request
TEAM
The TeamEmail or TeamSMS of the assigned team
SUPV
The lead of the assigned team
MANAGER
Everyone with the MANAGER role whose scope covers the site
ALL
Everyone with a login
•
PriorityFilter limits a notice to the priorities listed, separated by semicolons. Blank means all.
•
DelayMin is used by NTF-06 only. It takes one delay and one audience; there is no second step.
•
NTF-07 goes out when the RespondMin of the request’s priority runs out and nobody has accepted it.
•
SendTime is used by NTF-09 and NTF-10. NTF-09 goes out every day and attaches a list showing number,
site, location, type, priority and age.
•
Audience, Channel, PriorityFilter, DelayMin, SendTime and MessageText can all be edited. Notice rows
cannot be added.
•
A text message is cut off at 160 characters after the fields are filled in.
Field in MessageText
Longest
Field in MessageText
Longest
{ReqNo}
10
{Description}
500
{SiteName}
30
{CloseNote}
500
{Location}
20
{ContactName}
40
{TypeName}
30
{ContactPhone}
14
{Priority}
12
{TeamName}
30
{Status}
12
{OpenCount}, {OverdueCount}
4 each
{Link}
28

--- page 4 of 4 ---
Keystead Facilities 8.2 Configuration Guide, Professional. KF-CG-82P rev. 3
4
9. The request form
OnForm = N takes a field off. Leave Position blank on a field that is off, and number the rest from 1 in the order
they should appear. Labels can be edited on unlocked fields; FLD-SITE takes its label from SET-TERM. The
choices on a delivered CHOICE field are fixed. Your own fields are coded CUS-01 to CUS-08, take any
FieldType except SITE and TYPE, and show on the request, in searches and in exports. Separate choices with
semicolons. Labels are up to 60 characters.
10. Delivered reports
Report
Content
Output
RPT-01
Open requests by site
Screen, Excel
RPT-02
Requests by type and month
Screen, Excel
RPT-03
Overdue requests
Screen, Excel
RPT-04
Response and completion times by site and priority, any month
Screen, Excel, PDF
RPT-05
Work by technician
Screen, Excel
RPT-06
Reopened requests
Screen, Excel
RPT-07
Requests by cost center
Screen, Excel
RPT-08
Contractor response
Screen, Excel
RPT-09
Life safety log: every request of a type marked LifeSafety = Y, with dates
entered, accepted and closed, and closing notes
Screen, Excel, PDF
RPT-10
Location history: all requests for one unit or area
Screen, PDF
11. Loading history
Closed requests from an earlier system can be loaded once, after the configuration is live, with the history
loader: one CSV, up to 25,000 rows, entered within the last 24 months. Each row needs a SiteCode and a
TypeCode that exist in your configuration, including ones marked OFF, and keeps its old number. A site that
has been sold is added as a PLANNED site if its history is wanted.
12. Known limits in 8.2
•
The mobile app needs a data connection. Work offline is part of Mobile Plus.
•
There is no signature capture. A photo of a signed slip can be attached to a request.
•
A type has one default priority (section 5). There is no seasonal setting. An administrator can change the
default at any time, and requests already entered keep the priority they have.
•
Notices go by email and text only.
```

## Lyngdale\_Communities\_Crews\_Positions.xlsx

[Open the file](inputs/Lyngdale_Communities_Crews_Positions.xlsx) · Excel workbook, 19 KB

**Sheet: Communities**

| Lyngdale Senior Communities: communities and crews |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Maintained by Plant Operations. Updated 3/6/2026. |   |   |   |   |   |   |   |   |   |   |   |   |
| Site no. | Property code | Community | Street address | City | State | ZIP | Region | Apartments | Level of care | Status | Maintenance crew | Cost center |
| 101 | LYN | Lyngdale House | 3115 Pillsbury Ave S | Minneapolis | MN | 55408 | West | 142 | AL, MC | Open | Own crew | 4101 |
| 102 | PWD | Powderhorn Commons | 3420 14th Ave S | Minneapolis | MN | 55407 | East | 118 | IL, AL | Open | Own crew | 4102 |
| 104 | STA | St. Anthony Gables | 2705 Silver Lane NE | St. Anthony | MN | 55418 | East | 64 | AL | Open | Shares Roselawn Court crew | 4104 |
| 105 | RSV | Roselawn Court | 1890 Hamline Ave N | Roseville | MN | 55113 | East | 126 | IL, AL, MC | Open | Own crew (also covers St. Anthony Gables) | 4105 |
| 107 | WBL | Birch Lake Landing | 4460 Centerville Rd | White Bear Lake | MN | 55110 | East | 72 | IL, AL | Open | Shares Maplewood Heights crew | 4107 |
| 108 | MPW | Maplewood Heights | 2255 Hazelwood St | Maplewood | MN | 55109 | East | 110 | AL, MC | Open | Own crew (also covers Birch Lake Landing) | 4108 |
| 110 | OAK | Oakdale Terrace | 7120 10th St N | Oakdale | MN | 55128 | East | 70 | IL | Sold 9/30/2025 | None | 4110 |
| 111 | EAG | Eagan Crossing | 3675 Pilot Knob Rd | Eagan | MN | 55122 | East | 134 | IL, AL, MC | Open | Own crew | 4111 |
| 112 | BLM | Normandale Place | 9240 Normandale Blvd | Bloomington | MN | 55437 | West | 156 | IL, AL, MC | Open | Own crew | 4112 |
| 114 | EDN | Edina Grange | 7015 York Ave S | Edina | MN | 55435 | West | 148 | IL, AL | Open | Own crew | 4114 |
| 115 | HOP | Hopkins Mill Residence | 612 Mainstreet | Hopkins | MN | 55343 | West | 58 | AL | Open | Shares Glen Lake crew | 4115 |
| 117 | MTK | The Residences at Glen Lake Shores | 14510 Excelsior Blvd | Minnetonka | MN | 55345 | West | 122 | IL, AL | Open | Own crew (also covers Hopkins Mill) | 4117 |
| 118 | PLY | Medicine Lake Commons | 1725 South Shore Dr | Plymouth | MN | 55441 | West | 112 | AL, MC | Open | Own crew | 4118 |
| 120 | MGR | Elm Creek Senior Living and Memory Care | 13300 Elm Creek Blvd N | Maple Grove | MN | 55369 | West | 138 | AL, MC | Open | Own crew | 4120 |
| 121 | BPK | Brooklyn Park Village | 8401 Noble Ave N | Brooklyn Park | MN | 55443 | West | 96 | IL, AL | Open | Own crew | 4121 |
| 123 | CHN | Chanhassen Meadows | 890 West 78th St | Chanhassen | MN | 55317 | West | 104 | IL, AL | Opens 6/15/2026 | Own crew (hired for May 18 start) | 4123 |
| AL = assisted living, IL = independent living, MC = memory care. |   |   |   |   |   |   |   |   |   |   |   |   |
| Home office (900 Second Ave S, Minneapolis) is leased and the landlord maintains it. It is not a maintenance site. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Crews and contractors**

| Crew or contractor | Kind | Covers | Lead | Lead phone (text) | Crew phone (text) | Email |
|---|---|---|---|---|---|---|
| Lyngdale House crew | In-house crew | Lyngdale House | Maintenance Supervisor | 612-555-0110 | 612-555-0150 | maint-lyn@lyngdale.org |
| Powderhorn crew | In-house crew | Powderhorn Commons | Maintenance Supervisor | 612-555-0112 | 612-555-0152 | maint-pwd@lyngdale.org |
| Roselawn crew | In-house crew | Roselawn Court, St. Anthony Gables | Maintenance Supervisor | 651-555-0115 | 651-555-0155 | maint-rsv@lyngdale.org |
| Maplewood crew | In-house crew | Maplewood Heights, Birch Lake Landing | Maintenance Supervisor | 651-555-0118 | 651-555-0158 | maint-mpw@lyngdale.org |
| Eagan crew | In-house crew | Eagan Crossing | Maintenance Supervisor | 651-555-0121 | 651-555-0161 | maint-eag@lyngdale.org |
| Normandale crew | In-house crew | Normandale Place | Maintenance Supervisor | 952-555-0122 | 952-555-0162 | maint-blm@lyngdale.org |
| Edina crew | In-house crew | Edina Grange | Maintenance Supervisor | 952-555-0124 | 952-555-0164 | maint-edn@lyngdale.org |
| Glen Lake crew | In-house crew | Glen Lake Shores, Hopkins Mill | Maintenance Supervisor | 952-555-0127 | 952-555-0167 | maint-mtk@lyngdale.org |
| Medicine Lake crew | In-house crew | Medicine Lake Commons | Maintenance Supervisor | 763-555-0128 | 763-555-0168 | maint-ply@lyngdale.org |
| Elm Creek crew | In-house crew | Elm Creek | Maintenance Supervisor | 763-555-0130 | 763-555-0170 | maint-mgr@lyngdale.org |
| Brooklyn Park crew | In-house crew | Brooklyn Park Village | Maintenance Supervisor | 763-555-0131 | 763-555-0171 | maint-bpk@lyngdale.org |
| Chanhassen crew | In-house crew | Chanhassen Meadows (from 5/18/2026) | Maintenance Supervisor | 952-555-0133 | 952-555-0173 | maint-chn@lyngdale.org |
| On-call, East | On-call rotation | All East communities, outside maintenance hours | On-call Supervisor (rotates weekly) | 651-555-0171 | 651-555-0172 | oncall-east@lyngdale.org |
| On-call, West | On-call rotation | All West communities, outside maintenance hours | On-call Supervisor (rotates weekly) | 612-555-0173 | 612-555-0174 | oncall-west@lyngdale.org |
| HVAC techs | In-house crew | All communities | Regional Facilities Manager | 612-555-0176 | 612-555-0177 | hvac@lyngdale.org |
| Life safety | In-house desk | All communities | Life Safety Coordinator | 612-555-0178 | 612-555-0178 | lifesafety@lyngdale.org |
| IT Service Desk | In-house desk | All communities | IT Service Desk Lead | 612-555-0180 | 612-555-0181 | servicedesk@lyngdale.org |
| Halvorsen Elevator Service | Contractor, agreement LY-2024-031 | All elevators, 24 hours | Dispatcher | 763-555-0186 | 763-555-0187 | dispatch@halvorsenelevator.com |
| Twin Prairie Pest Control | Contractor, agreement LY-2025-008 | All communities, weekdays | Office | 651-555-0189 | 651-555-0190 | service@twinprairiepest.com |

**Sheet: Positions**

| Filled positions by home location, HR extract 3/2/2026. Chanhassen (CHN) is the approved hiring plan for opening. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Job title (as in HR) | LYN | PWD | STA | RSV | WBL | MPW | EAG | BLM | EDN | HOP | MTK | PLY | MGR | BPK | CHN |
| Executive Director | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Director of Nursing | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Nurse Manager | 2 | 2 | 1 | 2 | 1 | 1 | 2 | 2 | 2 | 1 | 2 | 1 | 2 | 1 | 1 |
| Registered Nurse | 7 | 5 | 3 | 6 | 4 | 5 | 6 | 7 | 8 | 3 | 6 | 5 | 7 | 5 | 5 |
| Licensed Practical Nurse | 10 | 9 | 5 | 9 | 5 | 7 | 10 | 11 | 10 | 4 | 9 | 8 | 10 | 7 | 7 |
| Resident Assistant | 65 | 48 | 29 | 51 | 32 | 49 | 62 | 72 | 64 | 24 | 50 | 49 | 60 | 39 | 48 |
| Medication Aide | 13 | 11 | 6 | 11 | 6 | 10 | 12 | 14 | 13 | 6 | 12 | 10 | 12 | 8 | 10 |
| Memory Care Coordinator | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 |
| Life Enrichment Coordinator | 3 | 2 | 1 | 2 | 1 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 |
| Front Desk Associate | 5 | 4 | 2 | 5 | 3 | 4 | 5 | 6 | 6 | 2 | 4 | 4 | 5 | 4 | 4 |
| Culinary Director | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Cook | 6 | 6 | 3 | 6 | 3 | 5 | 6 | 8 | 7 | 3 | 6 | 5 | 7 | 4 | 4 |
| Dining Server | 18 | 15 | 8 | 15 | 8 | 14 | 17 | 18 | 18 | 8 | 16 | 14 | 17 | 12 | 12 |
| Housekeeping Supervisor | 1 | 1 | 0 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 |
| Housekeeper | 10 | 9 | 5 | 10 | 6 | 9 | 10 | 12 | 11 | 4 | 10 | 9 | 11 | 8 | 8 |
| Maintenance Supervisor | 1 | 1 | 0 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 |
| Maintenance Technician I | 2 | 2 | 1 | 2 | 1 | 2 | 2 | 2 | 2 | 1 | 1 | 2 | 2 | 1 | 1 |
| Maintenance Technician II | 2 | 1 | 0 | 1 | 0 | 1 | 2 | 2 | 2 | 0 | 2 | 1 | 2 | 1 | 1 |
| HVAC Technician | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Life Safety Coordinator | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Regional Facilities Manager | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Director of Plant Operations | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Vice President, Operations | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Director of Regulatory Compliance | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Controller | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Accounting Specialist | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Human Resources Generalist | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Resident Services Coordinator | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Manager, Business Applications | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Business Systems Analyst | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| IT Service Desk Lead | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| IT Service Desk Analyst | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total | 149 | 119 | 67 | 126 | 73 | 115 | 142 | 162 | 150 | 60 | 125 | 116 | 143 | 97 | 108 |

… (more columns in the original file)

**Sheet: Old category codes**

| Code | What it covers | Note |
|---|---|---|
| LEAK | Leak, water on floor or ceiling |   |
| TOILET | Toilet stopped up or running |   |
| DRAIN | Sink, tub or floor drain slow |   |
| FAUCET | Faucet, shower head, toilet seat and other fixtures |   |
| HOTWTR | No hot water |   |
| DISPOSL | Garbage disposal |   |
| OUTLET | Outlet or wall switch |   |
| LTINT | Light out, apartment or hallway |   |
| LTEXT | Light out, exterior or garage |   |
| POWER | Power out, breaker tripped |   |
| GENSET | Generator | Maintenance only |
| HEAT | No heat |   |
| AC | No air conditioning |   |
| TSTAT | Thermostat |   |
| FILTER | Filter change, unscheduled | Maintenance only |
| ODOR | Ventilation, bath fan, odor |   |
| FRIDGE | Refrigerator or freezer, apartment |   |
| STOVE | Stove or oven, apartment |   |
| DW | Dishwasher, apartment |   |
| WSHDRY | Washer or dryer |   |
| MICRO | Microwave |   |
| DOOR | Door, hinge, closer |   |
| WINDOW | Window, blind, screen |   |
| CABNT | Cabinet or drawer |   |
| PAINT | Paint, drywall, patch |   |
| FLOOR | Flooring repair: tile, vinyl, loose carpet |   |
| ASSMBL | Assemble or move furniture |   |
| KEYS | Lost key or locked out |   |
| LOCK | Lock repair or rekey |   |
| FOB | Card or fob |   |
| FIREAL | Fire alarm panel trouble | Maintenance only |
| EXTING | Fire extinguisher | Maintenance only |
| SPRNK | Sprinkler head or riser | Maintenance only |
| EXITLT | Exit sign or emergency light |   |
| GRAB | Grab bar or handrail |   |
| ELEVST | Person stuck in elevator |   |
| ELEV | Elevator problem, no one inside |   |
| SNOW | Snow or ice |   |
| LAWN | Lawn, shrubs, trees |   |
| IRRIG | Sprinkler system, lawn | Contractor does most of this |
| PARKLT | Parking lot or sidewalk |   |
| HSKP | Housekeeping | Do not use, call Housekeeping |
| EVENT | Table and chair setup | Moved to Life Enrichment Oct 2025 |
| PEST | Bugs, mice, anything alive |   |
| TURN | Apartment turn after move-out | Supervisors open these |
| SIGN | Signs and door name plates |   |
| NURSCL | Nurse call, pull cord or station |   |
| PEND | Pendant not working |   |
| WANDER | Memory care door alarm |   |
| LIFTBD | Patient lift or hospital bed |   |
| WHLCHR | Wheelchair or walker |   |
| TVCBL | TV, cable or phone hookup |   |
| PICTR | Hang pictures, shelves, mirrors |   |
| KITCH | Commercial kitchen equipment |   |
| HEARLP | Hearing loop, chapel or theater |   |
| MISC | Anything else |   |
| PAGER | Staff pagers | Retired 2021 |
| VCR | Community room VCR or DVD | Retired 2019 |
| WTRCLR | Bottled water cooler | Retired 2022 |

## Maintenance\_Request\_Requirements\_2026-03-05.docx

[Open the file](inputs/Maintenance_Request_Requirements_2026-03-05.docx) · Word document, 40 KB

#### Maintenance requests: what we need from Keystead

Lyngdale Senior Communities, Plant Operations  
Agreed at the workshops on February 11 and February 18, 2026. Approved by Bruce Ortega, Director of Plant Operations, March 5, 2026.

At the workshops: Bruce Ortega; Keith Boudreaux, Maintenance Supervisor, Eagan Crossing; Angela Welch, Director of Regulatory Compliance; Pedro Andrews, IT Service Desk Lead; Rebecca Silva, Executive Director, Edina Grange; Jeremy Ferguson, Controller; Janice Rodriguez, Manager, Business Applications.

Keystead replaces the Work Request Log on Monday, May 4, 2026, in all open communities on the same day. Preventive maintenance schedules come later in the year and are not covered here.

##### Communities and crews

| **No.** | **What we need**                                                                                                                                                           |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R-01    | Set up every open community under its property code and cost center. Leave out Oakdale Terrace, which we sold. Load Chanhassen Meadows as planned so it is ready for June. |
| R-02    | The system says “community”, not “property”. Where a name is too long to fit, use what people call the place: Glen Lake Shores, Elm Creek.                                 |
| R-03    | A request goes straight to the crew that looks after that community. Nobody sits in the middle handing work out.                                                           |

##### What people can ask for

| **No.** | **What we need**                                                                                                                                                            |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R-04    | Use the package’s request types wherever one fits. Add our own only where nothing it ships with covers the work.                                                            |
| R-05    | A type stays on the list if we had ten or more of that kind of request in 2025, not counting voids, or if it is in Table B. Anything rarer comes in under Other.            |
| R-06    | Housekeeping, linens and event setups are not ours, however many we got. None of those should be on the list.                                                               |
| R-07    | Pests are one type, called Pests. The same contractor comes for ants or mice. “Move-in or turnover” should be called Apartment turn.                                        |
| R-08    | Every type starts at the priority in Table A.                                                                                                                               |
| R-09    | No heat starts as Emergency from October 1 to April 30 and as Urgent the rest of the year.                                                                                  |
| R-10    | Only maintenance opens generator, sprinkler, extinguisher, fire alarm, filter change, elevator service and apartment turn requests. Other staff should not see those seven. |
| R-11    | A closing note is required on everything in Table B and on lifts, beds, wheelchairs and walkers. It is optional on everything else. Photos are always optional.             |

##### The request form

| **No.** | **What we need**                                                                                                                                                                                                                       |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R-12    | Keep it short: community, type of problem, description, name, phone, apartment or area, a photo if they have one, and the three questions in the next three lines. Take everything else off. Apartment or area and phone are required. |
| R-13    | Ask whether we may enter the apartment, with three choices: Yes, Call first, Resident must be there. Required.                                                                                                                         |
| R-14    | Ask “Check with the nurse before entering?”, Yes or No. Required. No reason is asked for or recorded.                                                                                                                                  |
| R-15    | Ask “Does the item belong to the resident?”, Yes or No. Optional.                                                                                                                                                                      |
| R-16    | The form is available in Spanish and Somali as well as English.                                                                                                                                                                        |
| R-17    | Keep our WR prefix. Start new numbers at 70001 so they never meet a number in the old log.                                                                                                                                             |
| R-18    | If the fix did not hold, the person who asked can reopen the request for 14 days.                                                                                                                                                      |

##### Priorities and clocks

| **No.** | **What we need**                                                                                                                                                                                                                                          |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R-19    | Four priorities with the times in Table C. “Respond” means someone has accepted it.                                                                                                                                                                       |
| R-20    | Maintenance hours are Monday to Friday, 7:30 a.m. to 4:00 p.m., in every community. The clock stops on the holidays in Table D. A holiday that falls on a Saturday is taken on the Friday before, and one on a Sunday on the Monday after.                |
| R-21    | Crew supervisors, the life safety coordinator, the IT service desk lead and the regional facilities managers can assign work and change a priority. Technicians accept and close work but do neither. People entering a request cannot choose a priority. |

##### Who can see and do what

| **No.** | **What we need**                                                                                                                                                                                                                                      |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R-22    | Everyone signs in with their Lyngdale login (lyngdale.org). No separate password, and nothing open to the public.                                                                                                                                     |
| R-23    | Every employee can enter a request, and can see the requests at their own community so that the same problem is not entered five times.                                                                                                               |
| R-24    | Crew supervisors and technicians work in the communities their crew covers. HVAC technicians, the life safety coordinator and the IT service desk lead and analysts work across all of them. The two regional facilities managers have East and West. |
| R-25    | Executive directors can look at and report on their own community. The Vice President of Operations, the Director of Regulatory Compliance and the Controller can do the same for all communities. None of them assigns or closes work.               |
| R-26    | Supervisors and regional managers can run reports on what they cover.                                                                                                                                                                                 |
| R-27    | Only the Director of Plant Operations and Business Applications (the manager and the analysts) can change the setup.                                                                                                                                  |
| R-28    | Residents and families do not sign in. The front desk enters requests for them.                                                                                                                                                                       |

##### Where the work goes

| **No.** | **What we need**                                                                                                                                                      |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R-29    | Outside maintenance hours, Emergency and Urgent requests go to on-call, East or West. Routine and Planned ones wait for the usual crew.                               |
| R-30    | No heat and no cooling go to the HVAC technicians. Thermostats, filters and ventilation stay with the crew.                                                           |
| R-31    | Generator, fire alarm, extinguisher, sprinkler and exit light requests go to the life safety coordinator. Grab bars and handrails stay with the crew.                 |
| R-32    | Nurse call, pendant and memory care door alarm requests go to the IT Service Desk.                                                                                    |
| R-33    | Anything with an elevator goes to Halvorsen at any hour. Pests go to Twin Prairie. The on-call rule comes ahead of every other rule in this section except elevators. |

##### Notices

| **No.** | **What we need**                                                                                                                                                                                                            |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R-34    | The person who asked gets an email when the request is received and another when it is done. Nothing in between.                                                                                                            |
| R-35    | The crew or contractor gets an email for everything assigned to them, and a text as well if it is Emergency or Urgent.                                                                                                      |
| R-36    | If nobody has accepted an Emergency in 15 minutes, text the supervisor. If nobody has by 30 minutes, text the regional facilities manager.                                                                                  |
| R-37    | Supervisors get a list of their open and overdue requests by email at 7:00 every morning.                                                                                                                                   |
| R-38    | No email or text carries a resident’s or employee’s name, the description, the closing note or anything else about a person’s health. Request number, community, apartment or area, type, priority and the link are enough. |
| R-39    | Nothing else is sent: no surveys, summaries, tips or product news.                                                                                                                                                          |

##### Records and reports

| **No.** | **What we need**                                                                                                                       |
|---------|----------------------------------------------------------------------------------------------------------------------------------------|
| R-40    | A monthly report of response and completion times by community and priority.                                                           |
| R-41    | A life safety log we can hand to a state surveyor as a PDF, covering everything in Table B, with dates and closing notes.              |
| R-42    | Keep closed requests searchable for seven years.                                                                                       |
| R-43    | Bring the 2025 log in so that a crew can see what has been done in an apartment. We need to know which new type each old code becomes. |
| R-44    | When an apartment turns over, the supervisor can print everything we have done in it.                                                  |
| R-45    | The Controller gets a count of requests by cost center.                                                                                |
| R-46    | We can see how quickly Halvorsen and Twin Prairie respond.                                                                             |

##### Out in the buildings

| **No.** | **What we need**                                                                                                          |
|---------|---------------------------------------------------------------------------------------------------------------------------|
| R-47    | Technicians can open, update and close work on their phones where there is no signal, such as boiler rooms and basements. |
| R-48    | The resident can sign on the technician’s phone when work is finished in the apartment.                                   |

##### Table A. Starting priority

| **Priority** | **Types of request**                                                                                                                                                                                                                         |
|--------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Emergency    | Leak or flooding; power loss; generator; fire alarm trouble; sprinkler; elevator entrapment; nurse call or pendant; memory care door alarm. No heat: see R-09.                                                                               |
| Urgent       | Clogged drain or toilet; no hot water; no cooling; refrigerator; lost key or lockout; lock repair; exit or emergency light; grab bar or handrail; elevator service; snow or ice; patient lift or hospital bed; commercial kitchen equipment. |
| Planned      | Paint or drywall; flooring; lawn or landscaping; apartment turn; filter change.                                                                                                                                                              |
| Routine      | Everything else.                                                                                                                                                                                                                             |

##### Table B. Life safety and regulatory list (Angela Welch)

Fire alarm trouble; sprinkler; fire extinguisher; exit or emergency light; generator; grab bar or handrail; elevator entrapment; nurse call or pendant; memory care door alarm.

##### Table C. Response and completion times

| **Priority** | **Respond within** | **Fixed or made safe within** | **Clock runs**    |
|--------------|--------------------|-------------------------------|-------------------|
| Emergency    | 30 minutes         | 4 hours                       | Around the clock  |
| Urgent       | 2 hours            | 24 hours                      | Around the clock  |
| Routine      | 1 maintenance day  | 5 maintenance days            | Maintenance hours |
| Planned      | 3 maintenance days | 20 maintenance days           | Maintenance hours |

A maintenance day is one full day of maintenance hours.

##### Table D. Holidays

New Year’s Day, Martin Luther King Jr. Day, Memorial Day, Juneteenth, Independence Day, Labor Day, Thanksgiving Day, the day after Thanksgiving, Christmas Day.

## WorkRequestLog\_2025.csv

[Open the file](inputs/WorkRequestLog_2025.csv) · CSV table, 562 KB

| WR\_NO | DATE\_ENTERED | TIME\_ENTERED | SITE\_NO | LOCATION | CATEGORY | DESCRIPTION | PRI | STATUS | DATE\_DONE |
|---|---|---|---|---|---|---|---|---|---|
| WR51207 | 01/01/2025 | 06:33 | 105 | 308 | LEAK | Leak behind washer | H | CLOSED | 01/02/2025 |
| WR51208 | 01/01/2025 | 06:33 | 114 | 307 | TOILET | toilet plugged | M | CLOSED | 01/01/2025 |
| WR51209 | 01/01/2025 | 06:58 | 120 | 426 | DRAIN | Shower not draining | L | CLOSED | 01/01/2025 |
| WR51210 | 01/01/2025 | 07:42 | 117 | 319 | ASSMBL | Assemble bookcase | M | CLOSED | 01/04/2025 |
| WR51211 | 01/01/2025 | 09:00 | 111 | 314 | HEAT | No heat | H | CLOSED | 01/01/2025 |
| WR51212 | 01/01/2025 | 10:09 | 105 | 313 | KEYS | Mailbox key lost | M | CLOSED | 01/01/2025 |
| WR51213 | 01/01/2025 | 10:22 | 117 | 412 | DOOR | apt door sticks | M | CLOSED | 01/01/2025 |
| WR51214 | 01/01/2025 | 10:29 | 118 | Side lot | SNOW | ice by front entry | H | CLOSED | 01/01/2025 |
| WR51215 | 01/01/2025 | 10:32 | 111 | 224 | PEND | pendant low battery | L | CLOSED | 01/17/2025 |
| WR51216 | 01/01/2025 | 10:59 | 112 | 124 | TURN | turn, paint and carpet | H | CLOSED | 01/18/2025 |
| WR51217 | 01/01/2025 | 11:36 | 117 | 422 | HEAT | apt 61 degrees | H | CLOSED | 01/01/2025 |
| WR51218 | 01/01/2025 | 11:36 | 108 | 208 | PICTR | mount shelf | H | CLOSED | 01/01/2025 |
| WR51219 | 01/01/2025 | 12:52 | 110 | 220 | PEND | pendant not registering | H | CLOSED | 01/01/2025 |
| WR51220 | 01/01/2025 | 13:00 | 108 | 308 | PICTR | mount shelf | L | CLOSED | 01/02/2025 |
| WR51221 | 01/01/2025 | 13:12 | 111 | 330 | LEAK | ceiling wet in bathroom | H | CLOSED | 01/01/2025 |
| WR51222 | 01/01/2025 | 13:27 | 105 | 329 | CABNT | drawer off track | H | CLOSED | 01/01/2025 |
| WR51223 | 01/01/2025 | 14:03 | 112 | 322 | TURN | Turn, ready by 1st | M | CLOSED | 01/17/2025 |
| WR51224 | 01/01/2025 | 14:03 | 102 | 407 | TURN | light turn | M | CLOSED | 01/14/2025 |
| WR51225 | 01/01/2025 | 14:29 | 110 | Hall 2W | EXITLT | Exit sign out | L | CLOSED | 01/02/2025 |
| WR51226 | 01/01/2025 | 14:56 | 114 | 414 | GRAB | grab bar loose | L | CLOSED | 01/06/2025 |
| WR51227 | 01/01/2025 | 15:41 | 102 | 415 | PAINT | paint touch up | M | CLOSED | 01/21/2025 |
| WR51228 | 01/01/2025 | 17:41 | 102 | 232 | KEYS | Mailbox key lost | L | CLOSED | 01/05/2025 |
| WR51229 | 01/02/2025 | 05:23 | 114 | 428 | ASSMBL | Move bed to other wall | M | CLOSED | 01/03/2025 |
| WR51230 | 01/02/2025 | 05:35 | 114 | Laundry 2 | LTINT | Lights flickering | M | CLOSED | 01/05/2025 |
| WR51231 | 01/02/2025 | 06:02 | 108 | 303 | TURN | TURN, READY BY 1ST | M | CLOSED | 01/08/2025 |
| WR51232 | 01/02/2025 | 06:12 | 102 | 130 | FAUCET | Kitchen faucet handle stiff | M | CLOSED | 01/03/2025 |
| WR51233 | 01/02/2025 | 06:42 | 101 | 119 | NURSCL | Nurse call light stays on | H | CLOSED | 01/02/2025 |
| WR51234 | 01/02/2025 | 07:08 | 110 | 316 | TOILET | toilet wont flush | L | CLOSED | 01/06/2025 |
| WR51235 | 01/02/2025 | 09:59 | 108 | Patio | SNOW | Snow piled at side door | M | CLOSED | 01/02/2025 |
| WR51236 | 01/02/2025 | 10:03 | 111 | Side lot | SNOW | Ice by front entry | H | CLOSED | 01/02/2025 |
| WR51237 | 01/02/2025 | 10:22 | 105 | 201 | HEAT | baseboard cold | H | CLOSED | 01/02/2025 |
| WR51238 | 01/02/2025 | 10:29 | 102 | 309 | PAINT | Wall scuffed, paint | L | CLOSED | 01/16/2025 |
| WR51239 | 01/02/2025 | 11:03 | 118 | 219 | NURSCL | pull cord not alarming | H | CLOSED | 01/02/2025 |
| WR51240 | 01/02/2025 | 11:07 | 117 | Patio | SNOW | Walk needs salt | M | CLOSED | 01/05/2025 |
| WR51241 | 01/02/2025 | 11:17 | 108 | 224 | WSHDRY | Washer error code | M | CLOSED | 01/05/2025 |
| WR51242 | 01/02/2025 | 11:21 | 118 | 127 | STOVE | Oven wont heat | M | CLOSED | 01/07/2025 |
| WR51243 | 01/02/2025 | 11:23 | 101 | 432 | HEAT | baseboard cold | H | CLOSED | 01/02/2025 |
| WR51244 | 01/02/2025 | 11:38 | 102 | 301 | FLOOR | tile cracked | M | CLOSED | 01/28/2025 |
| WR51245 | 01/02/2025 | 11:39 | 110 | North walk | SNOW | snow piled at side door | M | CLOSED | 01/02/2025 |
| WR51246 | 01/02/2025 | 12:59 | 120 | 310 | LEAK | water under kitchen sink | H | CLOSED | 01/02/2025 |
| WR51247 | 01/02/2025 | 13:20 | 112 | 323 | TURN | turn, paint and carpet | M | CLOSED | 01/10/2025 |
| WR51248 | 01/02/2025 | 15:26 | 112 | 320 | LTINT | lamp over sink out | M | CLOSED | 01/02/2025 |
| WR51249 | 01/02/2025 | 16:32 | 108 | 218 | PICTR | Hang mirror | H | CLOSED | 01/02/2025 |
| WR51250 | 01/02/2025 | 17:25 | 104 | 427 | HEAT | baseboard cold | H | CLOSED | 01/02/2025 |
| WR51251 | 01/02/2025 | 17:39 | 108 | Lobby | HSKP | Needs linens | L | CLOSED | 01/06/2025 |
| WR51252 | 01/02/2025 | 18:44 | 101 | 307 | HOTWTR | WATER ONLY LUKEWARM | M | CLOSED | 01/05/2025 |
| WR51253 | 01/03/2025 | 05:15 | 115 | 312 | LEAK | Water under kitchen sink | H | CLOSED | 01/05/2025 |
| WR51254 | 01/03/2025 | 05:21 | 114 | Hall 1E | DOOR | Apt door sticks | M | CLOSED | 01/03/2025 |
| WR51255 | 01/03/2025 | 07:16 | 112 | North walk | SNOW | Snow piled at side door | M | CLOSED | 01/09/2025 |
| WR51256 | 01/03/2025 | 08:07 | 120 | 110 | HEAT | apt 61 degrees | H | CLOSED | 01/03/2025 |
| WR51257 | 01/03/2025 | 09:05 | 105 | 220 | HEAT | baseboard cold | H | CLOSED | 01/03/2025 |
| WR51258 | 01/03/2025 | 09:36 | 117 | 435 | FAUCET | shower head loose | L | CLOSED | 01/05/2025 |
| WR51259 | 01/03/2025 | 10:08 | 108 | 121 | NURSCL | nurse call light stays on | H | CLOSED | 01/03/2025 |
| WR51260 | 01/03/2025 | 10:41 | 102 | 404 | LEAK | Toilet leaking at base | H | CLOSED | 01/03/2025 |
| WR51261 | 01/03/2025 | 11:16 | 121 | 326 | LEAK | water coming from unit above | H | CLOSED | 01/03/2025 |
| WR51262 | 01/03/2025 | 11:17 | 112 | 204 | FAUCET | Shower head loose | M | CLOSED | 01/03/2025 |
| WR51263 | 01/03/2025 | 11:24 | 115 | 207 | LEAK | WATER COMING FROM UNIT ABOVE | H | CLOSED | 01/03/2025 |
| WR51264 | 01/03/2025 | 11:50 | 121 | 229 | PEND | Pendant lost, reprogram new one | H | CLOSED | 01/03/2025 |
| WR51265 | 01/03/2025 | 12:37 | 110 | 411 | LOCK | rekey unit | M | CLOSED | 01/03/2025 |

… (7,243 more rows in the original file)
