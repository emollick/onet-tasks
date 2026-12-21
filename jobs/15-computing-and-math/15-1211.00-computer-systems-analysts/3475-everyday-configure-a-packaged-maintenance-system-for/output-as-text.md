# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Keystead\_8.2\_Configuration\_Workbook\_Lyngdale.xlsx

[Open the file](output/Keystead_8.2_Configuration_Workbook_Lyngdale.xlsx) · Excel workbook, 29 KB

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
| EDIT | SET-ORG | Organization name | Lyngdale Senior Communities | Text, 40 |
| EDIT | SET-TZ | Time zone | America/Chicago | IANA zone name |
| EDIT | SET-LANG | Languages on the request form | en;es | en, es, fr; separate with ; |
| EDIT | SET-SSO | Single sign-on | SAML | OFF, SAML |
| EDIT | SET-SSODOM | Sign-in domain | lyngdale.org | Domain name |
| EDIT | SET-TERM | Word used for a site | Community | Text, 15 |
| EDIT | SET-PFX | Request number prefix | WR | 2 letters |
| EDIT | SET-NEXT | Next request number | 70001 | 5 to 7 digits |
| KEEP | SET-DEFPRI | Priority when a type has none | P3 | Priority code |
| EDIT | SET-PORTAL | Resident portal | OFF | ON, OFF |
| EDIT | SET-PUBFORM | Request form open without sign-in | OFF | ON, OFF |
| EDIT | SET-REOPEN | Days a requester can reopen a completed request | 14 | 0 to 30 |
| KEEP | SET-PHOTOMB | Largest photo, MB | 10 | 1 to 25 |
| EDIT | SET-HISTMO | Months closed requests stay searchable | 84 | 12 to 84 |

**Sheet: Calendars**

| Action | CalendarCode | Name | Days | Opens | Closes | Locked |
|---|---|---|---|---|---|---|
| KEEP | 24X7 | Around the clock | Mon-Sun | 00:00 | 24:00 | Y |
| EDIT | STAFFED | Maintenance hours | Mon-Fri | 07:30 | 16:00 | N |

**Sheet: Holidays**

| Action | Date | Holiday | CalendarCode |
|---|---|---|---|
| KEEP | 2026-01-01 | New Year's Day | STAFFED |
| KEEP | 2026-01-19 | Martin Luther King Jr. Day | STAFFED |
| OFF | 2026-02-16 | Presidents' Day | STAFFED |
| KEEP | 2026-05-25 | Memorial Day | STAFFED |
| KEEP | 2026-06-19 | Juneteenth | STAFFED |
| EDIT | 2026-07-03 | Independence Day | STAFFED |
| KEEP | 2026-09-07 | Labor Day | STAFFED |
| OFF | 2026-10-12 | Columbus Day | STAFFED |
| OFF | 2026-11-11 | Veterans Day | STAFFED |
| KEEP | 2026-11-26 | Thanksgiving Day | STAFFED |
| KEEP | 2026-12-25 | Christmas Day | STAFFED |
| ADD | 2026-11-27 | Day after Thanksgiving | STAFFED |
| ADD | 2027-01-01 | New Year's Day | STAFFED |
| ADD | 2027-01-18 | Martin Luther King Jr. Day | STAFFED |
| ADD | 2027-05-31 | Memorial Day | STAFFED |
| ADD | 2027-06-18 | Juneteenth | STAFFED |
| ADD | 2027-07-05 | Independence Day | STAFFED |
| ADD | 2027-09-06 | Labor Day | STAFFED |
| ADD | 2027-11-25 | Thanksgiving Day | STAFFED |
| ADD | 2027-11-26 | Day after Thanksgiving | STAFFED |
| ADD | 2027-12-24 | Christmas Day | STAFFED |
| ADD | 2027-12-31 | New Year's Day 2028 | STAFFED |

**Sheet: Teams**

| Action | TeamCode | TeamName | TeamType | LeadTitle | LeadSMS | TeamSMS | TeamEmail |
|---|---|---|---|---|---|---|---|
| OFF | TEAM-A | Sample crew A | CREW | Supervisor | 555-555-0100 | 555-555-0101 | team-a@example.com |
| OFF | TEAM-B | Sample crew B | CREW | Supervisor | 555-555-0102 | 555-555-0103 | team-b@example.com |
| OFF | DISPATCH | Central dispatch | DESK | Dispatcher | 555-555-0104 | 555-555-0105 | dispatch@example.com |
| OFF | ONCALL | On-call | ONCALL | Supervisor | 555-555-0106 | 555-555-0107 | oncall@example.com |
| OFF | CONTRCT | Outside contractor | CONTRACTOR | Contractor | 555-555-0108 | 555-555-0109 | contractor@example.com |
| ADD | CREW-LYN | Lyngdale House crew | CREW | Maintenance Supervisor | 612-555-0110 | 612-555-0150 | maint-lyn@lyngdale.org |
| ADD | CREW-PWD | Powderhorn crew | CREW | Maintenance Supervisor | 612-555-0112 | 612-555-0152 | maint-pwd@lyngdale.org |
| ADD | CREW-RSV | Roselawn crew | CREW | Maintenance Supervisor | 651-555-0115 | 651-555-0155 | maint-rsv@lyngdale.org |
| ADD | CREW-MPW | Maplewood crew | CREW | Maintenance Supervisor | 651-555-0118 | 651-555-0158 | maint-mpw@lyngdale.org |
| ADD | CREW-EAG | Eagan crew | CREW | Maintenance Supervisor | 651-555-0121 | 651-555-0161 | maint-eag@lyngdale.org |
| ADD | CREW-BLM | Normandale crew | CREW | Maintenance Supervisor | 952-555-0122 | 952-555-0162 | maint-blm@lyngdale.org |
| ADD | CREW-EDN | Edina crew | CREW | Maintenance Supervisor | 952-555-0124 | 952-555-0164 | maint-edn@lyngdale.org |
| ADD | CREW-MTK | Glen Lake crew | CREW | Maintenance Supervisor | 952-555-0127 | 952-555-0167 | maint-mtk@lyngdale.org |
| ADD | CREW-PLY | Medicine Lake crew | CREW | Maintenance Supervisor | 763-555-0128 | 763-555-0168 | maint-ply@lyngdale.org |
| ADD | CREW-MGR | Elm Creek crew | CREW | Maintenance Supervisor | 763-555-0130 | 763-555-0170 | maint-mgr@lyngdale.org |
| ADD | CREW-BPK | Brooklyn Park crew | CREW | Maintenance Supervisor | 763-555-0131 | 763-555-0171 | maint-bpk@lyngdale.org |
| ADD | CREW-CHN | Chanhassen crew | CREW | Maintenance Supervisor | 952-555-0133 | 952-555-0173 | maint-chn@lyngdale.org |
| ADD | ONC-EAST | On-call, East | ONCALL | On-call Supervisor | 651-555-0171 | 651-555-0172 | oncall-east@lyngdale.org |
| ADD | ONC-WEST | On-call, West | ONCALL | On-call Supervisor | 612-555-0173 | 612-555-0174 | oncall-west@lyngdale.org |
| ADD | HVAC | HVAC techs | CREW | Regional Facilities Manager | 612-555-0176 | 612-555-0177 | hvac@lyngdale.org |
| ADD | LIFESAFE | Life safety | DESK | Life Safety Coordinator | 612-555-0178 | 612-555-0178 | lifesafety@lyngdale.org |
| ADD | ITDESK | IT Service Desk | DESK | IT Service Desk Lead | 612-555-0180 | 612-555-0181 | servicedesk@lyngdale.org |
| ADD | HALVRSN | Halvorsen Elevator Service | CONTRACTOR | Dispatcher | 763-555-0186 | 763-555-0187 | dispatch@halvorsenelevator.com |
| ADD | TWINPRA | Twin Prairie Pest Control | CONTRACTOR | Office | 651-555-0189 | 651-555-0190 | service@twinprairiepest.com |

**Sheet: Sites**

| Action | SiteCode | SiteName | Address | City | State | ZIP | SiteGroup | CalendarCode | DefaultTeam | CostCenter | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| OFF | SAMPLE1 | Sample Property North | 1 Main St | Anytown | NY | 10001 | NORTH | STAFFED | TEAM-A | 1000 | ACTIVE |
| OFF | SAMPLE2 | Sample Property South | 2 Main St | Anytown | NY | 10001 | SOUTH | STAFFED | TEAM-B | 2000 | ACTIVE |
| ADD | LYN | Lyngdale House | 3115 Pillsbury Ave S | Minneapolis | MN | 55408 | WEST | STAFFED | CREW-LYN | 4101 | ACTIVE |
| ADD | PWD | Powderhorn Commons | 3420 14th Ave S | Minneapolis | MN | 55407 | EAST | STAFFED | CREW-PWD | 4102 | ACTIVE |
| ADD | STA | St. Anthony Gables | 2705 Silver Lane NE | St. Anthony | MN | 55418 | EAST | STAFFED | CREW-RSV | 4104 | ACTIVE |
| ADD | RSV | Roselawn Court | 1890 Hamline Ave N | Roseville | MN | 55113 | EAST | STAFFED | CREW-RSV | 4105 | ACTIVE |
| ADD | WBL | Birch Lake Landing | 4460 Centerville Rd | White Bear Lake | MN | 55110 | EAST | STAFFED | CREW-MPW | 4107 | ACTIVE |
| ADD | MPW | Maplewood Heights | 2255 Hazelwood St | Maplewood | MN | 55109 | EAST | STAFFED | CREW-MPW | 4108 | ACTIVE |
| ADD | EAG | Eagan Crossing | 3675 Pilot Knob Rd | Eagan | MN | 55122 | EAST | STAFFED | CREW-EAG | 4111 | ACTIVE |
| ADD | BLM | Normandale Place | 9240 Normandale Blvd | Bloomington | MN | 55437 | WEST | STAFFED | CREW-BLM | 4112 | ACTIVE |
| ADD | EDN | Edina Grange | 7015 York Ave S | Edina | MN | 55435 | WEST | STAFFED | CREW-EDN | 4114 | ACTIVE |
| ADD | HOP | Hopkins Mill Residence | 612 Mainstreet | Hopkins | MN | 55343 | WEST | STAFFED | CREW-MTK | 4115 | ACTIVE |
| ADD | MTK | Glen Lake Shores | 14510 Excelsior Blvd | Minnetonka | MN | 55345 | WEST | STAFFED | CREW-MTK | 4117 | ACTIVE |
| ADD | PLY | Medicine Lake Commons | 1725 South Shore Dr | Plymouth | MN | 55441 | WEST | STAFFED | CREW-PLY | 4118 | ACTIVE |
| ADD | MGR | Elm Creek | 13300 Elm Creek Blvd N | Maple Grove | MN | 55369 | WEST | STAFFED | CREW-MGR | 4120 | ACTIVE |
| ADD | BPK | Brooklyn Park Village | 8401 Noble Ave N | Brooklyn Park | MN | 55443 | WEST | STAFFED | CREW-BPK | 4121 | ACTIVE |
| ADD | CHN | Chanhassen Meadows | 890 West 78th St | Chanhassen | MN | 55317 | WEST | STAFFED | CREW-CHN | 4123 | PLANNED |

**Sheet: Categories**

| Action | CategoryCode | CategoryName |
|---|---|---|
| KEEP | PLM | Plumbing |
| KEEP | ELE | Electrical |
| KEEP | HVC | Heating and cooling |
| KEEP | APP | Appliances |
| KEEP | CRP | Carpentry and finishes |
| KEEP | LCK | Locks and access |
| KEEP | LSF | Life safety |
| KEEP | ELV | Elevators |
| KEEP | GRD | Grounds |
| OFF | HSK | Housekeeping |
| KEEP | PST | Pest control |
| KEEP | GEN | General |
| ADD | NUR | Nurse call and door alarms |
| ADD | EQP | Care equipment |

**Sheet: RequestTypes**

| Action | TypeCode | TypeName | CategoryCode | DefaultPriority | RequesterVisible | CloseNoteRequired | PhotoRequired | LifeSafety | Locked |
|---|---|---|---|---|---|---|---|---|---|
| EDIT | PLM-LEAK | Leak or flooding | PLM | P1 | Y | N | N | N | N |
| KEEP | PLM-CLOG | Clogged drain or toilet | PLM | P2 | Y | N | N | N | N |
| KEEP | PLM-FIXT | Faucet or fixture repair | PLM | P3 | Y | N | N | N | N |
| KEEP | PLM-HOTW | No hot water | PLM | P2 | Y | N | N | N | N |
| OFF | PLM-GDSP | Garbage disposal | PLM | P4 | Y | N | N | N | N |
| KEEP | ELE-OUTL | Outlet or switch | ELE | P3 | Y | N | N | N | N |
| EDIT | ELE-LITE | Light out | ELE | P3 | Y | N | N | N | N |
| KEEP | ELE-POWR | Power loss | ELE | P1 | Y | N | N | N | N |
| EDIT | ELE-GENR | Generator | ELE | P1 | N | Y | N | Y | N |
| EDIT | HVC-HEAT | No heat | HVC | P2 | Y | N | N | N | N |
| EDIT | HVC-COOL | No cooling | HVC | P2 | Y | N | N | N | N |
| KEEP | HVC-THRM | Thermostat | HVC | P3 | Y | N | N | N | N |
| EDIT | HVC-FILT | Filter change | HVC | P4 | N | N | N | N | N |
| KEEP | HVC-VENT | Ventilation or odor | HVC | P3 | Y | N | N | N | N |
| EDIT | APP-FRDG | Refrigerator | APP | P2 | Y | N | N | N | N |
| EDIT | APP-RNGE | Range or oven | APP | P3 | Y | N | N | N | N |
| OFF | APP-DISH | Dishwasher | APP | P4 | Y | N | Y | N | N |
| EDIT | APP-WASH | Washer or dryer | APP | P3 | Y | N | N | N | N |
| OFF | APP-MICR | Microwave | APP | P4 | Y | N | Y | N | N |
| KEEP | CRP-DOOR | Door or hinge | CRP | P3 | Y | N | N | N | N |
| KEEP | CRP-WIND | Window, blind or screen | CRP | P3 | Y | N | N | N | N |
| EDIT | CRP-CABT | Cabinet or drawer | CRP | P3 | Y | N | N | N | N |
| EDIT | CRP-PANT | Paint or drywall | CRP | P4 | Y | N | N | N | N |
| EDIT | CRP-FLOR | Flooring | CRP | P4 | Y | N | N | N | N |
| EDIT | CRP-FURN | Furniture assembly or move | CRP | P3 | Y | N | N | N | N |
| EDIT | LCK-LOST | Lost key or lockout | LCK | P2 | Y | N | N | N | N |
| EDIT | LCK-RPLC | Lock repair or rekey | LCK | P2 | Y | N | N | N | N |
| KEEP | LCK-CARD | Card or fob | LCK | P3 | Y | N | N | N | N |
| EDIT | LSF-ALRM | Fire alarm trouble | LSF | P1 | N | Y | N | Y | Y |
| EDIT | LSF-EXTG | Fire extinguisher | LSF | P3 | N | Y | N | Y | N |
| EDIT | LSF-SPRK | Sprinkler | LSF | P1 | N | Y | N | Y | N |
| EDIT | LSF-EXIT | Exit or emergency light | LSF | P2 | Y | Y | N | Y | N |
| EDIT | LSF-GRAB | Grab bar or handrail | LSF | P2 | Y | Y | N | Y | N |
| EDIT | ELV-STUC | Elevator entrapment | ELV | P1 | Y | Y | N | Y | Y |
| EDIT | ELV-SERV | Elevator service | ELV | P2 | N | N | N | N | N |
| EDIT | GRD-SNOW | Snow or ice | GRD | P2 | Y | N | N | N | N |
| KEEP | GRD-LAWN | Lawn or landscaping | GRD | P4 | Y | N | N | N | N |
| OFF | GRD-IRRG | Irrigation | GRD | P4 | Y | N | N | N | N |
| OFF | GRD-POOL | Pool or spa | GRD | P3 | Y | N | N | N | N |
| OFF | GRD-PARK | Parking lot or sidewalk | GRD | P4 | Y | N | Y | N | N |
| OFF | HSK-SPIL | Spill cleanup | HSK | P2 | Y | N | N | N | N |
| OFF | HSK-CRPT | Carpet cleaning | HSK | P4 | Y | N | N | N | N |
| OFF | HSK-LAUN | Linen request | HSK | P4 | Y | N | N | N | N |
| EDIT | PST-INSC | Pests | PST | P3 | Y | N | N | N | N |
| OFF | PST-RODT | Rodents | PST | P3 | Y | N | N | N | N |
| EDIT | GEN-MOVE | Apartment turn | GEN | P4 | N | N | N | N | N |
| OFF | GEN-EVNT | Event setup | GEN | P4 | Y | N | N | N | N |
| OFF | GEN-SIGN | Signage | GEN | P4 | Y | N | N | N | N |
| KEEP | GEN-OTHR | Other | GEN | P3 | Y | N | N | N | Y |
| ADD | NUR-CALL | Nurse call or pendant | NUR | P1 | Y | Y | N | Y | N |
| ADD | NUR-DOOR | Memory care door alarm | NUR | P1 | Y | Y | N | Y | N |
| ADD | EQP-LIFT | Patient lift or hospital bed | EQP | P2 | Y | Y | N | N | N |
| ADD | EQP-WHEL | Wheelchair or walker | EQP | P3 | Y | Y | N | N | N |
| ADD | APP-KTCH | Commercial kitchen equipment | APP | P2 | Y | N | N | N | N |
| ADD | CRP-PICT | Hang picture, shelf or mirror | CRP | P3 | Y | N | N | N | N |
| ADD | GEN-TVPH | TV, cable or phone | GEN | P3 | Y | N | N | N | N |

**Sheet: Priorities**

| Action | PriorityCode | PriorityName | Clock | RespondMin | CompleteMin | RequesterCanPick |
|---|---|---|---|---|---|---|
| EDIT | P1 | Emergency | 24X7 | 30 | 240 | N |
| EDIT | P2 | Urgent | 24X7 | 120 | 1440 | N |
| EDIT | P3 | Routine | STAFFED | 510 | 2550 | N |
| EDIT | P4 | Planned | STAFFED | 1530 | 10200 | N |
| OFF | P5 | Scheduled | STAFFED | 2700 | 10800 | N |

**Sheet: Roles**

| Action | RoleCode | RoleName | SeatType | Submit | SeeSiteRequests | Assign | ChangePriority | Close | RunReports | AdminConfig | Locked |
|---|---|---|---|---|---|---|---|---|---|---|---|
| KEEP | ADMIN | Administrator | FULL | Y | Y | Y | Y | Y | Y | Y | Y |
| EDIT | MANAGER | Facilities manager | FULL | Y | Y | Y | Y | Y | Y | N | N |
| EDIT | SUPV | Supervisor | FULL | Y | Y | Y | Y | Y | Y | N | N |
| EDIT | TECH | Technician | FULL | Y | Y | N | N | Y | N | N | N |
| KEEP | CONTR | Contractor | CONTRACTOR | N | N | N | N | Y | N | N | N |
| KEEP | VIEWER | Viewer | VIEWER | Y | Y | N | N | N | Y | N | N |
| EDIT | REQ | Requester | FREE | Y | Y | N | N | N | N | N | N |
| OFF | PORTAL | Resident portal user | FREE | Y | N | N | N | N | N | N | N |

**Sheet: JobTitles**

| Action | JobTitle | RoleCode | Scope |
|---|---|---|---|
| OFF | Sample Manager | MANAGER | ALL |
| OFF | Sample Technician | TECH | OWN |
| ADD | Executive Director | VIEWER | OWN |
| ADD | Director of Nursing | REQ | OWN |
| ADD | Nurse Manager | REQ | OWN |
| ADD | Registered Nurse | REQ | OWN |
| ADD | Licensed Practical Nurse | REQ | OWN |
| ADD | Resident Assistant | REQ | OWN |
| ADD | Medication Aide | REQ | OWN |
| ADD | Memory Care Coordinator | REQ | OWN |
| ADD | Life Enrichment Coordinator | REQ | OWN |
| ADD | Front Desk Associate | REQ | OWN |
| ADD | Culinary Director | REQ | OWN |
| ADD | Cook | REQ | OWN |
| ADD | Dining Server | REQ | OWN |
| ADD | Housekeeping Supervisor | REQ | OWN |
| ADD | Housekeeper | REQ | OWN |
| ADD | Maintenance Supervisor | SUPV | OWN |
| ADD | Maintenance Technician I | TECH | OWN |
| ADD | Maintenance Technician II | TECH | OWN |
| ADD | HVAC Technician | TECH | ALL |
| ADD | Life Safety Coordinator | SUPV | ALL |
| ADD | Regional Facilities Manager | MANAGER | GROUP |
| ADD | Director of Plant Operations | ADMIN | ALL |
| ADD | Vice President, Operations | VIEWER | ALL |
| ADD | Director of Regulatory Compliance | VIEWER | ALL |
| ADD | Controller | VIEWER | ALL |
| ADD | Accounting Specialist | REQ | OWN |
| ADD | Human Resources Generalist | REQ | OWN |
| ADD | Resident Services Coordinator | REQ | OWN |
| ADD | Manager, Business Applications | ADMIN | ALL |
| ADD | Business Systems Analyst | ADMIN | ALL |
| ADD | IT Service Desk Lead | SUPV | ALL |
| ADD | IT Service Desk Analyst | TECH | ALL |

**Sheet: Routing**

| Action | RuleNo | SiteGroup | CategoryCode | TypeCode | Priority | Window | AssignTeam | Note |
|---|---|---|---|---|---|---|---|---|
| EDIT | 10 | EAST |   |   | P1 | AFTER | ONC-EAST | Emergency after hours, East, to on-call |
| EDIT | 20 |   |   | HVC-HEAT |   | ANY | HVAC | No heat to HVAC techs |
| EDIT | 5 |   | ELV |   |   | ANY | HALVRSN | All elevator requests to Halvorsen, any hour |
| EDIT | 40 |   | LSF |   |   | ANY | LIFESAFE | Alarm, sprinkler, extinguisher, exit light to life safety |
| OFF | 90 |   |   |   |   | ANY | DISPATCH | Everything else to central dispatch |
| ADD | 12 | EAST |   |   | P2 | AFTER | ONC-EAST | Urgent after hours, East, to on-call |
| ADD | 14 | WEST |   |   | P1 | AFTER | ONC-WEST | Emergency after hours, West, to on-call |
| ADD | 16 | WEST |   |   | P2 | AFTER | ONC-WEST | Urgent after hours, West, to on-call |
| ADD | 25 |   |   | HVC-COOL |   | ANY | HVAC | No cooling to HVAC techs |
| ADD | 35 |   |   | LSF-GRAB |   | ANY | SITE | Grab bars and handrails stay with the crew |
| ADD | 45 |   |   | ELE-GENR |   | ANY | LIFESAFE | Generator to life safety |
| ADD | 50 |   | NUR |   |   | ANY | ITDESK | Nurse call, pendant, door alarm to IT Service Desk |
| ADD | 60 |   | PST |   |   | ANY | TWINPRA | Pests to Twin Prairie |

… (2 more sheets in the original file: Notifications, FormFields)

## Lyngdale\_Keystead\_Fit-Gap.xlsx

[Open the file](output/Lyngdale_Keystead_Fit-Gap.xlsx) · Excel workbook, 31 KB

**Sheet: Start here**

| Keystead for Lyngdale: fit-gap |   |   |   |
|---|---|---|---|
| Keystead replaces the Work Request Log on Monday, May 4, 2026. This workbook checks it against the 48 requirements approved on March 5. The Requirements sheet takes them one by one. The Old codes sheet shows where each old category went. |   |   |   |
| The short answer |   |   |   |
| How many | Answer | What it means | Which ones |
| 3 | As delivered | Keystead already does it. It only needs our communities, crews and people loaded. | R-40, R-45, R-46 |
| 41 | With setup | Keystead does it once we change its settings. Those changes are in the configuration workbook, ready to load. | All the others |
| 2 | Workaround | Keystead does not do it, but there is a practical way around it. | R-09 No heat by season<br>R-48 Resident signature |
| 2 | Not available | We cannot have it, in full or in part, with the edition we signed for. | R-16 Form in Somali (Spanish is fine)<br>R-47 Phones where there is no signal |
| For Bruce to settle on Thursday |   |   |   |
| Item | Question | Why it matters | Suggestion, and how the workbook stands now |
| 1 | Can the on-call supervisor open requests outside their own communities?<br>(R-24, R-29) | R-24 limits supervisors to the communities their crew covers. Whoever is on call takes Emergency and Urgent requests for all of East or West. They would get the text, but Keystead may not let them open or accept the request. Then every one of those Emergencies would go on to the regional manager at … | Set up as R-24 says for now. Unless Keystead confirms that on-call can open them anyway, give supervisors their whole region: change Maintenance Supervisor from OWN to GROUP on the JobTitles tab. The catch is that supervisors would then see all of East or West all the time. |
| 2 | Who picks up what on-call leaves unfinished?<br>(R-29, R-37) | A request sent to on-call stays with on-call. It will not be on the crew supervisor's 7:00 list, which covers only that crew's requests. | Make it a house rule: each morning the crew supervisor runs the open requests report (RPT-01) for their communities and moves leftover on-call jobs to the right crew. |
| 3 | What goes into the one-time history load?<br>(R-43) | R-43 asks for the 2025 log. The load can only be done once, so January to May 2026 has to go in with it or not at all. Oakdale's 217 closed requests would need Oakdale added as a planned community, which R-01 rules out. | Load 2025 and early 2026 together, from a fresh export after May 4. Leave Oakdale out. The workbook has no row for it. |
| 4 | Do we pay for phones that work without a signal?<br>(R-47) | Offline work needs Mobile Plus, an extra subscription. The guide gives no price. Without it, technicians in boiler rooms and basements update requests when they are back upstairs. | Ask Keystead for a quote, then decide. Nothing in the workbook depends on it, and we can go live without it. |
| 5 | Is a printed Somali guide good enough?<br>(R-16) | Keystead has no Somali and will not let us add it. | Print a one-page guide for each front desk, and have a colleague enter the request where that is easier. |
| 6 | Which regional manager leads the HVAC technicians?<br>(R-36, R-37) | The crew list gives the lead as "Regional Facilities Manager", but there are two. The lead gets the 15-minute texts and the 7:00 list for HVAC. | Name one. The workbook uses the lead number on the crew list, 612-555-0176. Change it on the Teams tab if it is not theirs. |
| Words you will see |   |   |   |
|   | Keystead's word | What it means for us | Example |
|   | Type | What someone picks for "What is the problem?" It replaces the old category code. | Clogged drain or toilet |
|   | Team | Whoever gets the request: a crew, a desk, on-call or a contractor. | Roselawn crew |
|   | Role | What a login lets someone do. Keystead works it out from the job title in HR. | Maintenance Technician II can accept and close work |
|   | Routing rule | A line that sends certain requests somewhere other than the community's crew. | Pests go to Twin Prairie |

**Sheet: Requirements**

| What we asked for, and how Keystead handles it |   |   |   |   |
|---|---|---|---|---|
| All 48 requirements approved on March 5, in order. Filter the Answer column to see one kind at a time. "Where it's set" names the tab and row in Keystead's configuration workbook. |   |   |   |   |
| No. | What we asked for | Answer | How we handle it | Where it's set |
| Communities and crews |   |   |   |   |
| R-01 | Set up every open community under its property code and cost center. Leave out Oakdale Terrace, which we sold. Load Chanhassen Meadows as planned so it is ready for June. | With setup | All 14 open communities are in, under their property codes and cost centers. Chanhassen Meadows is in as Planned. Nobody can enter a request for it until an administrator switches it to Active, by June 15 or sooner if the new crew wants to log work before opening. Oakdale Terrace is left out. | Sites: 15 rows added, 2 samples off |
| R-02 | The system says “community”, not “property”. Where a name is too long to fit, use what people call the place: Glen Lake Shores, Elm Creek. | With setup | "Community" replaces "Property" on every screen, including the request form. Two names were over Keystead's 30-character limit, so they show as Glen Lake Shores and Elm Creek. | Settings: SET-TERM<br>Sites: SiteName for MTK and MGR |
| R-03 | A request goes straight to the crew that looks after that community. Nobody sits in the middle handing work out. | With setup | Each community has its own crew as its default, so requests land there directly. St. Anthony Gables goes to the Roselawn crew, Birch Lake Landing to Maplewood, and Hopkins Mill to Glen Lake. Keystead's central dispatch desk is switched off. | Sites: DefaultTeam<br>Routing: rule 90 off<br>Teams: DISPATCH off |
| What people can ask for |   |   |   |   |
| R-04 | Use the package’s request types wherever one fits. Add our own only where nothing it ships with covers the work. | With setup | We keep 37 of Keystead's types and add 7 of our own: nurse call or pendant, memory care door alarm, patient lift or hospital bed, wheelchair or walker, commercial kitchen equipment, hang picture/shelf/mirror, and TV/cable/phone. Professional allows 10 of our own. | RequestTypes: 7 rows added<br>Categories: NUR and EQP added |
| R-05 | A type stays on the list if we had ten or more of that kind of request in 2025, not counting voids, or if it is in Table B. Anything rarer comes in under Other. | With setup | Under ten in 2025, so these now come in under Other: garbage disposal (6), dishwasher (7), microwave (8), lawn irrigation (3), parking lot or sidewalk (5), signs (7) and hearing loop (5). Keystead's pool or spa type is also off, because the log has no code for it. Elevator entrapment (4), generator … | RequestTypes: PLM-GDSP, APP-DISH, APP-MICR, GRD-IRRG, GRD-PARK, GRD-POOL, GEN-SIGN off |
| R-06 | Housekeeping, linens and event setups are not ours, however many we got. None of those should be on the list. | With setup | Spill cleanup, carpet cleaning, linen request and event setup are switched off, along with the Housekeeping heading. This is despite 34 event setups and 12 housekeeping requests in 2025. | RequestTypes: HSK-SPIL, HSK-CRPT, HSK-LAUN, GEN-EVNT off<br>Categories: HSK off |
| R-07 | Pests are one type, called Pests. The same contractor comes for ants or mice. “Move-in or turnover” should be called Apartment turn. | With setup | Keystead's Insects type is renamed Pests and Rodents is switched off. "Move-in or turnover" is renamed Apartment turn. | RequestTypes: PST-INSC and GEN-MOVE renamed, PST-RODT off |
| R-08 | Every type starts at the priority in Table A. | With setup | All 44 types on the list start at the priority in Table A. The Old codes sheet shows the starting priority for each one. No heat is covered in R-09. | RequestTypes: DefaultPriority |
| R-09 | No heat starts as Emergency from October 1 to April 30 and as Urgent the rest of the year. | Workaround | Keystead allows one starting priority per type, with no seasons. No heat is loaded as Urgent, because we go live on May 4. An administrator changes it to Emergency on October 1 and back to Urgent on May 1, every year. Requests already entered keep the priority they had, so check open No heat … | RequestTypes: HVC-HEAT, DefaultPriority<br>Calendar reminder for an administrator |
| R-10 | Only maintenance opens generator, sprinkler, extinguisher, fire alarm, filter change, elevator service and apartment turn requests. Other staff should not see those seven. | With setup | The seven types are hidden from everyone who signs in as a requester or a viewer. Two things to know. The five IT Service Desk staff and four Business Applications staff can still see them, because their logins need full access. And a front desk that notices, say, a fire alarm fault at night cannot … | RequestTypes: RequesterVisible = N on 7 types |
| R-11 | A closing note is required on everything in Table B and on lifts, beds, wheelchairs and walkers. It is optional on everything else. Photos are always optional. | With setup | A request cannot be closed without a note for the nine Table B types, lifts and beds, and wheelchairs and walkers. Keystead also asked for a note on lost keys and lock repairs, so that is switched off. No type requires a photo now. | RequestTypes: CloseNoteRequired, PhotoRequired |
| The request form |   |   |   |   |
| R-12 | Keep it short: community, type of problem, description, name, phone, apartment or area, a photo if they have one, and the three questions in the next three lines. Take everything else off. Apartment or area and phone are required. | With setup | The form has ten items, in the order you listed them. Apartment or area and phone are now required. The name stays required, as Keystead ships it. Alternate phone, pets, date needed, asset tag, PO number, budget code and Keystead's own "OK to enter" question are off. | FormFields: 7 rows off, FLD-PHONE, FLD-LOC and FLD-PHOTO edited |
| R-13 | Ask whether we may enter the apartment, with three choices: Yes, Call first, Resident must be there. Required. | With setup | Keystead's own question only offers Yes or No and its choices cannot be changed, so we replaced it with ours: "May we enter the apartment?" with Yes, Call first, Resident must be there. It also appears for hallways and grounds. Staff answer Yes there. | FormFields: CUS-01 added, FLD-ENTER off |
| R-14 | Ask “Check with the nurse before entering?”, Yes or No. Required. No reason is asked for or recorded. | With setup | Added as a required Yes or No question. There is no box for a reason. Staff should keep health details out of the Description too, because everyone at the community can read it. | FormFields: CUS-02 added |
| R-15 | Ask “Does the item belong to the resident?”, Yes or No. Optional. | With setup | Added as an optional Yes or No question. | FormFields: CUS-03 added |
| R-16 | The form is available in Spanish and Somali as well as English. | Not available | Spanish: yes, switched on. Somali: no. Keystead has no Somali and customers cannot add a language. Its guide offers no add-on for it. Suggested stand-in: a one-page Somali guide to the ten form items at each front desk, or a colleague enters the request. Our own added and renamed wording shows in … | Settings: SET-LANG = en;es<br>Translation list after the load |
| R-17 | Keep our WR prefix. Start new numbers at 70001 so they never meet a number in the old log. | With setup | Numbers start at WR70001. The 2025 log ended at WR58508, and at last year's pace it will reach about WR61000 by May 4, so the two cannot meet. | Settings: SET-PFX, SET-NEXT |
| R-18 | If the fix did not hold, the person who asked can reopen the request for 14 days. | With setup | Raised from 7 days to 14. The "done" email tells people how to reopen. | Settings: SET-REOPEN |
| Priorities and clocks |   |   |   |   |
| R-19 | Four priorities with the times in Table C. “Respond” means someone has accepted it. | With setup | Keystead's five priorities become our four: Emergency, Urgent, Routine, Planned. One maintenance day is 510 minutes (7:30 to 4:00), so Routine is 510 to respond and 2,550 to finish, and Planned is 1,530 and 10,200. Keystead counts "respond" as someone accepting the request, as we do. | Priorities: P1 to P4 edited, P5 off |
| R-20 | Maintenance hours are Monday to Friday, 7:30 a.m. to 4:00 p.m., in every community. The clock stops on the holidays in Table D. A holiday that falls on a Saturday is taken on the Friday before, and one on a Sunday on the Monday after. | With setup | Maintenance hours are set to Monday to Friday, 7:30 to 4:00. Presidents' Day, Columbus Day and Veterans Day are off and the day after Thanksgiving is added. July 4 falls on a Saturday this year, so the day off is Friday, July 3. The 2027 dates are in as well, because clocks on late-December … | Calendars: STAFFED<br>Holidays: 3 off, 1 edited, 11 added |
| R-21 | Crew supervisors, the life safety coordinator, the IT service desk lead and the regional facilities managers can assign work and change a priority. Technicians accept and close work but do neither. People entering a request cannot choose a priority. | With setup | Set as asked, and requesters no longer see a priority. The Director and Business Applications can also assign and change priorities, because Keystead's administrator role is locked. Keystead decides where a request goes only once, when it is entered. If someone raises a request to Emergency later, … | Roles: TECH edited<br>Priorities: RequesterCanPick = N<br>JobTitles: RoleCode |
| Who can see and do what |   |   |   |   |
| R-22 | Everyone signs in with their Lyngdale login (lyngdale.org). No separate password, and nothing open to the public. | With setup | Everyone signs in with their lyngdale.org login, and the public form is off. Our IT team has to exchange sign-in details with Keystead before the test load. The one exception is Halvorsen and Twin Prairie, who each get a Keystead contractor login because they have no Lyngdale account. | Settings: SET-SSO, SET-SSODOM, SET-PUBFORM |
| R-23 | Every employee can enter a request, and can see the requests at their own community so that the same problem is not entered five times. | With setup | Every job title in the HR extract is listed, so every employee can sign in. They see requests at their own community, except the seven types in R-10. Home office staff have no community, so they choose one on the form and see only what they entered. A new job title in HR must be added to Keystead … | Roles: REQ, SeeSiteRequests = Y<br>JobTitles: 32 rows added |
| R-24 | Crew supervisors and technicians work in the communities their crew covers. HVAC technicians, the life safety coordinator and the IT service desk lead and analysts work across all of them. The two regional facilities managers have East and West. | With setup | Set as asked. Crews that cover two communities see both. East or West is picked on each regional manager's user record after the load. One problem for Bruce: a supervisor on call for East or West may not be able to open requests outside their own crew's communities. See item 1 on the Start here … | JobTitles: Scope<br>User records for the two regional managers |
| R-25 | Executive directors can look at and report on their own community. The Vice President of Operations, the Director of Regulatory Compliance and the Controller can do the same for all communities. None of them assigns or closes work. | With setup | They are set up as viewers: they can look, run reports and enter a request, but cannot assign or close. Keystead hides the seven types in R-10 from viewers, and the guide does not say whether that includes reports. It is on the list of questions for Keystead. | JobTitles: VIEWER, with OWN or ALL |
| R-26 | Supervisors and regional managers can run reports on what they cover. | With setup | Regional managers could already run reports. Supervisors could not, so that is switched on. | Roles: SUPV, RunReports = Y |
| R-27 | Only the Director of Plant Operations and Business Applications (the manager and the analysts) can change the setup. | With setup | Only the Director, the Business Applications manager and the three analysts are administrators. Keystead also let facilities managers change the setup, so that is switched off. | Roles: MANAGER, AdminConfig = N<br>JobTitles: ADMIN on 3 titles |
| R-28 | Residents and families do not sign in. The front desk enters requests for them. | With setup | The resident portal is off. Front desk associates enter requests like any other employee. | Settings: SET-PORTAL = OFF<br>Roles: PORTAL off |
| Where the work goes |   |   |   |   |
| R-29 | Outside maintenance hours, Emergency and Urgent requests go to on-call, East or West. Routine and Planned ones wait for the usual crew. | With setup | Before 7:30, after 4:00, on weekends and on holidays, Emergency and Urgent requests go to on-call East or West, and the rest wait for the usual crew. A request filed under Other starts as Routine, so it waits too. For anything pressing that is not on the list, call. On-call jobs not finished … | Routing: rules 10, 12, 14, 16 |
| R-30 | No heat and no cooling go to the HVAC technicians. Thermostats, filters and ventilation stay with the crew. | With setup | No heat and No cooling go to the HVAC technicians during maintenance hours. Thermostats, filters and ventilation have no rule, so they go to the community's crew. | Routing: rules 20 and 25 |
| R-31 | Generator, fire alarm, extinguisher, sprinkler and exit light requests go to the life safety coordinator. Grab bars and handrails stay with the crew. | With setup | The five types go to the life safety coordinator. A separate rule ahead of that one keeps grab bars and handrails with the crew. | Routing: rules 35, 40 and 45 |
| R-32 | Nurse call, pendant and memory care door alarm requests go to the IT Service Desk. | With setup | Nurse call or pendant and memory care door alarm share one heading, which goes to the IT Service Desk. Both start as Emergency, so after hours they go to on-call maintenance, not IT. | Routing: rule 50 |
| R-33 | Anything with an elevator goes to Halvorsen at any hour. Pests go to Twin Prairie. The on-call rule comes ahead of every other rule in this section except elevators. | With setup | The elevator rule is read first, then on-call, then everything else. Elevators go to Halvorsen at any hour and Pests to Twin Prairie. | Routing: rule 5, then 10 to 16, then 20 to 60 |
| Notices |   |   |   |   |
| R-34 | The person who asked gets an email when the request is received and another when it is done. Nothing in between. | With setup | Two emails only: received and done. The emails for status changes, comments and cancellations are off, so someone whose request is canceled will not be told by Keystead. | Notifications: NTF-01 and NTF-03 edited, NTF-02, 13 and 14 off |
| R-35 | The crew or contractor gets an email for everything assigned to them, and a text as well if it is Emergency or Urgent. | With setup | An email goes to the crew or contractor for every request, and a text as well for Emergency and Urgent. Keystead only texted for its top priority. | Notifications: NTF-04, NTF-05 |
| R-36 | If nobody has accepted an Emergency in 15 minutes, text the supervisor. If nobody has by 30 minutes, text the regional facilities manager. | With setup | Keystead's reminder takes one delay and one person, so we use two notices. The first texts the supervisor at 15 minutes. The second goes out when the 30-minute response time runs out, and texts the regional manager for that community. "Supervisor" means the lead of whoever has the request, so for … | Notifications: NTF-06 and NTF-07<br>Priorities: P1, RespondMin = 30 |
| R-37 | Supervisors get a list of their open and overdue requests by email at 7:00 every morning. | With setup | Moved from 9:00 to 7:00 and sent to supervisors rather than managers. It goes out every day, weekends included, with the list attached. | Notifications: NTF-09 |
| R-38 | No email or text carries a resident’s or employee’s name, the description, the closing note or anything else about a person’s health. Request number, community, apartment or area, type, priority and the link are enough. | With setup | Every message is rewritten to use only the request number, community, apartment or area, type, priority and link. The morning list also names the crew. Texts stay under the 160-character cut-off even with the longest names. "Apartment or area" is typed by hand, so staff should enter only the … | Notifications: MessageText on NTF-01 and NTF-03 to NTF-07 |
| R-39 | Nothing else is sent: no surveys, summaries, tips or product news. | With setup | The weekly summary, satisfaction survey, Keystead tips and late-completion notice are off. Seven notices are left, all asked for in R-34 to R-37. | Notifications: NTF-08, 10, 11, 12 off |
| Records and reports |   |   |   |   |
| R-40 | A monthly report of response and completion times by community and priority. | As delivered | Keystead's response and completion times report does this by community and priority, for any month. Someone runs it each month. It comes to the screen, Excel or PDF. | Report RPT-04 |
| R-41 | A life safety log we can hand to a state surveyor as a PDF, covering everything in Table B, with dates and closing notes. | With setup | Keystead's life safety log prints to PDF with dates and closing notes. It shipped covering only four of Table B's nine types, so we marked the other five: generator, grab bar or handrail, elevator entrapment, nurse call or pendant, memory care door alarm. The life safety coordinator can run it for … | RequestTypes: LifeSafety = Y on 9 types<br>Report RPT-09 |
| R-42 | Keep closed requests searchable for seven years. | With setup | Raised from 60 months to 84, which is the most Keystead allows. | Settings: SET-HISTMO |
| R-43 | Bring the 2025 log in so that a crew can see what has been done in an apartment. We need to know which new type each old code becomes. | With setup | The Old codes sheet shows what each old code becomes. Closed requests can be loaded once, after we go live: 6,891 from 2025, leaving out voids and Oakdale. The 55 that were still open when the log was exported cannot be loaded. Any request still open on May 4, from either year, has to be entered … | Old codes sheet<br>One-time history load, after May 4 |
| R-44 | When an apartment turns over, the supervisor can print everything we have done in it. | With setup | Keystead's location history report prints everything for one apartment, and supervisors can now run reports. Write apartments the way the old log did (308, not "Apt 308") so old and new requests are more likely to come up together. | Report RPT-10<br>Roles: SUPV, RunReports = Y |
| R-45 | The Controller gets a count of requests by cost center. | As delivered | Keystead's requests by cost center report does this. The Controller can run it for all communities, on screen or in Excel. | Report RPT-07 |
| R-46 | We can see how quickly Halvorsen and Twin Prairie respond. | As delivered | Keystead's contractor response report does this. It is only right if Halvorsen and Twin Prairie accept requests in Keystead themselves, so their logins need to be in use from May 4. | Report RPT-08 |
| Out in the buildings |   |   |   |   |
| R-47 | Technicians can open, update and close work on their phones where there is no signal, such as boiler rooms and basements. | Not available | Not in Professional. The phone app needs a connection. Working offline is part of Mobile Plus, which is an extra subscription. Without it, technicians accept the request before going down, then update and close it when they are back in signal. The closing time will be a little late on those. | Nothing to set<br>Mobile Plus (extra subscription) |
| R-48 | The resident can sign on the technician’s phone when work is finished in the apartment. | Workaround | Keystead cannot capture a signature, and its guide lists no subscription that would add it. The resident signs a paper slip and the technician attaches a photo of it to the request. | Nothing to set<br>Paper slip needed |

**Sheet: Old codes**

| What each old category code becomes |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| All 59 codes from the old list, with 2025 counts from the work request log. Counts leave out voids, which are shown separately, and include Oakdale Terrace up to its sale. "Goes to" is for maintenance hours. Outside them, Emergency and Urgent requests go to on-call, except elevators. |   |   |   |   |   |   |   |   |
| Old code | What it covered | 2025 requests | Voids | Becomes this Keystead type | Type code | Starts as | Goes to | Good to know |
| LEAK | Leak, water on floor or ceiling | 412 | 9 | Leak or flooding | PLM-LEAK | Emergency | Community's crew |   |
| TOILET | Toilet stopped up or running | 618 | 14 | Clogged drain or toilet | PLM-CLOG | Urgent | Community's crew | Shares one type with DRAIN. |
| DRAIN | Sink, tub or floor drain slow | 287 | 6 | Clogged drain or toilet | PLM-CLOG | Urgent | Community's crew | Shares one type with TOILET. |
| FAUCET | Faucet, shower head, toilet seat and other fixtures | 334 | 5 | Faucet or fixture repair | PLM-FIXT | Routine | Community's crew |   |
| HOTWTR | No hot water | 86 | 3 | No hot water | PLM-HOTW | Urgent | Community's crew |   |
| DISPOSL | Garbage disposal | 6 | 1 | Other | GEN-OTHR | Routine | Community's crew | Fewer than ten in 2025, so no type of its own (R-05). |
| OUTLET | Outlet or wall switch | 141 | 2 | Outlet or switch | ELE-OUTL | Routine | Community's crew |   |
| LTINT | Light out, apartment or hallway | 874 | 17 | Light out | ELE-LITE | Routine | Community's crew | Shares one type with LTEXT. |
| LTEXT | Light out, exterior or garage | 97 | 2 | Light out | ELE-LITE | Routine | Community's crew | Shares one type with LTINT. |
| POWER | Power out, breaker tripped | 26 | 1 | Power loss | ELE-POWR | Emergency | Community's crew |   |
| GENSET | Generator | 5 | 0 | Generator | ELE-GENR | Emergency | Life safety coordinator | Fewer than ten, but kept because it is in Table B. Only maintenance and other full-access staff see this type (R-10). |
| HEAT | No heat | 308 | 8 | No heat | HVC-HEAT | Urgent (Emergency Oct. 1 to April 30) | HVAC technicians | Changed to Emergency each October 1 and back each May 1 (R-09). |
| AC | No air conditioning | 243 | 6 | No cooling | HVC-COOL | Urgent | HVAC technicians |   |
| TSTAT | Thermostat | 119 | 2 | Thermostat | HVC-THRM | Routine | Community's crew |   |
| FILTER | Filter change, unscheduled | 37 | 0 | Filter change | HVC-FILT | Planned | Community's crew | Only maintenance and other full-access staff see this type (R-10). |
| ODOR | Ventilation, bath fan, odor | 21 | 1 | Ventilation or odor | HVC-VENT | Routine | Community's crew |   |
| FRIDGE | Refrigerator or freezer, apartment | 131 | 2 | Refrigerator | APP-FRDG | Urgent | Community's crew |   |
| STOVE | Stove or oven, apartment | 76 | 1 | Range or oven | APP-RNGE | Routine | Community's crew |   |
| DW | Dishwasher, apartment | 7 | 1 | Other | GEN-OTHR | Routine | Community's crew | Fewer than ten in 2025, so no type of its own (R-05). |
| WSHDRY | Washer or dryer | 162 | 4 | Washer or dryer | APP-WASH | Routine | Community's crew |   |
| MICRO | Microwave | 8 | 3 | Other | GEN-OTHR | Routine | Community's crew | Fewer than ten in 2025, so no type of its own (R-05). 11 were logged, but 3 were voids. |
| DOOR | Door, hinge, closer | 263 | 4 | Door or hinge | CRP-DOOR | Routine | Community's crew |   |
| WINDOW | Window, blind, screen | 188 | 2 | Window, blind or screen | CRP-WIND | Routine | Community's crew |   |
| CABNT | Cabinet or drawer | 63 | 0 | Cabinet or drawer | CRP-CABT | Routine | Community's crew |   |
| PAINT | Paint, drywall, patch | 112 | 1 | Paint or drywall | CRP-PANT | Planned | Community's crew |   |
| FLOOR | Flooring repair: tile, vinyl, loose carpet | 89 | 1 | Flooring | CRP-FLOR | Planned | Community's crew |   |
| ASSMBL | Assemble or move furniture | 122 | 3 | Furniture assembly or move | CRP-FURN | Routine | Community's crew |   |
| KEYS | Lost key or locked out | 154 | 3 | Lost key or lockout | LCK-LOST | Urgent | Community's crew |   |
| LOCK | Lock repair or rekey | 93 | 1 | Lock repair or rekey | LCK-RPLC | Urgent | Community's crew |   |
| FOB | Card or fob | 44 | 1 | Card or fob | LCK-CARD | Routine | Community's crew |   |
| FIREAL | Fire alarm panel trouble | 29 | 1 | Fire alarm trouble | LSF-ALRM | Emergency | Life safety coordinator | Only maintenance and other full-access staff see this type (R-10). |
| EXTING | Fire extinguisher | 7 | 0 | Fire extinguisher | LSF-EXTG | Routine | Life safety coordinator | Fewer than ten, but kept because it is in Table B. Only maintenance and other full-access staff see this type (R-10). |
| SPRNK | Sprinkler head or riser | 6 | 0 | Sprinkler | LSF-SPRK | Emergency | Life safety coordinator | Fewer than ten, but kept because it is in Table B. Only maintenance and other full-access staff see this type (R-10). |
| EXITLT | Exit sign or emergency light | 19 | 0 | Exit or emergency light | LSF-EXIT | Urgent | Life safety coordinator |   |
| GRAB | Grab bar or handrail | 107 | 1 | Grab bar or handrail | LSF-GRAB | Urgent | Community's crew |   |
| ELEVST | Person stuck in elevator | 4 | 0 | Elevator entrapment | ELV-STUC | Emergency | Halvorsen, at any hour | Fewer than ten, but kept because it is in Table B. |
| ELEV | Elevator problem, no one inside | 39 | 1 | Elevator service | ELV-SERV | Urgent | Halvorsen, at any hour | Only maintenance and other full-access staff see this type (R-10). |
| SNOW | Snow or ice | 133 | 2 | Snow or ice | GRD-SNOW | Urgent | Community's crew |   |
| LAWN | Lawn, shrubs, trees | 31 | 0 | Lawn or landscaping | GRD-LAWN | Planned | Community's crew |   |
| IRRIG | Sprinkler system, lawn | 3 | 0 | Other | GEN-OTHR | Routine | Community's crew | Fewer than ten in 2025, so no type of its own (R-05). |
| PARKLT | Parking lot or sidewalk | 5 | 0 | Other | GEN-OTHR | Routine | Community's crew | Fewer than ten in 2025, so no type of its own (R-05). |
| HSKP | Housekeeping | 12 | 2 | None: off the list |   |   |   | Not ours (R-06). Call Housekeeping. For the history load only: "needs linens" goes under HSK-LAUN and "carpet stain" under HSK-CRPT, both switched off. |
| EVENT | Table and chair setup | 34 | 2 | None: off the list |   |   |   | Not ours (R-06). Life Enrichment has done these since October 2025. For the history load only: use GEN-EVNT, which is switched off. |
| PEST | Bugs, mice, anything alive | 117 | 2 | Pests | PST-INSC | Routine | Twin Prairie | Renamed from "Insects". Covers rodents too (R-07). |
| TURN | Apartment turn after move-out | 342 | 5 | Apartment turn | GEN-MOVE | Planned | Community's crew | Renamed from "Move-in or turnover". Only maintenance and other full-access staff see this type (R-10). |
| SIGN | Signs and door name plates | 7 | 0 | Other | GEN-OTHR | Routine | Community's crew | Fewer than ten in 2025, so no type of its own (R-05). |
| NURSCL | Nurse call, pull cord or station | 208 | 3 | Nurse call or pendant | NUR-CALL | Emergency | IT Service Desk | One of the 7 types we added. Shares it with PEND. |
| PEND | Pendant not working | 134 | 4 | Nurse call or pendant | NUR-CALL | Emergency | IT Service Desk | One of the 7 types we added. Shares it with NURSCL. |
| WANDER | Memory care door alarm | 32 | 1 | Memory care door alarm | NUR-DOOR | Emergency | IT Service Desk | One of the 7 types we added. |
| LIFTBD | Patient lift or hospital bed | 88 | 1 | Patient lift or hospital bed | EQP-LIFT | Urgent | Community's crew | One of the 7 types we added. |
| WHLCHR | Wheelchair or walker | 58 | 0 | Wheelchair or walker | EQP-WHEL | Routine | Community's crew | One of the 7 types we added. |
| TVCBL | TV, cable or phone hookup | 146 | 2 | TV, cable or phone | GEN-TVPH | Routine | Community's crew | One of the 7 types we added. The crew keeps this work, not IT. |
| PICTR | Hang pictures, shelves, mirrors | 206 | 2 | Hang picture, shelf or mirror | CRP-PICT | Routine | Community's crew | One of the 7 types we added. |
| KITCH | Commercial kitchen equipment | 98 | 1 | Commercial kitchen equipment | APP-KTCH | Urgent | Community's crew | One of the 7 types we added. |
| HEARLP | Hearing loop, chapel or theater | 5 | 0 | Other | GEN-OTHR | Routine | Community's crew | Fewer than ten in 2025, so no type of its own (R-05). |
| MISC | Anything else | 167 | 5 | Other | GEN-OTHR | Routine | Community's crew | Also takes everything too rare for its own type. |
| PAGER | Staff pagers | 0 | 0 | None: code retired |   |   |   | Retired in 2021. Not used in 2025. |

… (3 more rows in the original file)

**Sheet: Limits and follow-up**

| Edition limits and follow-up |   |   |   |   |
|---|---|---|---|---|
| For Business Applications. What we use of the Professional edition, what to ask Keystead, and the steps the configuration workbook cannot do. |   |   |   |   |
| Inside the Professional limits |   |   |   |   |
| Item | We use | Limit | Left | Note |
| Full seats (administrators, managers, supervisors, technicians) | 71 | 75 | 4 | Includes 3 for Chanhassen. The HR extract lists filled positions only, so hiring into vacant maintenance jobs uses these up. |
| Viewer seats | 18 | 25 | 7 | 15 executive directors (one is Chanhassen's), the Vice President, Regulatory Compliance and the Controller. |
| Contractor logins | 2 | 5 | 3 | Halvorsen and Twin Prairie. |
| Communities, active and planned | 15 | 25 | 10 | 14 open and Chanhassen. |
| Teams | 19 | 30 | 11 | 12 crews, HVAC, 2 desks, 2 on-call, 2 contractors. |
| Request types switched on | 44 | 50 | 6 |   |
| Request types of our own | 7 | 10 | 3 |   |
| Categories of our own | 2 | 3 | 1 |   |
| Routing rules switched on | 12 | 25 | 13 |   |
| Form fields of our own | 3 | 8 | 5 |   |
| Photo storage | About 70 GB a year at most | 250 GB |   | Worst case: one 10 MB photo on every request, at 2025 volume. Real use should be far lower. |
| Not in Professional: Mobile Plus, Inventory, Preventive Maintenance Planner, Voice Dispatch. Only Mobile Plus affects these requirements (R-47). The preventive maintenance work planned for later this year may need the Planner, so it is worth asking for both prices together. |   |   |   |   |
| Questions for Keystead |   |   |   |   |
| Question | About | Why we ask |   |   |
| Can someone on an on-call team open and accept a request assigned to that team when its community is outside their scope? | R-24, R-29 | Decides item 1 on the Start here sheet. Try it on the test site with a supervisor from one community and a request at another. |   |   |
| Are types with RequesterVisible = N also left out of reports that a VIEWER runs? | R-25, R-41 | If so, executive directors and Regulatory Compliance would not see generators, sprinklers, extinguishers or fire alarms in the life safety log. The life safety coordinator could still run it for them. |   |   |
| Which mobile number does a text to the MANAGER role use? | R-36 | The workbook has no place for it. We expect it comes from the user record. |   |   |
| Where does the 7:00 list go for a team whose lead has no user record? | R-37 | The on-call lead rotates and the contractors' leads are outside Lyngdale, so there is no single email on record. |   |   |
| What does Mobile Plus cost, and can we buy it for technicians only? | R-47 | For Bruce's decision. |   |   |
| Steps outside the configuration workbook |   |   |   |   |
| Step | When | Detail |   |   |
| Exchange sign-in details (SAML metadata) with Keystead | Before the test load | Needs our IT team. The guide says it has to be done before Keystead loads the test site (R-22). |   |   |
| Finish the two regional managers' user records | After each load | Pick EAST or WEST for each, and check the mobile number (R-24, R-36). |   |   |
| Try the rules on the test site | Before live | One request each way: day and night, East and West, elevator, No heat, grab bar, generator, nurse call, Pests. Leave one Emergency unaccepted for 30 minutes to see both texts. |   |   |
| Send Keystead a Spanish translation list | After the load | Our 7 added types, Pests, Apartment turn, "Community", "Apartment or area" and the 3 questions show in English until then (R-16). |   |   |
| Enter open requests and load the history | From May 4 | The loader takes one file, up to 25,000 rows, entered in the last 24 months. Each row needs a Keystead type code (Old codes sheet) and a property code in place of the old site number (R-43). |   |   |
| Switch Chanhassen Meadows to Active | By June 15 | Sites tab, Status (R-01). |   |   |
| Change No heat to Emergency, then back to Urgent | October 1 and May 1, every year | RequestTypes tab, HVC-HEAT, DefaultPriority: P1 for winter, P2 for summer (R-09). |   |   |
