# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Missing\_loads\_evidence\_workbook.xlsx

[Open the file](output/Missing_loads_evidence_workbook.xlsx) · Excel workbook, 44 KB

**Sheet: Read me**

| Missing loads: the workbook behind the report |   |
|---|---|
| Records cover | February 1 to 8:00 a.m. Eastern, Tuesday March 17, 2026, as exported. Nothing after that is in here. |
| Open first | “Two live loads”. Both were booked on Monday March 16 by the same people who took the Groveport and Charlotte loads. |
| Sheet | What it holds |
| Two live loads | SR26-10987 (gone) and SR26-11007 (not yet collected), with what to ask and who to tell. |
| What they did | Everything looked at, each with one of Sergio’s six labels, where it was seen and why it got that label. |
| Timeline | Every step in Eastern time, with the file and record it came from. The number in the last column matches “What they did”. |
| One crew or two | The six bookings side by side. |
| Register entries | Four finished entries in the register’s own ten columns. No customer or carrier is named in those columns. Grey columns to the right are for Sergio and do not go in. |
| Register edits | Five changes to entries already there. |
| Checks run | Each check, how to repeat it, and what it hit, missed and wrongly flagged on all the data in hand. |
| Parkland’s points | Where the records agree with PMI-2026-031 and where they do not. |
| Addresses and numbers | For the police, Parkland and Reggie. |
| Times | Waybridge, Microsoft and computer logs are in UTC. Phone records are in the phone box’s own clock. Everything is turned into Eastern here. |
| Two slow clocks | The phone boxes at Mahoning Creek and Perkiomen Trail did not move to daylight time on March 8 and run one hour slow. Shown by 10 Saucon Ridge calls to those two sites since then: each is stamped 59 to 60 minutes before the time logged in Waybridge. The hosted sites are right. Uncorrected, the … |
| “First crew” | Whoever did Kistler Valley, Mahoning Creek, Lockatong and Perkiomen Trail. |
| “Stony Run crew” | Whoever did Stony Run. Probably other people; see “One crew or two”. |
| Public sources | Cited from memory. There was no internet access while this was written, so titles, dates and ATT&amp;CK numbers need a look before anything is filed, and someone should search for public accounts of R-075 and R-076 before they are called new. |
| Who may see this | It names carriers, people and phone numbers, and draws on phone records of carriers who are not part of the three claims. Only columns A to J of “Register entries” are fit to pass on. |

**Sheet: Two live loads**

| Two loads booked Monday March 16 by the same people |   |   |
|---|---|---|
| Taken from the records up to 8:00 a.m. on March 17. Neither carrier appears to know. |   |   |
|   | SR26-10987 | SR26-11007 |
| Booked in the name of | Lockatong Freight Lines | Perkiomen Trail Express |
| Goods and value | Power tools, \$228,600 (Dunmore Tool) | Footwear, \$264,800 (Calloway Shoe) |
| From and to | Nestle Way Bldg C, Breinigsville, to CenterPoint Bldg 11, Joliet IL | LVIP VII Bldg 4, Bethlehem, to Southbridge St DC, Auburn MA |
| Where it stands | Collected Mon Mar 16, 4:32 p.m., seal 6385788. Treat as stolen. Not yet confirmed by the carrier or police. | Booked, not collected. Pickup Wed Mar 18, 3:00 p.m. |
| Truck, driver, cell given | 741, “Eric Salas”, 973-555-0122 | 88, “Dan Kowal”, 862-555-0191 |
| Seen before from this carrier? | No. Neither truck, driver nor cell appears on any other load since Feb 1. | No. Neither truck, driver nor cell appears on any other load since Feb 1. |
| Booked from | 198.51.100.207. The carrier’s own addresses are 192.0.2.41 and 192.0.2.203. | 203.0.113.201. The carrier’s own addresses are 192.0.2.77 and 192.0.2.204. |
| Passwords taken over | Waybridge Mar 10, 10:22 p.m.; phone system 10:44 p.m. | Waybridge Mar 11, 11:08 p.m.; phone system 11:21 p.m. |
| Phone trick | Mon Mar 16, 9:36 to 9:57 a.m., to 201-555-0158. Call-back taken there at 9:49. | Mon Mar 16, 2:18 to 2:38 p.m., to 732-555-0112. Call-back taken there at 2:33. |
| Tracking feed | FD-3170, added an hour after the booking | FD-3171, added an hour after the booking |
| What the map shows | A copy of Kistler Valley load SR26-10785 of March 1, shifted by about 100 feet a point. All 142 positions so far match. Expect “arrived” at Joliet about 5:53 p.m. Eastern on Mar 17. | Nothing yet. The thieves hold a copy of Kistler Valley load SR26-10809 of March 3, same dock and same destination. |
| Ask the carrier | Did you book this? Is truck 741 yours? Who is Eric Salas? | Did you book this? Is truck 88 yours? Who is Dan Kowal? |
| How to reach them | From a cell phone, to the owner. Not from 610-555-0140 or 0141, and not by e-mail. | The same. |
| Then | Police report today. Give Elizabeth NJ police the truck, seal and driver cell: the Groveport trailer was found empty there 8 hours after pickup. | Hold at the dock. Speak to police before cancelling in Waybridge, because whoever holds the login will see it. |

**Sheet: What they did**

| Everything looked at, with Sergio’s label |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Labels as defined on the front page of the register. Filter on column B to see only what is new. Item numbers match the timeline. |   |   |   |   |   |   |   |   |   |
| No. | Label | Register | Whose | Step | What was done or seen | Where (carrier) | Where seen (file and record) | Why this label | How sure |
| 1 | GAP | Widen R-015 | First crew | Got in | E-mail from “wexcombe-onboarding.example”, a made-up domain using the name of a real Saucon Ridge customer, about a lapsed setup packet. | Kistler Valley | RE\_Setup\_packet\_2026\_renewal.eml, headers and body | R-015 covers one-letter swaps. This adds a word instead, and an edit-distance check does not flag it. Adding a word to a brand name is long documented, so it is not new. | Certain for Kistler Valley. Nothing held for the others. |
| 2 | GAP | R-077 (new line) | First crew | Got in | Dispatcher is sent a code and told to type it into Microsoft’s own sign-in page. That signs the thieves in. No fake page, no password stolen. | Kistler Valley, Mahoning Creek | m365\_signins\_3\_tenants.csv lines 494-497 and 1645-1647 | Public since 2021 and missing from the register. R-003, the nearest, looks for a new app in the account; there is none here. | Certain. The sign-in log says “deviceCode” and the outside address appears 25 seconds later both times. |
| 3 | GAP | R-078 (new line) | First crew | Stayed in | Registered their own computer in the carrier’s Microsoft account, so later sign-ins look like a company machine. | Kistler Valley, Mahoning Creek | m365\_audit\_3\_tenants.csv lines 210-212 and 736-738 | Public since 2022 and missing. R-025 covers an added phone or app, not an added computer. | Certain. No record shows either computer being removed. |
| 4 | KNOWN | R-042 | First crew | Looked round | Read dispatch mail: 25 times at one carrier, 33 at the other, including the “Rate cons” folder. | Kistler Valley, Mahoning Creek | m365\_audit\_3\_tenants.csv, MailItemsAccessed from 198.51.100.23 and 192.0.2.144 | As written. The listed check, search terms, could not be tested: the export holds no search events. | Certain. |
| 5 | KNOWN | R-043 | First crew | Moved on | Used the mailbox to reset the Waybridge and phone-system passwords at night, and permanently deleted the e-mails. | Kistler Valley, Mahoning Creek, Lockatong, Perkiomen Trail | waybridge\_audit\_2026-02-01\_2026-03-17.csv events 88128730, 88146332, 88153433, 88154648; voice\_export\_6\_sites.xlsx, Config changes rows 44, 149, 195, 202; m365\_audit\_3\_tenants.csv lines 234-235, 765-766 | As written, including the voice portal. The check (reset mail hard-deleted within minutes) hits all four e-mails at the two carriers whose mail logs are held. | Certain for the resets. The mailbox step is inferred at Lockatong and Perkiomen Trail. |
| 6 | KNOWN | R-023 | First crew | Stayed in | Mail rule named “.” sends anything mentioning Waybridge, the voice portal or a confirmed booking to RSS Subscriptions, marked read. | Kistler Valley, Mahoning Creek | m365\_audit\_3\_tenants.csv lines 236 and 767 | As written. Same wording at both carriers. | Certain. |
| 7 | KNOWN | R-047 | First crew | Hid | Came in through addresses in the carrier’s own area: Allentown for Kutztown, Hazleton for Tamaqua. | Kistler Valley, Mahoning Creek | m365\_signins\_3\_tenants.csv, 198.51.100.23 and 192.0.2.144 | As written. | Fairly sure. The log gives the place but not the kind of connection. |
| 8 | NEW PROCEDURE | R-076 (new line) | First crew | Prepared | Copied out the position history of real trips, to play back later. Four on Feb 11, three more on Mar 4. | Kistler Valley | waybridge\_audit\_2026-02-01\_2026-03-17.csv events 88129930, 88129935, 88129939, 88129947, 88148391, 88148392, 88148398 | First half of the replay, item 15. | Certain. Three of the seven have been used so far. |
| 9 | KNOWN | R-059 (edit check) | First crew | Booked | Booked freight as the carrier. | Kistler Valley (twice), Mahoning Creek, Lockatong, Perkiomen Trail | waybridge\_audit\_2026-02-01\_2026-03-17.csv events 88131339, 88134272, 88152577, 88157883, 88158394 | As written. Half of its check, the call-back, is what item 10 defeats. The other half, truck and driver not on the roster, still works. | Certain. |
| 10 | NEW PROCEDURE | R-075 (new line) | First crew | Beat the call-back | Forwarded only Saucon Ridge’s two call-back numbers to an outside phone, for 18 to 24 minutes, then removed the forward. Everyone else rang through. | Kistler Valley (twice), Mahoning Creek, Lockatong, Perkiomen Trail | voice\_export\_6\_sites.xlsx, Config changes rows 60-61, 75-76, 185-186, 216-217, 221-222; CDR rows 1660, 3905, 4500, 4548 | Nearest is R-064, forward-all left on for days. Its Friday 5 p.m. report lists what is on at that moment: none of the five was. Its other sign, silence, never came: 12 other outside calls reached the carriers while the forwards were on. | Certain it happened. Fairly sure it is new. |
| 11 | NEW PROCEDURE | R-075 (same line) | First crew | Beat the call-back | Timed it from Waybridge’s own status page, which says when a call-back is due and when it has cleared. Reloaded 25 to 31 times during each call-back, about once a minute. | Kistler Valley (twice), Mahoning Creek, Lockatong, Perkiomen Trail | waybridge\_audit\_2026-02-01\_2026-03-17.csv, LOAD.VIEW tab=status for the five loads | How item 10 is timed, so one entry. Nobody else reloaded more than 4 times in 38 other call-backs. | Certain. |
| 12 | KNOWN | R-027 (edit check) | First crew | Stayed in | Added a tracking feed. Its key goes on working after every password change. | Kistler Valley, Mahoning Creek, Lockatong, Perkiomen Trail | waybridge\_audit\_2026-02-01\_2026-03-17.csv events 88134451, 88152825, 88158148, 88158707 | As written. FD-2208 became FD-3163 on March 3, so anyone searching for the old number will think it has gone. | Certain. No deletion of any of the four is recorded. Reggie should check Settings, Feeds. |
| 13 | KNOWN | R-027 | First crew | Stayed in | Used that key on its own, with no login, to copy three more Kistler Valley trips 13 days after the password change. | Kistler Valley | waybridge\_audit\_2026-02-01\_2026-03-17.csv events 88148391, 88148392, 88148398, from 203.0.113.87 | As written: “it outlives the password reset”. | Certain. |
| 14 | KNOWN | R-059 | First crew | Moved the freight | Put their own truck, driver and cell on the load when it was booked. | Kistler Valley, Mahoning Creek, Lockatong, Perkiomen Trail | waybridge\_audit\_2026-02-01\_2026-03-17.csv events 88134466, 88152840, 88158172, 88158716 | As written. Not R-061, which is a change after the rate con to a driver already named. | Certain. |
| 15 | NEW PROCEDURE | R-076 (new line) | First crew | Beat the tracking | Played a real earlier trip back as live tracking. First time an exact copy. Since March, shifted by about 100 feet a point and missing its first two or three positions. | Kistler Valley, Mahoning Creek, Lockatong | waybridge\_tracking\_pings.csv: SR26-10633 from SR26-10473; SR26-10905 from SR26-10525; SR26-10987 from SR26-10785 | Nearest is R-069, faked phone position. Its check looks for a phone flag, straight lines, constant speed and no stops. There is no phone, and a real trip has bends, speeds and stops. | Certain it happened. Fairly sure it is new. |
| 16 | KNOWN | R-074 | Stony Run crew | Whole method | Rate con link installs a remote tool; load booked from the carrier’s own computer; tracking dropped after pickup. | Stony Run | edr\_events\_3\_carriers.csv lines 1801-1803, 2156; waybridge\_audit\_2026-02-01\_2026-03-17.csv event 88141158 | As written, step for step. | Certain. |
| 17 | KNOWN | R-028 | Stony Run crew | Stayed in | ScreenConnect set to start with Windows, reporting to relay.ratecon-docs.example. | Stony Run | edr\_events\_3\_carriers.csv line 1803 | As written. Its check hits here and correctly passes Kistler Valley. | Certain. |
| 18 | KNOWN | R-034 | Stony Run crew | Took passwords | Dumped saved browser passwords, then opened the owner’s mailbox with them 13 minutes later. | Stony Run | edr\_events\_3\_carriers.csv line 1832; m365\_signins\_3\_tenants.csv line 1149 | As written. | Certain for the dump. Fairly sure it supplied the mailbox password. |
| 19 | VARIANT | R-023 (edit) | Stony Run crew | Hid | Mail rule named “sr” deletes everything from Saucon Ridge. | Stony Run | m365\_audit\_3\_tenants.csv line 615 | Two-letter name, and deletes without marking read. The check still catches it. | Certain. No record shows it being removed. |
| 20 | KNOWN | R-004 | Nobody in particular | Background | Password guessing from 203.0.113.50 and 198.51.100.240 at all three carriers since February 1. | Kistler Valley, Stony Run, Mahoning Creek | m365\_signins\_3\_tenants.csv: 225 failures from the first, 56 from the second | As written. Goes on before, during and after all three thefts. | Certain. At Kistler Valley and Mahoning Creek it never got in. |
| 21 | NOT HOSTILE |   | Ordinary | Remote support | ScreenConnect on all five Kistler Valley computers. | Kistler Valley | edr\_events\_3\_carriers.csv, 183 connections, all to support.millrace-it.com (198.51.100.90) | It is Millrace, Kistler Valley’s own computer company. Already there on February 1, nine days before the break-in. | Certain. |
| 22 | NOT HOSTILE |   | Ordinary | Phones | Forward-all most weekdays around noon for about an hour. | Swatara | voice\_export\_6\_sites.xlsx, Config changes, ext 21 to 717-555-0166 | Lunch cover, set from the office every time. It did take one Saucon Ridge call-back, for SR26-10833 on March 4, which delivered. | Certain. |
| 23 | NOT HOSTILE |   | Ordinary | Phones | Forward-all 6:40 to 9:25 a.m. on two Mondays; and one outside caller forwarded to the same number March 4 to 6. | Lockatong | voice\_export\_6\_sites.xlsx, Config changes rows 95-96, 135-136, 166, 169 | Set from the carrier’s own addresses, to its own usual number. Not a Saucon Ridge number. | Fairly sure. One question to Lockatong settles it. |
| 24 | NOT HOSTILE |   | Ordinary | Phones | Forward-all from 6:12 a.m. to 6:40 p.m. on Monday February 23. | Kistler Valley | voice\_export\_6\_sites.xlsx, Config changes rows 94, 103 | Set from extension 101 at an address the carrier has used since February 2. Every caller went to it, not just Saucon Ridge. | Fairly sure. Ruben will know. |
| 25 | NOT HOSTILE |   | Ordinary | Phones | Forward for named callers to an inside extension. | Perkiomen Trail, Stony Run, Mahoning Creek | voice\_export\_6\_sites.xlsx, Config changes rows 14, 35, 85, 132 | Rings a desk in the same office. Perkiomen Trail’s was for Saucon Ridge’s own number, so it looks alarming until you see where it goes. | Certain. |
| 26 | NOT HOSTILE |   | Ordinary | Tracking | Two loads whose positions copy an earlier trip exactly: QA-0031 and QA-0032. | Hokendauqua QA | waybridge\_audit\_2026-02-01\_2026-03-17.csv, rchavez, March 3 and 4 | Release 8.4 test loads. The product note says they play back a stored trip. | Certain. |
| 27 | NOT HOSTILE |   | Ordinary | Tracking | Three pairs of loads with identical positions: 10563/10567, 10711/10713, 10849/10851. | Lockatong, Tohickon, Mahoning Creek | waybridge\_tracking\_pings.csv; waybridge\_loads\_saucon\_ridge.xlsx, Notes | Two loads on one truck, sharing a feed. Noted as partials. | Certain. |
| 28 | NOT HOSTILE |   | Ordinary | Tracking | Positions doubled inside SR26-10917, 10927, 10929 and 10933. | Four carriers | waybridge\_tracking\_pings.csv | Re-sent after an outage; both copies are kept. | Certain. |
| 29 | NOT HOSTILE |   | Ordinary | Tracking | Eight other feeds added since February 1. | Eight carriers | waybridge\_audit\_2026-02-01\_2026-03-17.csv, FEED.ADD | Each added from the carrier’s own address and never used on a load in hand. | Fairly sure. |
| 30 | NOT HOSTILE |   | Ordinary | Tracking | Every feed number changed at 2:00 a.m. on March 3. | All | waybridge\_audit\_2026-02-01\_2026-03-17.csv, FEED.MIGRATED | Release 8.4 renumbering. | Certain. |
| 31 | NOT HOSTILE |   | Ordinary | Microsoft | A sign-in code used by the HR account on February 6. | Mahoning Creek | m365\_signins\_3\_tenants.csv, 2026-02-06T15:20:12Z | A Teams desk phone being set up, from the office. | Certain. |
| 32 | NOT HOSTILE |   | Ordinary | Microsoft | Two new computers registered: KV-LT07 and MC-YARD2. Two mail rules named “Newsletters”. | Kistler Valley, Mahoning Creek | m365\_audit\_3\_tenants.csv | All done from the office, with the companies’ own naming. | Certain. |
| 33 | NOT HOSTILE |   | Ordinary | Waybridge | Fifteen other Waybridge password resets. | Nine carriers | waybridge\_audit\_2026-02-01\_2026-03-17.csv, PASSWORD.RESET.DONE | Each from an address that carrier uses all the time. | Certain. |
| 34 | NOT HOSTILE |   | Ordinary | Waybridge | SR26-11001, over-the-counter drugs, \$261,000, booked in Stony Run’s name on Monday. Pickup 4:20 p.m. today. | Stony Run | waybridge\_audit\_2026-02-01\_2026-03-17.csv; voice\_export\_6\_sites.xlsx, CDR | No forward, the call-back was answered at extension 101, usual feed, four status views, and the infected computer has been off since Feb 26. But truck 13 is new to us, and a Teresa Delgado also drives for Kistler Valley with a different cell. One call to Gloria is worth making. | Fairly sure. |
| 35 | OPEN |   | To settle | Got in | How they got into Lockatong and Perkiomen Trail. | Lockatong, Perkiomen Trail | No Microsoft logs held | Settled by: Microsoft sign-in and audit logs from both, March 1 on. Expect a “deviceCode” sign-in shortly before the resets. |   |
| 36 | OPEN |   | To settle | Got in | How the code reached Mahoning Creek on March 2. | Mahoning Creek | m365\_signins\_3\_tenants.csv lines 1645-1646 | Settled by: mail to dispatch between 8:30 and 9:15 a.m. that day, from Microsoft’s message trace. |   |
| 37 | OPEN |   | To settle | Who | Whether the Stony Run crew is the same people using a second method. | Stony Run | See “One crew or two” | Settled by: the owners of the five phone numbers and the six driver cells, by subpoena; or a Stony Run trip turning up as a replay. |   |
| 38 | OPEN |   | To settle | Who | 201-555-0158, where Lockatong’s forward went, rang Stony Run for 25 seconds on February 27. | Stony Run | voice\_export\_6\_sites.xlsx, CDR, SYRC, 2026-02-27 10:42:54 | One call, two days after the theft was reported. Could be a stray number: most numbers in the file appear once or twice. Settled by: who held it that day, and what extension 101 remembers. |   |
| 39 | OPEN |   | To settle | Freight | Where truck 741 and the Joliet load really are. | Lockatong | Not in any record | Settled by: the carrier, the police, or an empty dock in Joliet this evening. |   |
| 40 | OPEN |   | To settle | Waybridge | Feed number FD-3169 has no “added” record. FD-2202, 2205, 2211 and 2214 are missing from the renumbering list. | Unknown | waybridge\_audit\_2026-02-01\_2026-03-17.csv | Settled by: Reggie looking up who owns FD-3169 and whether the other four were deleted. If FD-3169 was added by someone new, there may be a fifth carrier. |   |
| 41 | OPEN |   | To settle | Waybridge and phones | Staff at all four carriers kept logging in after the thieves reset their passwords, with no second reset in the log. | Kistler Valley, Mahoning Creek, Lockatong, Perkiomen Trail | waybridge\_audit\_2026-02-01\_2026-03-17.csv, LOGIN; voice\_export\_6\_sites.xlsx, Admin portal | Settled by: Reggie, on whether old sessions or a second login survive a reset. It explains why nobody noticed. |   |
| 42 | OPEN |   | To settle | Computers | Whether anything was ever on Mahoning Creek’s computers. | Mahoning Creek | edr\_events\_3\_carriers.csv: three of eight machines, from March 12 only | Nothing found needs it: the thieves were in the mailbox and Waybridge from outside. Settled by: looking at the other five. |   |

**Sheet: Timeline**

| Timeline, Eastern time |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Every row is one record. Phone-record times at Mahoning Creek and Perkiomen Trail after March 8 have had one hour added. The last two rows have not happened yet. |   |   |   |   |   |   |   |   |   |   |
| No. | Eastern time | UTC | Who | Carrier | Load | What happened | File | Record | Clock in the record | Item |
| 1 | 2026-02-10 09:30 | 2026-02-10T14:30:00Z | First crew | Kistler Valley Transport |   | First e-mail in the name of Wexcombe Consumer Brands, a real Saucon Ridge customer: are you at your desk? | RE\_Setup\_packet\_2026\_renewal.eml | quoted message, time as shown | as shown in the e-mail | 1 |
| 2 | 2026-02-10 10:33 | 2026-02-10T15:33:00Z | Carrier | Kistler Valley Transport |   | Dispatch replies: send it over. | RE\_Setup\_packet\_2026\_renewal.eml | quoted message, time as shown | as shown in the e-mail | 1 |
| 3 | 2026-02-10 10:41 | 2026-02-10T15:41:33Z | First crew | Kistler Valley Transport |   | Sign-in code e-mailed with a link to the genuine Microsoft page. | RE\_Setup\_packet\_2026\_renewal.eml | Date header | as shown in the e-mail | 2 |
| 4 | 2026-02-10 10:49 | 2026-02-10T15:49:39Z | Carrier | Kistler Valley Transport |   | Code entered and approved from the office. | m365\_signins\_3\_tenants.csv | line 495 | 2026-02-10T15:49:39Z | 2 |
| 5 | 2026-02-10 10:50 | 2026-02-10T15:50:04Z | First crew | Kistler Valley Transport |   | Same account used from an outside address 25 seconds later. | m365\_signins\_3\_tenants.csv | line 497 | 2026-02-10T15:50:04Z | 2 |
| 6 | 2026-02-10 10:52 | 2026-02-10T15:52:12Z | First crew | Kistler Valley Transport |   | Thieves’ computer DESKTOP-7KQ2MVA registered in the company’s Microsoft account. | m365\_audit\_3\_tenants.csv | line 212 | 2026-02-10T15:52:12Z | 3 |
| 7 | 2026-02-10 11:02 | 2026-02-10T16:02:12Z | First crew | Kistler Valley Transport |   | Dispatch mail read for the first time (243 items). Read 25 times by Feb 18. | m365\_audit\_3\_tenants.csv | line 214 | 2026-02-10T16:02:12Z | 4 |
| 8 | 2026-02-10 21:16 | 2026-02-11T02:16:02Z | First crew | Kistler Valley Transport |   | Waybridge reset e-mail permanently deleted. | m365\_audit\_3\_tenants.csv | line 234 | 2026-02-11T02:16:02Z | 5 |
| 9 | 2026-02-10 21:16 | 2026-02-11T02:16:11Z | First crew | Kistler Valley Transport |   | Waybridge password reset by e-mail link. | waybridge\_audit\_2026-02-01\_2026-03-17.csv | event 88128730 | 2026-02-11T02:16:11Z | 5 |
| 10 | 2026-02-10 21:31 | 2026-02-11T02:31:05Z | First crew | Kistler Valley Transport |   | Phone-system administrator password reset by e-mail. | voice\_export\_6\_sites.xlsx | sheet Config changes, row 44 | 2026-02-10 21:31:05 (site clock) | 5 |
| 11 | 2026-02-10 21:32 | 2026-02-11T02:32:00Z | First crew | Kistler Valley Transport |   | Phone-system reset e-mail permanently deleted. | m365\_audit\_3\_tenants.csv | line 235 | 2026-02-11T02:32:00Z | 5 |
| 12 | 2026-02-10 21:40 | 2026-02-11T02:40:12Z | First crew | Kistler Valley Transport |   | Mail rule named “.” hides Waybridge, phone-system and booking mail in RSS Subscriptions. | m365\_audit\_3\_tenants.csv | line 236 | 2026-02-11T02:40:12Z | 6 |
| 13 | 2026-02-11 20:36 | 2026-02-12T01:36:40Z | First crew | Kistler Valley Transport | SR26-10435 | Position history of a real trip copied out: Bethlehem to Liverpool NY. | waybridge\_audit\_2026-02-01\_2026-03-17.csv | event 88129930 | 2026-02-12T01:36:40Z | 8 |
| 14 | 2026-02-11 20:39 | 2026-02-12T01:39:53Z | First crew | Kistler Valley Transport | SR26-10473 | Position history of a real trip copied out: Breinigsville to Groveport OH. | waybridge\_audit\_2026-02-01\_2026-03-17.csv | event 88129935 | 2026-02-12T01:39:53Z | 8 |
| 15 | 2026-02-11 20:41 | 2026-02-12T01:41:48Z | First crew | Kistler Valley Transport | SR26-10483 | Position history of a real trip copied out: Breinigsville to Ashland VA. | waybridge\_audit\_2026-02-01\_2026-03-17.csv | event 88129939 | 2026-02-12T01:41:48Z | 8 |
| 16 | 2026-02-11 20:43 | 2026-02-12T01:43:22Z | First crew | Kistler Valley Transport | SR26-10525 | Position history of a real trip copied out: Breinigsville to Charlotte NC. | waybridge\_audit\_2026-02-01\_2026-03-17.csv | event 88129947 | 2026-02-12T01:43:22Z | 8 |
| 17 | 2026-02-13 09:32 | 2026-02-13T14:32:17Z | First crew | Kistler Valley Transport | SR26-10593 | FAILED TRY. Appliances, \$187,500, booked in Kistler Valley’s name. | waybridge\_audit\_2026-02-01\_2026-03-17.csv | event 88131339 | 2026-02-13T14:32:17Z | 9 |
| 18 | 2026-02-13 09:40 | 2026-02-13T14:40:05Z | Saucon Ridge | Kistler Valley Transport | SR26-10593 | Waybridge asks for a call-back. | waybridge\_audit\_2026-02-01\_2026-03-17.csv | event 88131376 | 2026-02-13T14:40:05Z | 10 |
| 19 | 2026-02-13 09:46 | 2026-02-13T14:46:10Z | First crew | Kistler Valley Transport | SR26-10593 | Forward added for callers 610-555-0140 and 0141 only, to 973-555-0146. | voice\_export\_6\_sites.xlsx | sheet Config changes, row 60 | 2026-02-13 09:46:10 (site clock) | 10 |
| 20 | 2026-02-13 09:58 | 2026-02-13T14:58:21Z | Saucon Ridge | Kistler Valley Transport | SR26-10593 | Tuan calls from 484-555-0177, which is not on the forward. Kistler Valley’s extension 101 answers and denies the booking. | voice\_export\_6\_sites.xlsx | sheet CDR, row 1335 | 2026-02-13 09:58:21 (site clock) | 10 |
| 21 | 2026-02-13 10:02 | 2026-02-13T15:02:48Z | Saucon Ridge | Kistler Valley Transport | SR26-10593 | Call-back marked failed; booking released at 10:04. | waybridge\_audit\_2026-02-01\_2026-03-17.csv | event 88131558 | 2026-02-13T15:02:48Z | 10 |
| 22 | 2026-02-13 10:09 | 2026-02-13T15:09:44Z | First crew | Kistler Valley Transport | SR26-10593 | Forward deleted after 23 min 34 s. | voice\_export\_6\_sites.xlsx | sheet Config changes, row 61 | 2026-02-13 10:09:44 (site clock) | 10 |
| 23 | 2026-02-17 10:05 | 2026-02-17T15:05:12Z | First crew | Kistler Valley Transport | SR26-10633 | Groveport load booked in Kistler Valley’s name. | waybridge\_audit\_2026-02-01\_2026-03-17.csv | event 88134272 | 2026-02-17T15:05:12Z | 9 |
| 24 | 2026-02-17 10:12 | 2026-02-17T15:12:03Z | Saucon Ridge | Kistler Valley Transport | SR26-10633 | Waybridge asks for a call-back. The thieves reload the status page 26 times before it clears. | waybridge\_audit\_2026-02-01\_2026-03-17.csv | event 88134281 | 2026-02-17T15:12:03Z | 11 |
| 25 | 2026-02-17 10:17 | 2026-02-17T15:17:21Z | First crew | Kistler Valley Transport | SR26-10633 | Forward added for the same two callers, to 973-555-0146. | voice\_export\_6\_sites.xlsx | sheet Config changes, row 75 | 2026-02-17 10:17:21 (site clock) | 10 |
| 26 | 2026-02-17 10:29 | 2026-02-17T15:29:11Z | Saucon Ridge | Kistler Valley Transport | SR26-10633 | Tuan’s call-back is forwarded and answered outside (164 s). | voice\_export\_6\_sites.xlsx | sheet CDR, row 1660 | 2026-02-17 10:29:11 (site clock) | 10 |
| 27 | 2026-02-17 10:30 | 2026-02-17T15:30:02Z | Carrier | Kistler Valley Transport |   | Another caller, 51 seconds later, rings in the office as normal. | voice\_export\_6\_sites.xlsx | sheet CDR, row 1661 | 2026-02-17 10:30:02 (site clock) | 10 |
| 28 | 2026-02-17 10:33 | 2026-02-17T15:33:40Z | Saucon Ridge | Kistler Valley Transport | SR26-10633 | Call-back marked passed. | waybridge\_audit\_2026-02-01\_2026-03-17.csv | event 88134424 | 2026-02-17T15:33:40Z | 10 |
| 29 | 2026-02-17 10:34 | 2026-02-17T15:34:52Z | First crew | Kistler Valley Transport | SR26-10633 | Forward deleted, 72 seconds later (17 min 31 s in all). | voice\_export\_6\_sites.xlsx | sheet Config changes, row 76 | 2026-02-17 10:34:52 (site clock) | 10 |
| 30 | 2026-02-17 10:52 | 2026-02-17T15:52:19Z | First crew | Kistler Valley Transport | SR26-10633 | Tracking feed FD-2208 “ELD backup” added. | waybridge\_audit\_2026-02-01\_2026-03-17.csv | event 88134451 | 2026-02-17T15:52:19Z | 12 |
| 31 | 2026-02-17 10:56 | 2026-02-17T15:56:19Z | First crew | Kistler Valley Transport | SR26-10633 | Truck 219, “Mike Tarrant”, put on the load with the new feed. | waybridge\_audit\_2026-02-01\_2026-03-17.csv | event 88134466 | 2026-02-17T15:56:19Z | 14 |
| 32 | 2026-02-17 15:46 | 2026-02-17T20:46:11Z | Other | Kistler Valley Transport | SR26-10633 | Collected at Breinigsville. | waybridge\_audit\_2026-02-01\_2026-03-17.csv | event 88134834 | 2026-02-17T20:46:11Z | 14 |
| 33 | 2026-02-17 15:48 | 2026-02-17T20:48:54Z | First crew | Kistler Valley Transport | SR26-10633 | Map starts replaying load SR26-10473 of Feb 5, position for position (86 of 86). | waybridge\_tracking\_pings.csv | SR26-10633, first position | 2026-02-17T20:48:54Z (device\_utc) | 15 |
| 34 | 2026-02-17 23:50 | 2026-02-18T04:50:00Z | Other |   | SR26-10633 | Trailer found open and empty in Elizabeth NJ. The map has it at 40.009, -81.722, in eastern Ohio. | Call\_notes\_missing\_loads.docx | Elizabeth, NJ police, Feb 20 | as told, Eastern | 15 |
| 35 | 2026-02-18 01:23 | 2026-02-18T06:23:45Z | Other | Kistler Valley Transport | SR26-10633 | Waybridge marks the load arrived at Groveport from the false positions. | waybridge\_audit\_2026-02-01\_2026-03-17.csv | event 88135307 | 2026-02-18T06:23:45Z | 15 |
| 36 | 2026-02-18 10:42 | 2026-02-18T15:42:10Z | Saucon Ridge | Kistler Valley Transport | SR26-10633 | Reported not received. | waybridge\_audit\_2026-02-01\_2026-03-17.csv | event 88135671 | 2026-02-18T15:42:10Z | 15 |
| 37 | 2026-02-19 09:24 | 2026-02-19T14:24:40Z | Carrier | Kistler Valley Transport |   | Kistler Valley changes its Waybridge password. The thieves’ feed stays. | waybridge\_audit\_2026-02-01\_2026-03-17.csv | event 88136510 | 2026-02-19T14:24:40Z | 12 |
| 38 | 2026-02-19 09:31 | 2026-02-19T14:31:08Z | Carrier | Kistler Valley Transport |   | Kistler Valley changes the dispatch Microsoft password. | m365\_audit\_3\_tenants.csv | line 477 | 2026-02-19T14:31:08Z | 2 |
| 39 | 2026-02-19 09:35 | 2026-02-19T14:35:08Z | First crew | Kistler Valley Transport |   | Thieves’ mail session refused, the first of five refusals. Mail access is over. | m365\_signins\_3\_tenants.csv | line 1027 | 2026-02-19T14:35:08Z | 2 |
| 40 | 2026-02-20 13:27 | 2026-02-20T18:27:42Z | Stony Run crew | Stony Run Carriers |   | RateCon\_Viewer\_SR26.msi saved from ratecon-docs.example. | edr\_events\_3\_carriers.csv | line 1801 | 2026-02-20T18:27:42Z | 16 |
| 41 | 2026-02-20 13:28 | 2026-02-20T18:28:34Z | Stony Run crew | Stony Run Carriers |   | ScreenConnect installed as a service, reporting to relay.ratecon-docs.example. | edr\_events\_3\_carriers.csv | line 1803 | 2026-02-20T18:28:34Z | 17 |
| 42 | 2026-02-20 21:58 | 2026-02-21T02:58:40Z | Stony Run crew | Stony Run Carriers |   | Saved browser passwords dumped. | edr\_events\_3\_carriers.csv | line 1832 | 2026-02-21T02:58:40Z | 18 |
| 43 | 2026-02-20 22:12 | 2026-02-21T03:12:08Z | Stony Run crew | Stony Run Carriers |   | Owner’s mailbox opened from Ashburn VA. Again Feb 21 and Feb 23, evening. | m365\_signins\_3\_tenants.csv | line 1149 | 2026-02-21T03:12:08Z | 18 |
| 44 | 2026-02-24 18:02 | 2026-02-24T23:02:15Z | Stony Run crew | Stony Run Carriers |   | Live remote session starts; this is the mouse Gloria saw. | edr\_events\_3\_carriers.csv | line 2156 | 2026-02-24T23:02:15Z | 16 |
| 45 | 2026-02-24 18:12 | 2026-02-24T23:12:44Z | Stony Run crew | Stony Run Carriers | SR26-10729 | Leetsdale load booked from Stony Run’s own address. \$88,900, so no call-back. | waybridge\_audit\_2026-02-01\_2026-03-17.csv | event 88141158 | 2026-02-24T23:12:44Z | 16 |
| 46 | 2026-02-24 18:31 | 2026-02-24T23:31:02Z | Stony Run crew | Stony Run Carriers | SR26-10729 | Truck 16, “Alan Voss”, on Stony Run’s usual feed. | waybridge\_audit\_2026-02-01\_2026-03-17.csv | event 88141183 | 2026-02-24T23:31:02Z | 16 |
| 47 | 2026-02-24 18:36 | 2026-02-24T23:36:20Z | Stony Run crew | Stony Run Carriers |   | Mail rule “sr” deletes everything from Saucon Ridge. | m365\_audit\_3\_tenants.csv | line 615 | 2026-02-24T23:36:20Z | 19 |
| 48 | 2026-02-25 08:16 | 2026-02-25T13:16:49Z | Other | Stony Run Carriers | SR26-10729 | Collected at Fogelsville. | waybridge\_audit\_2026-02-01\_2026-03-17.csv | event 88141412 | 2026-02-25T13:16:49Z | 16 |
| 49 | 2026-02-25 08:54 | 2026-02-25T13:54:20Z | Stony Run crew | Stony Run Carriers | SR26-10729 | Fourth and last position. Tracking goes silent. | waybridge\_tracking\_pings.csv | SR26-10729, last of 4 positions | 2026-02-25T13:54:20Z (device\_utc) | 16 |
| 50 | 2026-02-25 16:08 | 2026-02-25T21:08:30Z | Saucon Ridge | Stony Run Carriers | SR26-10729 | Reported not received. | waybridge\_audit\_2026-02-01\_2026-03-17.csv | event 88142181 | 2026-02-25T21:08:30Z | 16 |
| 51 | 2026-02-26 09:55 | 2026-02-26T14:55:00Z | Other | Stony Run Carriers |   | Parkland takes STR-DISP01 off the network. | edr\_events\_3\_carriers.csv | line 2345 | 2026-02-26T14:55:00Z | 16 |
| 52 | 2026-03-02 09:13 | 2026-03-02T14:13:10Z | Carrier | Mahoning Creek Trucking |   | Sign-in code entered and approved from the office. | m365\_signins\_3\_tenants.csv | line 1646 | 2026-03-02T14:13:10Z | 2 |
| 53 | 2026-03-02 09:13 | 2026-03-02T14:13:35Z | First crew | Mahoning Creek Trucking |   | Same account used from an outside address 25 seconds later. | m365\_signins\_3\_tenants.csv | line 1647 | 2026-03-02T14:13:35Z | 2 |
| 54 | 2026-03-02 09:15 | 2026-03-02T14:15:43Z | First crew | Mahoning Creek Trucking |   | Thieves’ computer DESKTOP-Q9D4TLE registered. | m365\_audit\_3\_tenants.csv | line 738 | 2026-03-02T14:15:43Z | 3 |
| 55 | 2026-03-02 09:22 | 2026-03-02T14:22:46Z | First crew | Mahoning Creek Trucking |   | Dispatch mail read for the first time (381 items). Read 33 times by Mar 12. | m365\_audit\_3\_tenants.csv | line 739 | 2026-03-02T14:22:46Z | 4 |
| 56 | 2026-03-02 20:42 | 2026-03-03T01:42:11Z | First crew | Mahoning Creek Trucking |   | Waybridge password reset by e-mail link. | waybridge\_audit\_2026-02-01\_2026-03-17.csv | event 88146332 | 2026-03-03T01:42:11Z | 5 |
| 57 | 2026-03-02 20:42 | 2026-03-03T01:42:30Z | First crew | Mahoning Creek Trucking |   | Waybridge reset e-mail permanently deleted. | m365\_audit\_3\_tenants.csv | line 765 | 2026-03-03T01:42:30Z | 5 |

… (47 more rows in the original file)

**Sheet: One crew or two**

| Six bookings side by side |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| The link between the carriers is the stolen trips: positions copied from Kistler Valley’s account were played back under Mahoning Creek’s and Lockatong’s names. Perkiomen Trail is tied in by method only so far. Nothing ties in Stony Run. 203.0.113.50 is not a link: it guessed passwords at all three … |   |   |   |   |   |   |
|   | Kistler Valley, Feb 13 | Kistler Valley, Feb 17 | Mahoning Creek, Mar 10 | Lockatong, Mar 16 | Perkiomen Trail, Mar 16 | Stony Run, Feb 24 |
| Load | SR26-10593 | SR26-10633 | SR26-10905 | SR26-10987 | SR26-11007 | SR26-10729 |
| Outcome | Failed | Stolen, \$146,200 | Stolen, \$312,400 | Treat as stolen, \$228,600 | Due Mar 18, \$264,800 | Stolen, \$88,900 |
| How they got in | Sign-in code | Sign-in code | Sign-in code | Not known | Not known | ScreenConnect installer |
| Booked from | Outside address | Outside address | Outside address | Outside address | Outside address | Carrier’s own computer |
| Portal and phone passwords reset at night | Yes | Yes | Yes | Yes | Yes | No |
| Mail rule | “.” to RSS folder | “.” to RSS folder | “.” to RSS folder | No log held | No log held | “sr”, deletes |
| Call-back | Forward on, missed | Forwarded | Forwarded | Forwarded | Forwarded | None due (under \$100,000) |
| Status page reloads during call-back | 26 | 26 | 25 | 26 | 31 | None |
| New tracking feed after booking | No (released first) | Yes | Yes | Yes | Yes | No |
| Tracking | None | Replay of Kistler Valley trip | Replay of Kistler Valley trip | Replay of Kistler Valley trip | Not started; a matching trip is held | Four positions, then silence |
| Same dock and destination as a copied trip | No | Yes | Yes | Yes | Yes | No |
| Verdict | First crew | First crew | First crew | First crew | First crew | Probably others |

**Sheet: Register entries**

| ID | Added | Phase | Short name | How it is done | ATT&amp;CK | Where seen | Source | What catches it | Last reviewed | Label | How sure | What we would expect to see if wrong | For Sergio |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R-075 | 2026-03 | Cargo | Call-back forwarded for one caller, for minutes | NEW PROCEDURE. Intruder holds the carrier’s portal and phone-system logins. After booking, they watch the portal’s status page until a call-back is due, then add a selective forward (5 to 8 min later) that sends only the broker’s call-back numbers to an outside phone. An accomplice confirms the … | no clean match; nearest T1656 | 4 carriers, 5 uses | Our cases | Phone configuration log, not the Friday report. Filter on Selective call forward, Add. Flag any whose destination is outside the site and whose caller list holds a broker’s call-back number. Run on six phone sites, 1 Feb to 17 Mar 2026, two of them quiet: 5 hits, 0 misses, 0 false alarms. Leave out … | 2026-03 | NEW PROCEDURE | Certain it was done. Fairly sure it is new: not in this register, and no public account known. No search could be run today. | A public write-up of caller-specific forwarding in freight or bank call-backs. Or call-backs to these carriers answered outside with no rule in the log. | Will stop working as written if they add the broker’s other numbers or switch to forwarding everyone; the check on outside destinations still holds. Telephone-fraud groups have long used plain call forwarding, so search there first. |
| R-076 | 2026-03 | Cargo | Real past trip replayed as live tracking | NEW PROCEDURE. Intruder exports position history of a carrier’s genuine trips, then books a load from the same dock to the same destination. They add an API feed and post the old positions with new times, so the map shows true roads, speeds and stops and raises its own arrival. The truck goes … | no clean match; nearest T1565.002. Taking the history: T1213 | 3 carriers, 3 loads | Our cases | Compare each new track with every earlier track on file, across all carriers. Flag when 90% of positions lie within 300 ft of one earlier trip. Skip loads starting QA- and two loads on one truck. Run on 193 tracks: 3 hits, 0 misses, 0 false alarms after those skips (5 before). Highest ordinary … | 2026-03 | NEW PROCEDURE | Certain it was done. Fairly sure it is new, on the same terms. | A public write-up of replayed ELD or GPS history in cargo theft. Or a truck that did run the earlier route to the same 100 feet, which no ordinary pair of trips in 193 comes near. | The position log only starts February 1. A replay of an older trip would not be caught until older history is loaded. The Auburn load has not started tracking, so it is not counted. |
| R-077 | 2026-03 | Access | Sign-in code sent by e-mail (device code) | GAP. Victim is sent a short code and asked to enter it on Microsoft’s genuine device sign-in page, often while the sender waits. Approving it signs in the intruder’s device, second factor included. No fake page and no password taken. Nearest relative: R-003, rogue app consent. Certain. Wrong if the … | T1566.002, T1528 | 2 carriers | Public: Secureworks, June 2021; Microsoft Threat Intelligence, 13 Feb 2025. Our cases | Entra sign-in log: authenticationProtocol = deviceCode, status 0, then the same user from a different address within 10 min. Run on three tenants, one of them quiet: 2 hits, 0 misses, 0 false alarms. Without the second step, 1 false alarm (a desk phone being set up). Not tested where we hold no … | 2026-03 | GAP | Certain. | The outside sign-ins 25 seconds after each code turning out to be staff on another connection. | Conditional access was “notApplied” on all 2,554 sign-ins in hand. |
| R-078 | 2026-03 | Persist | Intruder’s PC registered in the tenant | GAP. With the sign-in from R-077 the intruder registers their own Windows machine in Entra. Later sign-ins carry a company device ID. Nearest relative: R-025, extra MFA method. Certain. Wrong if the machine is in the owner’s stock list. | T1098.005 | 2 carriers | Public: Microsoft, 26 Jan 2022 and 13 Feb 2025 (updated the next day). Our cases | Entra audit log: Register device from an address the tenant does not normally use, within an hour of a device code sign-in. Run on three tenants: 2 hits, 0 misses, 0 false alarms; two ordinary registrations from the office were passed.<br>R-025’s check, new security info, catches 0 of 2.<br>A … | 2026-03 | GAP | Certain. | Either machine turning up in the carrier’s own stock list. | DESKTOP-7KQ2MVA and DESKTOP-Q9D4TLE. Names kept out of the entry. |

**Sheet: Register edits**

| Changes to entries already in the register |   |   |   |   |
|---|---|---|---|---|
| IDs R-030 and R-054 are retired and have not been reused. New lines run on from R-074. |   |   |   |   |
| Entry | Column | Now | Change to | Label, reason and test |
| R-015 | How it is done; What catches it | One-letter variant of a broker domain used for setup packets. / Edit-distance check on sender domains | One-letter variant of a broker or shipper domain, or the real name with a word added (name-onboarding), used for setup packets. / Edit-distance check on sender domains; and any sender domain that contains a customer’s name but is not that customer’s domain | GAP. Documented in public (Kintis and others, ACM CCS, 2017, on “combosquatting”). One e-mail in hand, 1 hit; the present check gives 0. Widened rather than given its own line, because the procedure is the same. If Sergio prefers a separate line, the wording stands. |
| R-023 | How it is done | Rule name is a dot or one letter. | Rule name is a dot or one or two letters. Some delete one sender’s mail outright. | VARIANT. Five new rules in three tenants: 3 hits, 0 misses, 0 false alarms (two “Newsletters” rules passed). |
| R-027 | What catches it | List keys created between first bad login and reset; revoke them all | List keys created between first bad login and reset; follow any renumbering (FEED.MIGRATED) before deciding a key has gone; revoke them all. Also alert when a feed key exports history. | KNOWN. The check found both keys at the two carriers that have reset. One had changed number. It also exported three trips by itself; no other key did. |
| R-059 | What catches it | Call-back to number on file; driver and truck not on carrier roster | Driver and truck not on carrier roster; call-back to number on file only if R-075 has been ruled out, and repeated an hour later | KNOWN. Call-back passed 4 of the 5 bookings made this way. A truck and driver not seen before from that carrier caught all 5 assigned loads (the fifth being Stony Run), and from Feb 13 also flagged 25 ordinary loads out of 130. Good reason for a question, not for a refusal. |
| R-064 and R-069 | What catches it | (as written) | Add at the end: does not catch R-075 / does not catch R-076 | Cross-references only. |

**Sheet: Checks run**

| Every check, and what it caught |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Run on everything in hand, including carriers with no loss. “Miss” means a known case the check did not flag. Lockatong and Perkiomen Trail have no Microsoft or computer logs, so those checks could not be run there. |   |   |   |   |   |   |   |   |
| Kind | Entry | Check | How to repeat it | Run on | Hits | Misses | False alarms | Notes |
| New | R-075 | Caller-specific forward to an outside number, with a broker’s number in the list | voice\_export\_6\_sites.xlsx, Config changes: Object = Selective call forward, Action = Add; keep rows where New value does not go to “ext” and contains 610-555-0140 or 0141 | 6 phone sites; 9 selective forwards. Quiet: Swatara, Stony Run | 5 | 0 | 0 | Without the caller-list test: 1 false alarm, Lockatong’s own rule of March 4. |
| New | R-075 | Status page reloaded 10 or more times during a call-back | waybridge\_audit\_2026-02-01\_2026-03-17.csv: count LOAD.VIEW with tab=status from the booking carrier between VERIFY.REQUESTED and VERIFY.CLEARED or FAILED for the same load | 43 call-backs, 12 carriers | 5 | 0 | 0 | Thieves 25 to 31. Everyone else 0 to 4. The gap is wide, so the cut-off is not critical. |
| New | R-076 | 90% of positions within 300 ft of one earlier trip | waybridge\_tracking\_pings.csv: for each load, nearest distance from each position to each earlier track, all carriers | 193 tracks with an earlier one to compare | 3 | 0 | 5 | The 5: QA-0031 and 0032, and three part-loads. All drop out by load prefix or by same truck and same pickup time. Ordinary maximum 50.5%. |
| New | R-076 | Exact copies only | As above, but identical latitude and longitude | 193 tracks | 1 | 2 | 5 | Too easy to dodge, and they already have. |
| New | R-076 | Feed added after booking and used on it | waybridge\_audit\_2026-02-01\_2026-03-17.csv: FEED.ADD, then DRIVER.ASSIGNED naming that feed, same carrier, within a few minutes | 12 feeds added, 10 carriers | 4 | 0 | 0 | The best early warning: it shows before pickup. |
| New | R-076 | First position more than 10 miles from the dock within 5 minutes of pickup | waybridge\_tracking\_pings.csv against PICKUP.CONFIRMED | 192 loads | 2 | 1 | 0 | Catches the two trimmed copies, not the exact one. The furthest for any other load is 6.7 miles. |
| New | R-076 | Every position arrives within 2 seconds | waybridge\_tracking\_pings.csv: received\_utc minus device\_utc | 194 tracks | 3 | 0 | 2 | False alarms are the two QA loads. Ordinary tracks have a middle value of 9 to 23 seconds. |
| New | R-076 | Positions without an odometer reading | waybridge\_tracking\_pings.csv: odo\_mi empty | 194 tracks | 3 | 0 | 67 | No use. A third of ordinary feeds leave it out. |
| New | R-077 | Device code sign-in, then a new address within 10 minutes | m365\_signins\_3\_tenants.csv | 3 tenants, 2,554 sign-ins. Quiet: Stony Run | 2 | 0 | 0 | First step alone: 1 false alarm, a desk phone. |
| New | R-078 | Computer registered from an unusual address | m365\_audit\_3\_tenants.csv: Register device | 3 tenants, 4 registrations | 2 | 0 | 0 |   |
| Existing | R-064 | Friday 5 p.m. forwarding report | Worked out from the Config changes: which forwards to outside numbers were on at 17:00 on each Friday, Feb 6 to Mar 13 | 6 sites, 6 Fridays | 0 | 5 | 0 | The report would have listed no outside forwards on any of the six Fridays. |
| Existing | R-069 | Mock-location flag; straight lines; constant speed; no stops | waybridge\_tracking\_pings.csv | The 3 replays | 0 | 3 | 0 | 10, 8 and 50 positions at 0 mph. Speeds vary as on any real trip. No flag field in the feed. |
| Existing | R-059 | Truck and driver not seen before from this carrier | waybridge\_audit\_2026-02-01\_2026-03-17.csv: DRIVER.ASSIGNED, first appearance of truck and driver, counted from Feb 13 to let the list build | 135 assignments | 5 | 0 | 25 | About six questions a week, falling as the list fills. Five were thefts or attempts, Stony Run included. |
| Existing | R-027 | Keys created between first bad login and reset | waybridge\_audit\_2026-02-01\_2026-03-17.csv: FEED.ADD | The 2 carriers that have reset | 2 | 0 | 0 | FD-2208, now FD-3163, and FD-3166. |
| Existing | R-028 | Remote tool whose relay is not the customer’s IT supplier | edr\_events\_3\_carriers.csv: ScreenConnect command line, h= | 10 computers, 3 carriers | 1 | 0 | 0 | Passes Millrace at Kistler Valley. Blocking by publisher would have cut Millrace off. |
| Existing | R-023 | Short-named rule that deletes, or moves and marks read | m365\_audit\_3\_tenants.csv: New-InboxRule | 3 tenants, 5 rules | 3 | 0 | 0 |   |
| Existing | R-043 | Reset mail hard-deleted within minutes | m365\_audit\_3\_tenants.csv: HardDelete | 3 tenants, 4 deletions | 4 | 0 | 0 |   |
| Existing | R-003 | New service principal with mail scopes | m365\_audit\_3\_tenants.csv | 3 tenants | 0 | 2 | 0 | None recorded. Not the same trick. |
| Existing | R-025 | Security info registered within 24 h of risky sign-in | m365\_audit\_3\_tenants.csv | 3 tenants | 0 | 2 | 0 | A computer was added, not a phone or app. |
| Existing | R-015 | Edit distance on sender domains | One e-mail | 1 e-mail | 0 | 1 | 0 | “wexcombe-onboarding” adds 11 characters to the brand name. |

**Sheet: Parkland’s points**

| PMI-2026-031 against the records |   |   |
|---|---|---|
| Parkland’s work on the Stony Run computer is sound and was relied on here. |   |   |
| What the summary says | Finding | What the records show |
| One crew did all three thefts. | Not supported. | Kistler Valley and Mahoning Creek share a method and stolen trip data. Stony Run shares neither. See “One crew or two”. |
| 203.0.113.50 is at all three carriers, so it ties them together. | True but not a link. | At Kistler Valley (83 tries) and Mahoning Creek (67) every attempt failed. They start on February 4 and 1 and run to March 14. It got in only at Stony Run, three times. m365\_signins\_3\_tenants.csv |
| ScreenConnect at Kistler Valley is the same product as Stony Run. | Same product, different owner. | All 183 connections go to support.millrace-it.com, Kistler Valley’s own computer company. Stony Run’s went to relay.ratecon-docs.example. |
| At Mahoning Creek the intruder most likely removed the client. | No sign of it. | The software went on March 12, so nothing earlier could be seen. The Microsoft and Waybridge logs show them working from 192.0.2.144, outside the building. |
| Tracking fits a mock-location app on the driver’s phone. | No. | Positions came through feeds the thieves added, and match Kistler Valley’s own earlier trips point for point. |
| Call-backs were answered by an accomplice. | Right. | How they got the call is in the phone records, which Parkland did not have. |
| Nothing departs from the known method. | True of Stony Run only. | Stony Run is R-074 step for step. The other two are not. |
| Stony Run timeline, 1:27 p.m. February 20 to isolation on February 26. | Agrees with the records. | The mailbox dates are given in UTC (21, 22 and 24 February). In Eastern they are the evenings of February 20, 21 and 23. |
| Recommendation 1: block ScreenConnect at all carriers. | Change it. | Block it where the relay is not the carrier’s own IT company. A blanket block locks Millrace out of Kistler Valley. |
| Recommendation 2: reset passwords for anyone who opened the rate con. | Do it, but it is not enough. | Kistler Valley changed its passwords on February 19. The feed key was used on March 4. |
| Recommendation 4: no further investigation. | No. | Two more loads were booked by the same method on March 16. |

**Sheet: Addresses and numbers**

| For the police, Parkland and Reggie |   |   |   |
|---|---|---|---|
| Save the records before deleting anything on this list. |   |   |   |
| Kind | Value | Whose | What it is |
| Phone | 973-555-0146 | First crew | Took Kistler Valley’s forward, Feb 13 and 17 |
| Phone | 862-555-0133 | First crew | Took Mahoning Creek’s forward, Mar 10 |
| Phone | 201-555-0158 | First crew | Took Lockatong’s forward, Mar 16. Also rang Stony Run Feb 27 |
| Phone | 732-555-0112 | First crew | Took Perkiomen Trail’s forward, Mar 16 |
| Driver cell | 862-555-0107 | First crew | “Mike Tarrant”, truck 219, SR26-10633, seal 5316905 |
| Driver cell | 862-555-0174 | First crew | “J. Petrosian”, truck 431, SR26-10905, seal 1671260 |
| Driver cell | 973-555-0122 | First crew | “Eric Salas”, truck 741, SR26-10987, seal 6385788 |
| Driver cell | 862-555-0191 | First crew | “Dan Kowal”, truck 88, SR26-11007, not collected |
| Driver cell | 973-555-0185 | Stony Run crew | “Alan Voss”, truck 16, SR26-10729, seal 6806602 |
| Address | 198.51.100.23 | First crew | Kistler Valley: mail, Waybridge, phone system. Last seen Feb 19 |
| Address | 192.0.2.144 | First crew | Mahoning Creek: mail, Waybridge, phone system. Last seen Mar 12 |
| Address | 198.51.100.207 | First crew | Lockatong: Waybridge, phone system |
| Address | 203.0.113.201 | First crew | Perkiomen Trail: Waybridge, phone system |
| Address | 203.0.113.87 | First crew | Used feed key FD-3163 directly, Mar 4 |
| Address | 203.0.113.91 | First crew | Sent the Feb 10 e-mail |
| Address | 203.0.113.50 | Stony Run, and background | Mailbox at Stony Run; failed password guessing elsewhere. Not proof of a link by itself |
| Address | 203.0.113.77 | Stony Run crew | ScreenConnect download and relay |
| Domain | wexcombe-onboarding.example | First crew | Sender domain. Wexcombe should be told its name is being used |
| Domain | ratecon-docs.example | Stony Run crew | Download page and relay |
| File | RateCon\_Viewer\_SR26.msi | Stony Run crew | Installer |
| Tracking feed | FD-3163 (was FD-2208) | First crew | Kistler Valley, “ELD backup”. Delete |
| Tracking feed | FD-3166 | First crew | Mahoning Creek, “ELD 2”. Delete |
| Tracking feed | FD-3170 | First crew | Lockatong, “ELD backup”. Delete |
| Tracking feed | FD-3171 | First crew | Perkiomen Trail, “trailer gps”. Delete |
| Computer | DESKTOP-7KQ2MVA, f8d32d52-41de-4301-a9aa-b258d1cdd30c | First crew | Registered at Kistler Valley. Delete from Microsoft account |
| Computer | DESKTOP-Q9D4TLE, 53bdb4f3-2606-4e20-ab51-378ec7c7a0a6 | First crew | Registered at Mahoning Creek. Delete from Microsoft account |
| Mail rule | “.” | First crew | Dispatch mailboxes at Kistler Valley and Mahoning Creek. Delete |
| Mail rule | “sr” | Stony Run crew | Owner’s mailbox at Stony Run. Delete |
| Copied trip | SR26-10473, Breinigsville (Iron Run DC 2) to Groveport OH | First crew | Used Feb 17 |
| Copied trip | SR26-10525, Breinigsville (Boulder Dr) to Charlotte NC | First crew | Used Mar 10 |
| Copied trip | SR26-10785, Breinigsville (Nestle Way C) to Joliet IL | First crew | In use since Mar 16 |
| Copied trip | SR26-10809, Bethlehem (LVIP VII Bldg 4) to Auburn MA | First crew | Matches the load due Mar 18 |
| Copied trip | SR26-10435, Bethlehem (Willow Park Rd) to Liverpool NY | First crew | Not used yet. Take care on this lane |
| Copied trip | SR26-10483, Breinigsville (Iron Run DC 2) to Ashland VA | First crew | Not used yet. Take care on this lane |
| Copied trip | SR26-10759, Upper Macungie (Arcadia West) to Plainfield IN | First crew | Not used yet. Take care on this lane |

## Missing\_loads\_report.docx

[Open the file](output/Missing_loads_report.docx) · Word document, 242 KB

For Tammy Montgomery, Saucon Ridge Logistics. March 17, 2026, from records up to 8:00 this morning.

#### Two more loads, and one can still be stopped

The people who took the Groveport and Charlotte loads booked two more with you on Monday. As far as I can see, neither carrier knows.

| **Load**       | **Booked as**           | **Goods**                         | **Where it stands**                                                                                                                                                                             |
|----------------|-------------------------|-----------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **SR26-10987** | Lockatong Freight Lines | Power tools, \$228,600, to Joliet | **Treat as stolen.** Left Breinigsville 4:32 p.m. Monday. Truck 741, “Eric Salas”, seal 6385788. Your map has it in northwest Ohio, but that is a copy of a trip Kistler Valley ran on March 1. |
| **SR26-11007** | Perkiomen Trail Express | Footwear, \$264,800, to Auburn MA | **Not collected yet.** Due Wednesday at 3:00 p.m., LVIP VII Bldg 4, Bethlehem. Truck 88, “Dan Kowal”.                                                                                           |

Please do these now:

1.  **Call both owners from your cell.** Don’t use the office lines ending 0140 or 0141, and don’t e-mail. The thieves have been diverting calls from those two lines and reading dispatch mail.

2.  **Ask Lockatong if truck 741 is theirs.** If not, report the load stolen, and give the truck and seal to Elizabeth, NJ police too. The Groveport trailer was found empty there eight hours after pickup.

3.  **Tell the Bethlehem dock not to release SR26-11007 to truck 88.** Talk to police before cancelling it in Waybridge, because the thieves will see that.

4.  **Ask Reggie to save the records and then shut them out.** He will need the list in “What to do”.

#### The short answers

- **Is anything new?** Two things are. They borrow a carrier’s phone line for about twenty minutes, for your calls only. And they play an old trip back on your tracking map. The rest is known.

- **Is it one crew?** Probably two. One did Kistler Valley, Mahoning Creek and Monday’s two. Stony Run looks like somebody else.

- **Is it the ScreenConnect business?** Stony Run is. The others aren’t.

- **Is it over?** No. New passwords shut them out of Kistler Valley’s e-mail, but not out of the tracking feed they had added.

#### What happened

##### Kistler Valley and Mahoning Creek

1.  They got into the dispatch e-mail. Someone posing as Wexcombe sent Ruben a code to type into Microsoft’s own sign-in page. The page is real, and the code let them in. Mahoning Creek’s dispatch account was opened with a code the same way on March 2.

2.  That night they used the mailbox to reset the Waybridge and phone-system passwords, and deleted the e-mails about it.

3.  From Kistler Valley’s Waybridge account they copied the tracking records of seven real trips.

4.  They booked a load in the carrier’s name, from the same dock to the same warehouse as one of those trips.

5.  Tuan called to check, and the call went to them.

6.  They put their own truck and driver on the load and added a tracking feed, which is a connection that sends positions to Waybridge. Their truck left with the freight while the map showed the old trip.

Monday’s two match from step 2 on, as far as each has got. I don’t have those carriers’ Microsoft logs, so step 1 is a guess there.

**You also had a near miss.** On February 13 they booked \$187,500 of appliances to Joliet as Kistler Valley. Tuan happened to call from a different phone, ending 0177, so the real dispatcher answered and said no. That is the call Ruben remembers. It went down as a booking error, and they were back four days later.

##### Stony Run

Gloria opened a rate confirmation that installed a remote-control program. On the 24th someone used it to book the load from her own computer, then set her e-mail to delete anything from you. Tracking died within the hour after pickup. At \$88,900 it was under your call-back line. Sven has this one right.

#### What is new

##### 1. They borrow the phone line for one caller

Once a load is booked, they go into the carrier’s phone system and forward calls from your two lines, and only those, to a phone of their own. They remove the forward within three minutes of the check passing.

(picture: Five bars showing how long each call forward was on, from 18 to 24 minutes, with the Saucon Ridge call falling inside each one.)

Figure 1. Each forward was on for 18 to 24 minutes, and your call landed inside every one.

Nobody notices, because everyone else gets through. Twelve other calls rang normally while the forwards were on. So Bruce is right that you never called him, and Tuan did nothing wrong. The Friday 5 p.m. forwarding report would have shown none of the five, because each was gone long before. Waybridge even helps them: its status page tells the carrier when a call-back is due, and they reloaded it about once a minute.

##### 2. The map plays back a real trip

The Groveport track is an exact copy of a run Kistler Valley made on February 5, all 86 positions. The Charlotte and Joliet tracks copy two more of its runs, but each point is moved by about 100 feet so they don’t match exactly. Joyce saw a fuel stop and a break because there had been one, on another day.

The usual check for faked tracking looks for straight lines, steady speed and no stops. A real trip passes it. Three copied trips have not been used yet: **Bethlehem to Liverpool NY, Breinigsville to Ashland VA, and Upper Macungie to Plainfield IN**. Take extra care on those lanes.

(picture: Map of three false tracks lying on top of three real Kistler Valley trips, with the empty trailer in Elizabeth, New Jersey, while the map showed eastern Ohio.)

Figure 2. The three false tracks (dots) sit on top of Kistler Valley’s real trips (grey).

#### What is not new

| **What they did**                                                                        | **Where**                                | **Already known?**                                                                                                                          |
|------------------------------------------------------------------------------------------|------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|
| Sign-in code by e-mail, then their own computer added to the carrier’s Microsoft account | Kistler Valley, Mahoning Creek           | Public since 2021 and 2022. Missing from Sergio’s list, so I have written them up for him.                                                  |
| Password resets through the mailbox; a mail rule that hides the evidence                 | Same two. Resets at Monday’s two as well | On the list since 2023.                                                                                                                     |
| A tracking feed that keeps working after passwords change                                | All four                                 | On the list since 2024. Kistler Valley changed its passwords on February 19. The thieves used its feed to copy three more trips on March 4. |
| Booking as a real carrier, with their own truck                                          | All of them                              | On the list since 2024.                                                                                                                     |
| Remote-control program, stolen passwords, dead tracking                                  | Stony Run                                | On the list since 2025, step for step.                                                                                                      |

#### One crew or two?

The copied trips tie the first crew together. Kistler Valley’s runs were played back under Mahoning Creek’s name and then Lockatong’s. Perkiomen Trail had the same phone trick and the same routine, and the thieves hold a Kistler Valley trip from the same Bethlehem dock to the same Auburn warehouse.

Stony Run shares none of that. They got in another way, left the phones alone, and let tracking go dead instead of faking it. I differ from Sven on three points:

- The internet address he found at all three carriers was guessing passwords at all of them from early February. It only ever got into Stony Run.

- ScreenConnect at Kistler Valley belongs to Millrace, their own computer company. Blocking it everywhere would lock Millrace out.

- There is no sign that anything was removed from Mahoning Creek’s computers. The thieves worked from outside and didn’t need them.

#### How sure I am

| **What I am saying**                                   | **How sure**                                                       | **What would change my mind**                                                                                                                                            |
|--------------------------------------------------------|--------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Your call-backs were diverted and the map was replayed | Certain. Both are in the records                                   | The phone, Waybridge and position records all being wrong together. They agree to the minute                                                                             |
| The Joliet load is stolen                              | Very sure, not confirmed                                           | Lockatong saying truck 741 is theirs. If I’m right, the map will show it arriving about 5:50 p.m. today with no truck there                                              |
| The first crew did four carriers                       | Certain for three, very sure of Perkiomen Trail                    | Perkiomen Trail saying the booking is theirs                                                                                                                             |
| Stony Run was somebody else                            | Fairly sure                                                        | A Stony Run trip turning up as a replay, or phone records that join them. One of the thieves’ numbers did ring Stony Run for 25 seconds on February 27; it may be chance |
| The two tricks are new                                 | Fairly sure. Not on Sergio’s list, and I know of no public account | A published case. I couldn’t search from here, so someone should before they are filed as new                                                                            |

#### What to do

| **Who**                       | **What**                                                                                                                                                                                                                                                                                                                                                                                  | **When**      |
|-------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|
| Tammy                         | The calls on page 1. Then phone Kistler Valley and Mahoning Creek: they are still open to this. Ask Gloria to confirm truck 13 for SR26-11001, \$261,000, due out at 4:20 p.m. today; nothing looks wrong, but the truck is new to us. Tell Wexcombe its name is being used.                                                                                                              | Today         |
| Reggie                        | Save the records. Then delete feeds **FD-3163** (Kistler Valley; it was FD-2208), **FD-3166** (Mahoning Creek), **FD-3170** (Lockatong) and **FD-3171** (Perkiomen Trail). Change the phone-system and Waybridge passwords at all four. If police want to be at the dock on Wednesday, leave Perkiomen Trail’s until they say. Find out who added feed FD-3169; there is no record of it. | Today         |
| Tuan                          | Call back from a phone you don’t normally use, to a second number you got from the owner in person. Ask about any truck or driver that carrier hasn’t used with you before, at any value. That would have raised a question on all five thieves’ trucks, Stony Run’s included, for about six questions a week.                                                                            | From today    |
| Joyce                         | Ring the carrier’s main number about an hour after the rate con goes out, even when the map looks good. The forward is off by then, so the real dispatcher answers.                                                                                                                                                                                                                       | From today    |
| The carriers’ computer people | Sign everyone out of Microsoft, change the password, and delete computers and mail rules that aren’t theirs. Lockatong and Perkiomen Trail: send us the Microsoft logs.                                                                                                                                                                                                                   | This week     |
| Sergio and Reggie             | Stop telling carriers when a call-back is due. Raise an alarm when a broker’s number is forwarded. Compare new tracks with old ones. Add a second sign-in step to Waybridge and the phone system.                                                                                                                                                                                         | Sergio to set |
| Sven                          | Reopen the case. Block remote-control programs only where they don’t belong to the carrier’s own computer company.                                                                                                                                                                                                                                                                        | This week     |

#### For Thursday: what to tell the carriers

These eight can be read out as they stand.

1.  **Never type in a code that somebody e-mailed you.** The Microsoft page will be real. The code is what lets them in. If you have done it, call your computer company today.

2.  **If a broker says “we talked this morning” and you didn’t, stop everything** and call them back. The same goes for a call about a load you never booked.

3.  **Ask your phone company for every forwarding change since February 1.** Looking at today’s settings won’t show it. Ask them to phone the owner before any forward is added.

4.  **In Waybridge, open Settings, then Feeds.** If you can’t say whose a feed is, ask your ELD company, then delete it.

5.  **A new password is not enough.** After a break-in, change e-mail, Waybridge and phone system, and clear out feeds, mail rules and computers you don’t know.

6.  **If booking e-mails go quiet, look in RSS Subscriptions** and check your mail rules.

7.  **A rate confirmation never needs a “viewer”.** If the mouse moves by itself, unplug the internet and call your computer company.

8.  **Give your brokers a second number,** such as the owner’s cell, by voice and not by e-mail.

**Please leave out** the carriers’ names, Monday’s two loads, and how you will be checking: the different phone, the later call and the map comparison. Somebody could pass it on, and the thieves may be reading a dispatch mailbox in that room.

#### What I could not see

I have no Microsoft logs for Lockatong or Perkiomen Trail, and nothing from Mahoning Creek’s computers before March 12. The records cover only your loads, so other brokers may have been hit. I can’t say who the thieves are or who answered the phone. The police can ask for the owners of the numbers, which are in the workbook along with every record behind this report.
