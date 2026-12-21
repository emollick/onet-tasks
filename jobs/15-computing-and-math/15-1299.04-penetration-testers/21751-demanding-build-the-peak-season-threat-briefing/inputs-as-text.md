# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Closed\_call\_notes\_2026-09-24.txt

[Open the file](inputs/Closed_call_notes_2026-09-24.txt) · text, 1 KB

```
TLP:RED
Closed sector call, Thursday 24 September 2026, 14:00-14:45 ET
On the line for us: B. Mills, K. Vega. Nobody else from Echeconnee was on.
Notes: KV

Roll call and ground rules. Speaker from the federal side read out TLP:RED.

Meridian
- Coordinated action against Meridian's hosting is planned for the week of 9 November. Three countries. Speaker asked everyone not to change posture in a way that shows.
- They expect the crews to be working again under some other name inside six weeks. "We saw it in May, we'll see it again."
- Meridian negotiators usually settle at 20 to 30 cents on the dollar.

Victims named on the call
- Sapelo Fresh Poultry (GA), August. Paid.
- Cane Creek Provision (AR), July. Did not pay. Data posted.
- Both got in through a vendor account. Speaker would not say whose.

Poultry campaign question (I asked)
- "We've seen the same open reporting you have. Nothing in our holdings either way."
- Asked if they had the forum post itself. No.

Questions
- Dairy co-op asked about negotiators. Speaker declined.
- Somebody asked if holidays matter. Speaker: thin staffing matters, holidays are just when it's thin.

Next call 5 November.
```

## ICFP\_advisory\_26-07\_Meridian.pdf

[Open the file](inputs/ICFP_advisory_26-07_Meridian.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
TLP:CLEAR   |   ICFP ADVISORY 26-07
Interstate Cyber Fusion Partnership. Published 28 July 2026. Recipients may share this document without restriction.
1
Meridian extortion activity and the crews
behind it
Advisory 26-07. First published 28 July 2026. Based on 31 incident response cases handled by
member states and partners between 1 June and 20 July 2026.
Summary
Meridian is an extortion service. Its operators supply the encryption software, the leak site and the
negotiators. Separate crews carry out the intrusions and keep most of the money. The Cinderlock service
was run the same way until its servers were seized on 12 May 2026.
No arrests of intrusion crews accompanied the seizure. At least four crews that had worked with
Cinderlock were working with Meridian by the end of June. Their methods did not change when the brand
did. Defenders who removed Cinderlock from their list of concerns in May should look again.
This advisory describes the crew behind 12 of the 31 cases. It is tracked here as ICFP-Group 7.
Commercial vendors use other names for overlapping activity.
Who is affected
The 31 cases cover manufacturing, food, logistics, healthcare, local government and construction. The
common factor was reachable remote access with a password and no second factor. We did not see a
pattern by industry.
How the crew gets in
In nine of the 12 cases the crew signed in to a VPN with a working account that belonged to an outside
contractor. The password had been bought, or taken from the contractor's own systems. The account had
no second factor and was always on.
First use is brief. The account is tested from a rented server, usually late on a weekend night in the victim's
time zone, with a session of under ten minutes. It is then left alone. The same account comes back two to
ten weeks later for longer sessions. Responders found the early test logins in every one of the nine cases,
after the fact.
What happens next
Once work starts it moves quickly. Responders described complete intrusions inside a day and a half.
Encryption is normally aimed at the virtualization hosts, so that every server on a host is lost together.
Ordinary laptops are often untouched.
Step
ATT&CK
Technique
What responders saw
1
T1133 with T1078
External Remote Services, Valid
Accounts
VPN login with a contractor's account, from a hosting
provider
2
T1046
Network Service Discovery
Fast port sweep from the VPN address pool
3
T1021.001
Remote Desktop Protocol
Hop to a jump server, then application servers
4
T1003.001
LSASS Memory
Credential theft from a server an administrator had used
5
T1219
Remote Access Tools
AnyDesk installed for unattended access
6
T1562.001
Disable or Modify Tools
Endpoint agent stopped with administrator rights

--- page 2 of 2 ---
TLP:CLEAR   |   ICFP ADVISORY 26-07
Interstate Cyber Fusion Partnership. Published 28 July 2026. Recipients may share this document without restriction.
2
Step
ATT&CK
Technique
What responders saw
7
T1567.002
Exfiltration to Cloud Storage
Rclone to a commercial storage service, 50 to 600 GB
8
T1021.004
SSH
Login to virtualization hosts with stolen administrator
credentials
9
T1490
Inhibit System Recovery
Snapshots deleted. Backup jobs and repositories
deleted where reachable
10
T1486
Data Encrypted for Impact
Virtual machine files encrypted from the host
When
In 10 of the 12 cases encryption began at night, at a weekend or on a public holiday.
Indicators
Addresses and domains change hands. Treat a match as a reason to look, not as a finding.
Type
Indicator
Last seen
Context
ip range
198.51.100.0/25
19 Jul 2026
Veldhoek Cloud Hosting, AS64501.
Source of test logins and later
sessions, five cases
hostname
WIN-7F3QK2
19 Jul 2026
Workstation name presented by the
crew's rented desktop, four cases
domain
sync-telemetry-cdn.net
11 Jul 2026
Command and control
ip
192.0.2.44
2 Jul 2026
Command and control
hash (short)
9f3c1e7a52d04b8e61c7aa90
14 Jul 2026
Agent-stopping utility
domain
relay-us4.net.anydesk.com
19 Jul 2026
Legitimate AnyDesk relay. Useful only
where AnyDesk is not in normal use
Recommended actions
• Require a second factor on every remote access account, contractors included. Where that is not
possible, switch accounts on only when needed.
• Look back 90 days for contractor logins from hosting providers.
• Restrict management access to virtualization hosts to one protected path, and turn off remote shell.
• Keep one backup copy that a domain administrator cannot alter.
• Make sure somebody can act on an alert at two in the morning on a Sunday.
Confidence
High confidence that former Cinderlock crews now work with Meridian: payment records, shared tooling
and victim statements agree. High confidence in the sequence above for ICFP-Group 7. Moderate
confidence that the 12 cases are the work of a single crew. We have not assessed how many victims went
unreported.
TLP:CLEAR under FIRST Traffic Light Protocol 2.0. Advisory 26-07 rev 0.
```

## Larkmoor\_HOLLOW\_WREN\_profile\_2026-09-30.pdf

[Open the file](inputs/Larkmoor_HOLLOW_WREN_profile_2026-09-30.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
TLP:AMBER   |   LARKMOOR INTELLIGENCE   |   CREW PROFILE
Larkmoor Intelligence LM-P-0417 rev 3, 30 September 2026. Licensed to Echeconnee Foods, Inc. TLP:AMBER.
1
HOLLOW WREN
Crew profile LM-P-0417, revision 3. 30 September 2026.
Key judgments
• HOLLOW WREN is an intrusion crew that rents encryption software. It is not a brand. It used Cinderlock
until May 2026 and has used Meridian since June. (High confidence)
• It chooses victims by reachable access and ability to pay. We see no preference for any industry.
(Moderate confidence)
• It prefers working contractor credentials over phishing, and has since about March 2026. (High
confidence)
• It will remain active through the end of 2026. Another change of brand would not change how it works.
(Moderate confidence)
Names
Source
Name
Fit with our cluster
Larkmoor
HOLLOW WREN
-
Quillon
Pale Drover
Close. Quillon includes some unrelated
access sellers
ICFP
ICFP-Group 7
Close. Built from a subset of the same cases
SFX
SFX-C3
Same. SFX adopts our cluster
History
First seen in October 2024 as a customer of Cinderlock. Through 2025 the crew mixed phishing with
exploitation of unpatched VPN gateways. From March 2026 the share of cases that began with a
contractor's account rose sharply, which we link to a glut of cheap credentials from information-stealing
malware on small contractors' computers.
The seizure of Cinderlock on 12 May stopped the crew for about three weeks. Two members complained
in a private channel about money held in the seized escrow. The first Meridian case we attribute to them
began on 2 June. Since then Meridian has put some older Cinderlock victims back on its own site. We read
this as an effort to look bigger than it is. These are old thefts, not new intrusions.
Meridian takes 15 percent of each payment and the crew keeps 85.
Victims
We attribute 237 intrusions to HOLLOW WREN between January 2025 and August 2026. The spread
follows the general economy.
Sector
Intrusions
Note
Manufacturing, not food
71
Largest share
Professional services
44
Healthcare
37

--- page 2 of 3 ---
TLP:AMBER   |   LARKMOOR INTELLIGENCE   |   CREW PROFILE
Larkmoor Intelligence LM-P-0417 rev 3, 30 September 2026. Licensed to Echeconnee Foods, Inc. TLP:AMBER.
2
Sector
Intrusions
Note
Food and agriculture
34
Four were poultry processors
Logistics and wholesale
28
Local government
23
These are cases we worked, or could confirm from a member, insurer or responder. The food and
agriculture cases are shared with SFX.
Money
Opening demands since June have run from 1.2 to 2.5 percent of the victim's annual revenue. Settlements
we could confirm had a median of 28 percent of the opening demand. The crew reads insurance
documents when it finds them and has quoted policy limits back to victims.
How an intrusion runs
Access. Credentials are bought from access sellers or taken from stealer logs. A new login is tried once or
twice in short sessions, then parked. Testing is often done by the seller, so the person who tests is not
always the person who comes back.
Wait. Two to ten weeks, in the cases where we could date both ends. Some tested accounts are never
used.
Work. Port sweep from the VPN pool, remote desktop to a jump server, credential theft, AnyDesk for
persistence, then straight to the virtualization layer. The crew knows hypervisor administration well. It
usually ignores workstations.
Theft. Rclone to rented storage. File shares, finance and HR first.
Encryption. Backup repositories first, then snapshots, then virtual machine files from the host shell.
What has stopped them
In 11 cases since June we know the crew got in, or tried to, and left without encrypting anything. The
reasons, where known:
What stopped the intrusion
Cases
Account disabled or second factor demanded at the door
5
Someone acted on an alert within two hours
4
Could not reach virtualization management
2
Seven of these 11 failures happened outside business hours. In each one a person was awake to act.
Claims about poultry
Customers have asked about reports that HOLLOW WREN is mounting a campaign against US poultry
processors. On 4 September we sent flash note LM-F-2291 on the subject. That note passed on Quillon's
blog post of 2 September. We have not seen the forum post ourselves.
We have since looked for support and found none.
Outlook

--- page 3 of 3 ---
TLP:AMBER   |   LARKMOOR INTELLIGENCE   |   CREW PROFILE
Larkmoor Intelligence LM-P-0417 rev 3, 30 September 2026. Licensed to Echeconnee Foods, Inc. TLP:AMBER.
3
Holiday periods suit this crew because staffing is thin. We expect steady activity through January. We
cannot say which companies it already has access to.
Gaps
• We have limited view of companies under $50 million in revenue.
• We do not know who bought most of the access sold since June.
Handling
TLP:AMBER. License terms do not permit quotation in material given to other parties.
LM-P-0417 rev 3 replaces rev 2 of 14 July 2026.
```

## ORC\_2026-10-22\_agenda\_and\_July\_minutes.docx

[Open the file](inputs/ORC_2026-10-22_agenda_and_July_minutes.docx) · Word document, 39 KB

#### Operational Risk Committee

Thursday 22 October 2026, 1:00 to 3:30 pm  
Ocmulgee Room, Second Street headquarters, Macon, and by video  
Circulated by Nicholas Jensen, 13 October 2026

##### Agenda

| Item | Subject                                         | Lead                              | Time |
|------|-------------------------------------------------|-----------------------------------|------|
| 1    | Minutes of 16 July                              | Marisol Santos                    | 1:00 |
| 2    | Peak season volumes and staffing                | Marisol Santos                    | 1:05 |
| 3    | Ammonia system service schedule through January | Silvia Rose, with Austin Hamilton | 1:25 |
| 4    | Threat briefing                                 | Beverly Mills                     | 1:50 |
| 5    | Insurance renewal, 1 January                    | Brian Warren                      | 2:05 |
| 6    | Product recall exercise, results                | Silvia Rose                       | 2:30 |
| 7    | Break. Guests leave.                            |                                   | 2:50 |
| 8    | Actions and approvals                           | Marisol Santos                    | 3:00 |
| 9    | Closed session, if asked for                    | Members only                      | 3:10 |

##### Who will be there

| Name                | Role                                                            | For          |
|---------------------|-----------------------------------------------------------------|--------------|
| Marisol Santos      | Chief Operating Officer, chair                                  | All          |
| Silvia Rose         | Vice President, Plant Engineering, member                       | All          |
| Earl Nguyen         | Chief Information Security Officer, member                      | All          |
| Nine plant managers | Members, by video                                               | All          |
| Beverly Mills       | Director, Offensive Security and Threat Intelligence, presenter | Items 1 to 9 |
| Nicholas Jensen     | Assistant Corporate Secretary                                   | All          |
| Austin Hamilton     | Account manager, Gulf Frost Refrigeration Services, guest       | Items 1 to 6 |
| Brian Warren        | Senior broker, Vineville Risk Partners, guest                   | Items 1 to 6 |

##### Notes for presenters

- Item 4 has 15 minutes. Please talk for ten and leave five for questions.

- No more than eight slides, title included. Up to three backup slides may follow.

- Nothing smaller than 18 point in the body of a slide. Chart labels and source lines may go down to 12.

- Say what you want from the committee on slide 2.

- Most of the table runs plants. Spell out abbreviations or leave them out.

- Slides reach me by noon on Monday 19 October. I send them out that afternoon as a PDF, one slide to a page with your speaker notes printed underneath. Those joining by video like to read along. It goes to everyone on the list above.

- Closed session is for site-by-site weaknesses and anything a guest shouldn't hear. Nothing is circulated for it. Tell me by Monday if you want ten minutes.

##### What the committee can approve

Under section 4 of its charter the committee may approve up to \$150,000 of unbudgeted spending at one meeting, all items together. Anything above that goes to the Finance Committee, which next meets on 18 November. No other item on this agenda is asking for money.

#### Minutes of 16 July 2026 (extract)

Present: M. Santos (chair), S. Rose, E. Nguyen, plant managers for all nine plants. In attendance: B. Mills, N. Jensen. No guests.

##### Item 5. Threat briefing

Ms. Mills presented the second quarter briefing. She made three calls for the second half of the year, recorded here at the chair's request.

1.  Ransomware against food companies will ease in the second half, because the Cinderlock service has been shut down. Moderate confidence.

2.  Phishing will stay the main way in. High confidence.

3.  Flaws in internet-facing equipment will stay among the top three ways in. High confidence.

Ms. Rose asked how likely it is that a company like ours gets hit in a year. She said high, medium and low don't help her plan and asked for a number next time, with what it is based on.

Mr. Nguyen asked that each judgment carry a confidence level and the reason for it.

The manager for Gainesville asked whether the 88 percent coverage figure applied to plants. Ms. Mills said she would find out.

The chair thanked Ms. Mills. She asked that the next briefing open with how the three calls held up, right or wrong. She also said she could not recall a single gang name ten minutes after the last one and would rather hear what would happen to a plant on a Saturday night.

##### Item 6. Peak freeze

Ms. Rose confirmed that plant systems will be frozen again from the end of October. The chair said she has signed one exception in four years and does not expect to sign another.

##### Item 7. Finance

Annual revenue for fiscal 2026 closed at \$3.4 billion. No questions.

Meeting closed 3:18 pm.

## ORC\_threat\_briefing\_2026-07-16.pptx

[Open the file](inputs/ORC_threat_briefing_2026-07-16.pptx) · PowerPoint slides, 62 KB

**Slide 1**

Threat briefing, second quarter 2026

Operational Risk Committee, 16 July 2026  
Beverly Mills, Offensive Security and Threat Intelligence

*Speaker notes:* Quick hello, then straight in.

---

**Slide 2**

Who is active

Echeconnee Foods   \|   Operational Risk Committee   \|   16 July 2026   \|   Internal   \|   2

•  Cinderlock: seized 12 May. 48 food and agriculture victims since January 2025  
•  Ostrakon, Nulltide, Brasswork, Redfen, Palisade9: steady  
•  Kestrel Locker, Saltpan, Veinglass: busier than last year  
•  Meridian: small, a few postings each quarter  
•  Crews to know: HOLLOW WREN, also called Pale Drover, also called SFX-C3

*Speaker notes:* Walk through the names. People may know Cinderlock from the news.

---

**Slide 3**

Postings on leak sites, food and agriculture

Echeconnee Foods   \|   Operational Risk Committee   \|   16 July 2026   \|   Internal   \|   3

(chart)

*Speaker notes:* Second quarter is the highest yet. Some of that is better collection.

---

**Slide 4**

How they get in, 2025 cases

Echeconnee Foods   \|   Operational Risk Committee   \|   16 July 2026   \|   Internal   \|   4

(chart)

*Speaker notes:* 62 case reports from the sector exchange.

---

**Slide 5**

Techniques we are tracking

Echeconnee Foods   \|   Operational Risk Committee   \|   16 July 2026   \|   Internal   \|   5

•  T1566.001, T1566.002, T1204.002, T1059.001: phishing and script execution  
•  T1190, T1133: external services and edge exploits  
•  T1003.001, T1558.003, T1550.002: credential access  
•  T1021.001, T1021.002, T1021.006: lateral movement  
•  T1567.002, T1041: exfiltration  
•  T1490, T1486: impact

*Speaker notes:* Skim this one.

---

**Slide 6**

Our coverage: 88 percent

Echeconnee Foods   \|   Operational Risk Committee   \|   16 July 2026   \|   Internal   \|   6

•  86 techniques tested since February  
•  Endpoint agent upgraded on all laptops in May  
•  Cloud sign-in alerts tuned in June  
•  Plant exercise planned for August

*Speaker notes:* 88 percent of what we tested was prevented, detected or logged.

---

**Slide 7**

Three calls for the second half

Echeconnee Foods   \|   Operational Risk Committee   \|   16 July 2026   \|   Internal   \|   7

•  Ransomware against food companies will ease now that Cinderlock is gone. Moderate confidence  
•  Phishing will stay the main way in. High confidence  
•  Flaws in internet-facing equipment will stay in the top three ways in. High confidence

*Speaker notes:* These go in the minutes.

---

**Slide 8**

What we are doing

Echeconnee Foods   \|   Operational Risk Committee   \|   16 July 2026   \|   Internal   \|   8

•  Phishing refresher for all email users  
•  Purple team exercise at plants, August  
•  Review of leak site monitoring products  
•  No request of the committee today

*Speaker notes:* Nothing to approve.

## Peak\_season\_plants\_and\_options.xlsx

[Open the file](inputs/Peak_season_plants_and_options.xlsx) · Excel workbook, 10 KB

**Sheet: Plants**

| plant | state | main\_product | team\_members | hypervisor\_cluster | peak\_loss\_per\_down\_day\_usd\_k | live\_bird\_hold\_hours | vpn\_appliance | vpn\_supports\_mfa |
|---|---|---|---|---|---|---|---|---|
| Macon | GA | Cut-up, deli | 1620 | South | 640 | 18 | Tarrant VG-600 | Yes |
| Dublin | GA | Whole bird | 1010 | South | 410 | 16 | Tarrant VG-200 | No |
| Vidalia | GA | Further processing | 1180 | South | 520 | 30 | Tarrant VG-600 | Yes |
| Albany | GA | Whole bird, tray pack | 1390 | South | 590 | 16 | Tarrant VG-600 | Yes |
| Eufaula | AL | Cut-up | 1040 | South | 480 | 18 | Tarrant VG-200 | No |
| Gainesville | GA | Tray pack, holiday | 1710 | North | 710 | 14 | Tarrant VG-600 | Yes |
| Carrollton | GA | Further processing | 960 | North | 460 | 30 | Tarrant VG-600 | Yes |
| Gadsden | AL | Whole bird | 880 | North | 390 | 16 | Tarrant VG-200 | No |
| Newberry | SC | Cut-up, tray pack | 1110 | North | 500 | 18 | Tarrant VG-600 | Yes |
| peak\_loss\_per\_down\_day is lost contribution, idle labor and bird diversion for 2 November to 3 January. Finance, August 2026. Ransom, legal, spoilage and customer penalties are not in it. |   |   |   |   |   |   |   |   |
| Label, weigh and traceability systems for each plant run on the cluster shown. A plant without them cannot ship. |   |   |   |   |   |   |   |   |
| May 2026 restore test: one cluster, 96 hours from backup to first label printed. There is one restore crew, so clusters come back one after the other. |   |   |   |   |   |   |   |   |

**Sheet: Contractor accounts**

| account | contractor | plants | use | expected\_source | mfa | standing\_access | last\_reviewed |
|---|---|---|---|---|---|---|---|
| v-gfr-svc01 | Gulf Frost Refrigeration | All nine | Automated compressor polling | Gulf Frost operations center, Savannah, 192.0.2.200/29 only | No | Always on | 2025-06-08 |
| v-gfr-svc02 | Gulf Frost Refrigeration | All nine | Automated alarm collection. Not used by people. | Gulf Frost operations center, Savannah, 192.0.2.200/29 only | No | Always on | 2025-09-04 |
| v-gfr-t01 | Gulf Frost Refrigeration | Macon, Dublin, Vidalia | Named technician | Anywhere | No | Always on | 2025-06-14 |
| v-gfr-t02 | Gulf Frost Refrigeration | Albany, Eufaula | Named technician | Anywhere | No | Always on | 2025-10-14 |
| v-gfr-t03 | Gulf Frost Refrigeration | Gainesville, Carrollton | Named technician | Anywhere | No | Always on | 2025-09-07 |
| v-gfr-t04 | Gulf Frost Refrigeration | Gadsden, Newberry | Named technician | Anywhere | No | Always on | 2025-09-05 |
| v-gfr-t05 | Gulf Frost Refrigeration | All nine | Named technician | Anywhere | No | Always on | 2025-10-25 |
| v-gfr-t06 | Gulf Frost Refrigeration | All nine | Named technician | Anywhere | No | Always on | 2025-10-25 |
| v-lbl-01 | Presswell Labeling | South cluster plants | Label line support | Anywhere | No | Always on | 2025-11-19 |
| v-lbl-02 | Presswell Labeling | North cluster plants | Label line support | Anywhere | No | Always on | 2025-10-16 |
| v-lbl-03 | Presswell Labeling | All nine | Label line support | Anywhere | No | Always on | 2025-08-15 |
| v-wgh-01 | Tri-County Scale | South cluster plants | Weigh system support | Anywhere | No | Always on | 2025-06-14 |
| v-wgh-02 | Tri-County Scale | North cluster plants | Weigh system support | Anywhere | No | Always on | 2025-08-16 |
| v-wgh-03 | Tri-County Scale | All nine | Weigh system support | Anywhere | No | Always on | 2025-10-24 |
| v-wtr-01 | Altama Water Treatment | Macon, Dublin, Vidalia, Albany | Wastewater controls | Anywhere | No | Always on | 2025-10-09 |
| v-wtr-02 | Altama Water Treatment | Gainesville, Carrollton, Newberry | Wastewater controls | Anywhere | No | Always on | 2025-07-07 |
| v-wtr-03 | Altama Water Treatment | Gadsden, Eufaula | Wastewater controls | Anywhere | No | Always on | 2025-09-10 |
| Plant Engineering requirement PE-114: refrigeration support must be able to reach the ammonia controls within 30 minutes of an alarm, at any hour. |   |   |   |   |   |   |   |

**Sheet: Options**

| id | option | cost\_usd\_k | working\_days\_from\_approval | touches\_plant\_network | owner | comment |
|---|---|---|---|---|---|---|
| O-01 | Separate plant networks from each other and from the office | 1850 | 190 | Yes | Network Engineering | Design not started. Fiscal 2027 capital request. |
| O-02 | Second login factor on contractor VPN accounts | 36 | 5 | Yes | Network Engineering | Only where the VPN appliance supports it. |
| O-03 | Turn off standing contractor access. Accounts are switched on per visit, for a set time, and switched off again | 9 | 3 | No | Identity team | Directory change, all plants. |
| O-04 | Lock down hypervisor management: reachable only from one guarded jump host, remote shell off | 12 | 4 | Yes | Network Engineering | Both clusters. Tested in the lab in September. |
| O-05 | Round-the-clock monitoring and response by outside provider through 3 January | 88 | 7 | No | SOC | SOC is staffed 06:00 to 22:00 Monday to Friday, on call otherwise. Provider works from our queue and can disable and enable accounts. |
| O-06 | Endpoint agent from alert to block on plant servers | 0 | 10 | Yes | SOC | In February the block setting stopped the Vidalia label server for 5 hours. |
| O-07 | Backup copy that cannot be altered, held outside the domain | 118 | 15 | No | Infrastructure | Hardware is in stock at the reseller. Both clusters. |
| O-08 | Phishing simulation and refresher, all email users | 45 | 5 | No | HR and Security | Last run in April. Click rate 4.1%. |
| O-09 | Leak site and dark web monitoring subscription | 64 | 3 | No | Offensive Security | One year minimum. |
| O-10 | Ransomware drill with the nine plant managers, including shipping on hand-written labels | 14 | 8 | No | Plant Engineering | Can be done by video. Half a day each. |

**Sheet: Freeze**

| item | rule |
|---|---|
| Peak freeze, plant networks | Saturday 31 October 2026 00:01 to Sunday 3 January 2027 23:59 ET. Nothing that touches a plant network or a hypervisor cluster may change. |
| Exceptions | Signed by the COO, with 10 working days of notice. |
| Before the freeze | Network Engineering is two people until January and will carry one plant-network change at a time from start to finish. |
| Outside the freeze | Directory, monitoring, backup storage, training. |
| Issued by | Silvia Rose, Plant Engineering, 25 September 2026, ref PE-FRZ-26 |

## PoultryLine\_Weekly\_2026-09-15.pdf

[Open the file](inputs/PoultryLine_Weekly_2026-09-15.pdf) · PDF, 3 KB

```
POULTRY LINE WEEKLY   |   15 September 2026
Poultry Line Weekly, vol. 41 no. 37. Public edition.
1
Hackers have poultry in the crosshairs
Multiple intelligence firms warn of a fall campaign against processors
Poultry processors are being told to brace for a wave of cyberattacks timed to the holiday rush, with several security
firms and an industry group now pointing to the same Russian-speaking gang.
Quillon Threat Labs said this month that the gang, known as Pale Drover, has "set its sights" on US poultry. A second
firm has passed a similar warning to its clients, according to a person who has seen it. An industry sharing group sent
its own alert to members last week, two people familiar with the notice said. They asked not to be named because the
notice is not public.
"When three different outfits tell you the same thing, you'd better listen," said the head of security at one integrator,
who asked that his company not be named.
Postings naming poultry companies on criminal leak sites have jumped this summer, the same people said. One put
the count at more than four times last year's.
The stakes are easy to see. Plants cannot hold live birds for long, and a processor that cannot print a label cannot ship.
The holiday season brings whole-bird and deli orders that cannot be made up in January.
The gang is linked to Meridian, an extortion brand that has grown since officials took down its rival Cinderlock in
May. Officials have urged companies to add a second login step for contractors and to keep backups out of reach.
Some in the trade are skeptical. "We get a warning like this every fall," said a plant manager in Alabama. "What I
want to know is what to do on Monday."
Poultry Line Weekly is sent to 14,000 subscribers in processing, live production and allied trades.
```

## Purple\_team\_results\_FY26.xlsx

[Open the file](inputs/Purple_team_results_FY26.xlsx) · Excel workbook, 15 KB

**Sheet: Summary**

| Purple team results, fiscal 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Offensive Security, Echeconnee Foods. Updated 2 September 2026. Internal, restricted. |   |   |   |   |   |
| Environment | Tests in force | Prevented | Detected | Logged only | Missed |
| Corporate | 52 | 23 | 25 | 3 | 1 |
| Plant servers | 21 | 1 | 8 | 8 | 4 |
| Virtualization | 8 | 0 | 1 | 0 | 7 |
| Cloud and M365 | 12 | 4 | 6 | 2 | 0 |
| All | 93 | 28 | 40 | 13 | 12 |
| Coverage (prevented, detected or logged) | 87% |   |   |   |   |
| Coverage reported to the committee in July | 88% |   |   |   |   |
| Outcome terms |   |   |   |   |   |
| Prevented | Blocked by a control. No further progress. |   |   |   |   |
| Detected | An alert reached the SOC queue. |   |   |   |   |
| Logged only | A record existed somewhere. No alert was raised. |   |   |   |   |
| Missed | No record found. |   |   |   |   |
| Where a test was repeated, the earlier row shows the later test in superseded\_by and is left out of the counts above. |   |   |   |   |   |
| Technique numbers follow MITRE ATT&amp;CK v17. |   |   |   |   |   |

**Sheet: Tests**

| test\_id | run\_at\_ET | technique | technique\_name | procedure | environment | outcome | alert\_acknowledged\_min | superseded\_by | note |
|---|---|---|---|---|---|---|---|---|---|
| PT26-001 | 2026-02-02 09:00 | T1566.002 | Phishing: Spearphishing Link | Credential page, new domain | Corporate | Prevented |   |   |   |
| PT26-002 | 2026-02-02 10:00 | T1489 | Service Stop | Stop database service | Corporate | Detected | 17 |   |   |
| PT26-003 | 2026-02-02 11:00 | T1003.006 | DCSync | Replicate from workstation | Corporate | Detected | 7 |   |   |
| PT26-004 | 2026-02-02 12:45 | T1543.003 | Windows Service | New service | Corporate | Detected | 23 |   |   |
| PT26-005 | 2026-02-02 16:10 | T1204.002 | User Execution: Malicious File | Unsigned installer | Corporate | Prevented |   |   |   |
| PT26-006 | 2026-02-02 16:15 | T1046 | Network Service Discovery | Port sweep from office laptop | Corporate | Detected | 11 |   |   |
| PT26-007 | 2026-02-02 16:40 | T1059.003 | Windows Command Shell | Batch file discovery | Corporate | Detected | 18 |   |   |
| PT26-008 | 2026-02-03 10:30 | T1003.001 | OS Credential Dumping: LSASS Memory | Dump LSASS with renamed signed utility | Corporate | Prevented |   |   |   |
| PT26-009 | 2026-02-03 10:50 | T1021.004 | Remote Services: SSH | SSH from laptop to Linux web host | Corporate | Detected | 7 |   |   |
| PT26-010 | 2026-02-03 11:30 | T1550.002 | Pass the Hash | To file server | Corporate | Detected | 10 |   |   |
| PT26-011 | 2026-02-03 12:40 | T1567.002 | Exfiltration Over Web Service: Exfiltration to Cloud Storage | Rclone, 40 GB dummy data to cloud bucket | Corporate | Logged only |   | PT26-021 |   |
| PT26-012 | 2026-02-03 13:50 | T1566.004 | Phishing: Spearphishing Voice | Help desk password reset call | Corporate | Logged only |   |   |   |
| PT26-013 | 2026-02-03 15:30 | T1555.003 | Credentials from Web Browsers | Read saved browser passwords | Corporate | Missed |   | PT26-084 |   |
| PT26-014 | 2026-02-04 09:30 | T1133 | External Remote Services | VPN login with employee test account, no second factor offered | Corporate | Prevented |   |   |   |
| PT26-015 | 2026-02-04 11:15 | T1053.005 | Scheduled Task | Task as SYSTEM | Corporate | Detected | 5 |   |   |
| PT26-016 | 2026-02-04 13:10 | T1059.001 | PowerShell | Encoded download cradle | Corporate | Prevented |   |   |   |
| PT26-017 | 2026-02-04 14:00 | T1021.006 | Windows Remote Management | WinRM to server | Corporate | Detected | 11 |   |   |
| PT26-018 | 2026-02-05 10:10 | T1562.001 | Impair Defenses: Disable or Modify Tools | Stop endpoint agent service with local admin rights | Corporate | Prevented |   |   |   |
| PT26-019 | 2026-02-05 13:20 | T1547.001 | Registry Run Keys / Startup Folder | Run key | Corporate | Detected | 7 |   |   |
| PT26-020 | 2026-02-05 13:40 | T1482 | Domain Trust Discovery | nltest | Corporate | Detected | 26 |   |   |
| PT26-021 | 2026-02-05 16:10 | T1567.002 | Exfiltration Over Web Service: Exfiltration to Cloud Storage | Rclone, 40 GB dummy data to cloud bucket | Corporate | Prevented |   |   |   |
| PT26-022 | 2026-02-06 10:15 | T1021.002 | SMB/Windows Admin Shares | PsExec to peer laptop | Corporate | Prevented |   |   |   |
| PT26-023 | 2026-02-06 10:40 | T1087.002 | Domain Account Discovery | LDAP enumeration | Corporate | Detected | 15 |   |   |
| PT26-024 | 2026-02-06 10:50 | T1055.001 | DLL Injection | Inject into explorer | Corporate | Prevented |   |   |   |
| PT26-025 | 2026-02-06 15:30 | T1135 | Network Share Discovery | Share sweep | Corporate | Detected | 7 |   |   |
| PT26-026 | 2026-02-09 09:00 | T1071.001 | Web Protocols | HTTPS beacon | Corporate | Detected | 19 |   |   |
| PT26-027 | 2026-02-09 09:40 | T1566.002 | Phishing: Spearphishing Link | QR code in PDF | Corporate | Missed |   |   |   |
| PT26-028 | 2026-02-09 10:15 | T1218.005 | Mshta | Remote HTA | Corporate | Prevented |   |   |   |
| PT26-029 | 2026-02-09 10:40 | T1486 | Data Encrypted for Impact | Run ransomware simulator on office laptop | Corporate | Prevented |   |   |   |
| PT26-030 | 2026-02-09 11:00 | T1059.007 | JavaScript | Script from archive | Corporate | Prevented |   |   |   |
| PT26-031 | 2026-02-09 12:00 | T1068 | Exploitation for Privilege Escalation | Known vulnerable driver load | Corporate | Prevented |   |   |   |
| PT26-032 | 2026-02-09 15:45 | T1018 | Remote System Discovery | AD computer query | Corporate | Logged only |   |   |   |
| PT26-033 | 2026-02-10 09:45 | T1566.001 | Phishing: Spearphishing Attachment | Macro document | Corporate | Prevented |   |   |   |
| PT26-034 | 2026-02-10 10:30 | T1490 | Inhibit System Recovery | Delete volume shadow copies | Corporate | Prevented |   |   |   |
| PT26-035 | 2026-02-10 10:45 | T1105 | Ingress Tool Transfer | certutil download | Corporate | Prevented |   |   |   |
| PT26-036 | 2026-02-10 13:30 | T1548.002 | Bypass User Account Control | fodhelper | Corporate | Prevented |   |   |   |
| PT26-037 | 2026-02-10 15:15 | T1021.001 | Remote Services: Remote Desktop Protocol | RDP laptop to file server | Corporate | Detected | 15 |   |   |
| PT26-038 | 2026-02-10 16:20 | T1219 | Remote Access Tools | Install portable AnyDesk as standard user | Corporate | Detected | 12 |   |   |
| PT26-039 | 2026-02-11 09:00 | T1059.005 | Visual Basic | Script from temp folder | Corporate | Prevented |   |   |   |
| PT26-040 | 2026-02-11 09:00 | T1047 | Windows Management Instrumentation | Remote process create | Corporate | Detected | 23 |   |   |
| PT26-041 | 2026-02-11 12:20 | T1566.001 | Phishing: Spearphishing Attachment | ISO containing shortcut | Corporate | Prevented |   |   |   |
| PT26-042 | 2026-02-11 15:30 | T1055.012 | Process Hollowing | Hollow svchost | Corporate | Prevented |   |   |   |
| PT26-043 | 2026-02-11 16:10 | T1558.003 | Kerberoasting | Request service tickets, RC4 | Corporate | Detected | 6 |   |   |
| PT26-044 | 2026-02-11 16:45 | T1566.001 | Phishing: Spearphishing Attachment | HTML smuggling | Corporate | Detected | 9 |   |   |
| PT26-045 | 2026-02-12 10:20 | T1003.003 | NTDS | Copy ntds.dit through shadow copy | Corporate | Prevented |   |   |   |
| PT26-046 | 2026-02-12 14:00 | T1560.001 | Archive via Utility | Password-protected archive | Corporate | Logged only |   |   |   |
| PT26-047 | 2026-02-12 15:10 | T1048.003 | Exfiltration Over Unencrypted Non-C2 Protocol | FTP out | Corporate | Prevented |   |   |   |
| PT26-048 | 2026-02-12 15:30 | T1110.003 | Password Spraying | 60 accounts, slow | Corporate | Missed |   | PT26-078 |   |
| PT26-049 | 2026-02-12 16:10 | T1218.010 | Regsvr32 | Remote scriptlet | Corporate | Prevented |   |   |   |
| PT26-050 | 2026-02-13 09:20 | T1218.011 | Rundll32 | Run export from user folder | Corporate | Detected | 7 |   |   |
| PT26-051 | 2026-02-13 11:50 | T1071.004 | DNS | DNS tunnel | Corporate | Detected | 17 |   |   |
| PT26-052 | 2026-02-13 13:10 | T1041 | Exfiltration Over C2 Channel | 2 GB over HTTPS | Corporate | Detected | 16 |   |   |
| PT26-053 | 2026-02-13 15:50 | T1136.001 | Create Account: Local Account | New local admin | Corporate | Detected | 21 |   |   |
| PT26-054 | 2026-03-17 16:40 | T1018 | Remote System Discovery | AD computer query | Plant servers | Logged only |   |   |   |
| PT26-055 | 2026-03-18 09:30 | T1021.002 | SMB/Windows Admin Shares | PsExec between plant servers | Plant servers | Logged only |   |   |   |
| PT26-056 | 2026-03-19 11:40 | T1566.001 | Phishing: Spearphishing Attachment | Macro document on supervisor PC | Plant servers | Prevented |   |   |   |
| PT26-057 | 2026-03-19 12:10 | T1003.001 | OS Credential Dumping: LSASS Memory | Dump LSASS with renamed signed utility | Plant servers | Missed |   | PT26-094 |   |
| PT26-058 | 2026-03-20 14:20 | T1046 | Network Service Discovery | Port sweep of plant server VLAN from VPN pool address | Plant servers | Missed |   | PT26-091 |   |
| PT26-059 | 2026-03-20 16:20 | T1562.001 | Impair Defenses: Disable or Modify Tools | Stop endpoint agent service with local admin rights | Plant servers | Logged only |   | PT26-095 |   |

… (40 more rows in the original file)

**Sheet: Exercise windows**

| window | start\_ET | end\_ET | source\_hosts | source\_addresses | accounts\_used | comment |
|---|---|---|---|---|---|---|
| Wave 1, corporate | 2026-02-02 08:00 | 2026-02-13 17:00 | RT-OPS-01 | 10.40.77.10 | rt-user01, rt-adm01 |   |
| Wave 2, plants | 2026-03-16 08:00 | 2026-03-27 17:00 | RT-OPS-01, RT-OPS-02 | 10.40.77.10, 10.40.77.11 | rt-user01, rt-adm01 |   |
| Wave 3, cloud and virtualization | 2026-05-04 08:00 | 2026-05-15 17:00 | RT-OPS-02 | 10.40.77.11 | rt-cloud01, rt-adm02 |   |
| Wave 4, extortion crew emulation at plants | 2026-08-10 08:00 | 2026-08-21 17:00 | RT-OPS-01, RT-OPS-02, RT-OPS-03 | 10.40.77.10, 10.40.77.11, 10.40.77.12. VPN leg from lab line 192.0.2.250 | v-rt-test01, rt-adm02 | Called out to published indicators on purpose to see whether matching worked. |

## Quillon\_Pale\_Drover\_poultry\_2026-09-02.pdf

[Open the file](inputs/Quillon_Pale_Drover_poultry_2026-09-02.pdf) · PDF, 4 KB

```
QUILLON THREAT LABS   |   BLOG
Printed from the Quillon Threat Labs public blog. Posted 2 September 2026. 5 minute read.
1
Pale Drover sets its sights on American
poultry
Quillon Threat Labs, 2 September 2026
Ahead of the busiest eating season in the American calendar, one of the year's most active extortion crews
appears to be shopping for a bird. On 29 August our collection team picked up a post on a
Russian-language access market that points to Pale Drover turning its attention to US poultry.
Pale Drover (Larkmoor calls it HOLLOW WREN) made its name with the Cinderlock encryptor and has
been a Meridian customer since June. Food companies hate downtime. Poultry companies hate it most,
because the product is alive until it isn't. It is easy to see the appeal.
What we saw
The post went up at 19:14 UTC in the section where sellers offer logins to company networks. Translated
and lightly trimmed:
sell access. usa, food (birds). 9 plants, rev 3B+. southeast.
vpn, contractor acc, no 2fa, user rights, see servers from pool.
checked, works. price in pm. one hand.
"One hand" means a single buyer. The seller uses the name kolibri_77. Nine hours later the same name
reacted to a Meridian recruiting thread that Pale Drover members are known to read.
Why it matters
Put together, a seller with a poultry listing and an audience that includes Pale Drover tells us where the
crew is looking. With Thanksgiving orders about to land, poultry processors should assume they are on the
menu this fall. We expect a run of incidents in the sector before the end of the year.
Processors should brief executives now, review their exposure and rehearse a response. Quillon
customers can find matching detections in the portal.
Technical notes and limits
The kolibri_77 account was registered on 11 August 2026. It has no completed sales, no deposit with the
market's escrow service and no vouches. We approached the seller and had no answer. We have not
verified the access, and we have not identified the company described. The post was gone by 1
September. Listings disappear when they sell, when the seller thinks better of it and when moderators take
them down, and we don't know which happened here.
We have no second listing mentioning poultry, and no direct statement from Pale Drover about the sector.
About Quillon
Quillon Threat Labs is the research arm of Quillon Security, maker of Quillon Exposure Manager. Ask us
for a poultry sector exposure check, free through November.
You may quote this post with credit and a link.
```

## SFX\_Alert\_26-118.eml

[Open the file](inputs/SFX_Alert_26-118.eml) · email, 3 KB

```
From: SFX Watch Desk <watch@sfx-exchange.org>
To: Beverly Mills <beverly.mills@echeconneefoods.com>
Cc: Kai Vega <kai.vega@echeconneefoods.com>, Samir Lawson <samir.lawson@echeconneefoods.com>
Date: Wed, 09 Sep 2026 15:42:00 -0400
Subject: [TLP:AMBER+STRICT] SFX Alert 26-118: extortion crew focus on US poultry processors

TLP:AMBER+STRICT

SFX ALERT 26-118
Issued 9 September 2026

BOTTOM LINE
SFX assesses with high confidence that the crew tracked as SFX-C3 (HOLLOW WREN, Pale Drover) is preparing a campaign against US poultry processors for the fourth quarter. The assessment rests on two independent commercial sources and on recent member incidents.

SOURCES
[1] Commercial vendor publication, 2 September 2026. Access to a US poultry processor offered for sale. Vendor links the seller's audience to SFX-C3.
[2] Commercial vendor flash note LM-F-2291, 4 September 2026. Reports SFX-C3 interest in US poultry.
[3] Two members, both poultry, reported extortion intrusions in the last 60 days. One in Georgia, one in Arkansas. Neither member has agreed to wider release. In the Georgia case the crew was inside for 19 hours before encryption and the plant lost three shifts. The two cases have not been tied to SFX-C3 or to each other.

WHAT MEMBERS SHOULD DO
- Review contractor VPN accounts and look for logins from hosting providers.
- Confirm who answers alerts overnight and at weekends.
- Tell SFX about anything that matches the attached indicators.

INDICATOR CHANGES
Attached. Note the withdrawals. 203.0.113.64 was listed in 26-091 in error. It is a shared content delivery address used by thousands of ordinary websites.

NEXT UPDATE
When there is something new to say.

SFX Watch Desk
watch@sfx-exchange.org

[Attachments: SFX_26-118_indicators.csv]
```

## SFX\_extortion\_tracker\_2026-09\_revB.xlsx

[Open the file](inputs/SFX_extortion_tracker_2026-09_revB.xlsx) · Excel workbook, 34 KB

**Sheet: README**

- Southeast Food Sector Exchange (SFX)
- Food and agriculture extortion tracker, January 2025 to September 2026
- Release 2026-09 rev B, issued 6 October 2026 to member security contacts
- HANDLING
- Row-level data is TLP:AMBER+STRICT. It includes member reports.
- Totals, shares and medians covering five or more incidents may be released at TLP:GREEN, credited to SFX. Anything on fewer than five stays at TLP:AMBER+STRICT.
- WHAT A ROW IS
- One posting on an extortion (leak) site naming a United States food or agriculture organization. posted\_date is the day the posting appeared.
- victim\_ref stays with an organization for good. An organization can appear more than once because it was re-listed or because it was broken into again. est\_intrusion\_date is the first known access and belongs to the intrusion, not the posting.
- Re-listed victims carry the case detail of the original record.
- COVERAGE
- 19 leak sites were followed through February 2026. Collection moved to a new provider on 2 March 2026 and took in 15 more. Sites launched after that are added as they appear. See the Sites tab. Earlier postings on added sites were not back-filled.
- CASE DETAIL
- initial\_access, encrypt\_start\_local, hands\_on\_to\_encrypt\_h and cluster are filled only where a member, responder or insurer gave SFX a case report. Blank means no report.
- hands\_on\_to\_encrypt\_h runs from the first interactive activity inside the network to the start of encryption. Where an account was tried and then left alone, the idle time is not counted. Blank encryption fields on a case report mean data was stolen but nothing was encrypted.
- cluster SFX-C3 is the intrusion crew Larkmoor calls HOLLOW WREN and Quillon calls Pale Drover. Clusters are only assigned from case reports.
- POPULATION
- The Population tab is the SFX 2025 count of United States food and agriculture companies with more than 20 employees, by annual revenue.
- Questions: tracker@sfx-exchange.org

**Sheet: Incidents**

| record\_id | posted\_date | brand | site\_id | victim\_ref | sub\_sector | state | revenue\_band\_usd | est\_intrusion\_date | basis | initial\_access | encrypt\_start\_local | hands\_on\_to\_encrypt\_h | cluster |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SFX-2201 | 2025-01-04 | Brasswork | LS-05 | V-1870 | Red meat | IN | &lt;50M | 2024-12-03 | Posting only |   |   |   |   |
| SFX-2202 | 2025-01-05 | Corvid Team | LS-13 | V-1974 | Dairy | MN | 50-250M | 2024-12-06 | Posting only |   |   |   |   |
| SFX-2203 | 2025-01-06 | Drywell | LS-17 | V-1408 | Red meat | TX | &lt;50M | 2024-12-06 | Posting only |   |   |   |   |
| SFX-2204 | 2025-01-06 | Orpiment | LS-18 | V-1433 | Poultry | VA | &lt;50M | 2024-12-07 | Posting only |   |   |   |   |
| SFX-2205 | 2025-01-06 | Meridian | LS-02 | V-1484 | Red meat | MN | &lt;50M | 2024-12-21 | Posting only |   |   |   |   |
| SFX-2206 | 2025-01-10 | Cinderlock | LS-01 | V-1376 | Seafood | NC | &lt;50M | 2024-11-27 | Posting only |   |   |   |   |
| SFX-2207 | 2025-01-10 | Cinderlock | LS-01 | V-1413 | Grain &amp; milling | PA | 250M-1B | 2024-12-12 | Posting only |   |   |   |   |
| SFX-2208 | 2025-01-14 | Grayling | LS-09 | V-1891 | Produce | IL | 50-250M | 2024-12-06 | Posting only |   |   |   |   |
| SFX-2209 | 2025-01-15 | Cinderlock | LS-01 | V-1388 | Feed &amp; animal health | SC | 50-250M | 2024-12-16 | Posting only |   |   |   |   |
| SFX-2210 | 2025-01-16 | Drywell | LS-17 | V-1894 | Packaged foods | WA | &lt;50M | 2024-12-16 | Posting only |   |   |   |   |
| SFX-2211 | 2025-01-20 | Cinderlock | LS-01 | V-1442 | Poultry | MS | 50-250M | 2024-12-21 | Posting only |   |   |   |   |
| SFX-2212 | 2025-01-22 | Veinglass | LS-11 | V-1736 | Cold storage &amp; distribution | MN | &lt;50M | 2024-12-02 | Posting only |   |   |   |   |
| SFX-2213 | 2025-01-24 | Tallow | LS-10 | V-1893 | Produce | TN | &lt;50M | 2024-12-21 | Posting only |   |   |   |   |
| SFX-2214 | 2025-01-26 | Drywell | LS-17 | V-1121 | Produce | SC | &lt;50M | 2024-12-29 | Posting only |   |   |   |   |
| SFX-2215 | 2025-02-03 | Palisade9 | LS-07 | V-1567 | Cold storage &amp; distribution | WI | &lt;50M | 2024-12-21 | Posting only |   |   |   |   |
| SFX-2216 | 2025-02-04 | Corvid Team | LS-13 | V-1691 | Beverage | WI | &lt;50M | 2024-12-30 | Posting only |   |   |   |   |
| SFX-2217 | 2025-02-09 | Ostrakon | LS-03 | V-1119 | Dairy | NY | 250M-1B | 2024-12-19 | Posting only |   |   |   |   |
| SFX-2218 | 2025-02-09 | Hexmoor | LS-15 | V-1443 | Packaged foods | CA | &lt;50M | 2025-01-19 | Posting only |   |   |   |   |
| SFX-2219 | 2025-02-13 | Veinglass | LS-11 | V-1784 | Packaged foods | GA | &lt;50M | 2025-01-24 | Posting only |   |   |   |   |
| SFX-2220 | 2025-02-15 | Nulltide | LS-04 | V-1016 | Red meat | CA | 250M-1B | 2025-01-29 | Posting only |   |   |   |   |
| SFX-2221 | 2025-02-18 | Grayling | LS-09 | V-1494 | Packaged foods | TN | &lt;50M | 2025-01-07 | Case report | Edge device exploit | 2025-02-14 16:45 | 190 | Unassigned |
| SFX-2222 | 2025-02-24 | Blackdamp | LS-19 | V-1612 | Red meat | IL | 250M-1B | 2025-01-17 | Case report | Phishing | 2025-02-14 22:20 | 139 | Unassigned |
| SFX-2223 | 2025-02-26 | Palisade9 | LS-07 | V-1908 | Red meat | IL | 50-250M | 2025-01-16 | Case report | Valid account - third party | 2025-02-17 19:30 | 198 | Unassigned |
| SFX-2224 | 2025-03-05 | Brasswork | LS-05 | V-1647 | Red meat | CA | &lt;50M | 2025-01-27 | Posting only |   |   |   |   |
| SFX-2225 | 2025-03-05 | Cinderlock | LS-01 | V-1654 | Beverage | TX | 50-250M | 2025-02-17 | Case report | Valid account - third party | 2025-02-27 13:20 | 140 | SFX-C3 |
| SFX-2226 | 2025-03-09 | Drywell | LS-17 | V-1891 | Produce | IL | 50-250M | 2024-12-06 | Posting only |   |   |   |   |
| SFX-2227 | 2025-03-15 | Saltpan | LS-14 | V-1400 | Dairy | FL | &lt;50M | 2025-02-05 | Posting only |   |   |   |   |
| SFX-2228 | 2025-03-15 | Orpiment | LS-18 | V-1699 | Dairy | IA | 250M-1B | 2025-02-26 | Posting only |   |   |   |   |
| SFX-2229 | 2025-03-19 | Cinderlock | LS-01 | V-1478 | Dairy | PA | &gt;1B | 2025-02-01 | Case report | Valid account - third party | 2025-02-15 10:30 | 222 | SFX-C3 |
| SFX-2230 | 2025-03-20 | Ninth Ward | LS-12 | V-1350 | Beverage | TX | 50-250M | 2025-02-03 | Posting only |   |   |   |   |
| SFX-2231 | 2025-03-20 | Blackdamp | LS-19 | V-1366 | Dairy | PA | &lt;50M | 2025-02-16 | Case report | Phishing | 2025-02-28 00:40 | 263 | Unassigned |
| SFX-2232 | 2025-03-21 | Orpiment | LS-18 | V-1701 | Grain &amp; milling | NE | &lt;50M | 2025-02-13 | Posting only |   |   |   |   |
| SFX-2233 | 2025-03-21 | Cinderlock | LS-01 | V-1906 | Beverage | TX | 50-250M | 2025-02-12 | Case report | Valid account - employee VPN | 2025-02-22 11:05 | 113 | SFX-C3 |
| SFX-2234 | 2025-03-23 | Veinglass | LS-11 | V-1310 | Poultry | PA | 50-250M | 2025-02-09 | Posting only |   |   |   |   |
| SFX-2235 | 2025-03-23 | Cinderlock | LS-01 | V-1817 | Poultry | AL | &lt;50M | 2025-02-04 | Case report | Phishing |   |   | Unassigned |
| SFX-2236 | 2025-03-30 | Saltpan | LS-14 | V-1283 | Produce | OH | 250M-1B | 2025-03-05 | Posting only |   |   |   |   |
| SFX-2237 | 2025-03-31 | Saltpan | LS-14 | V-1949 | Red meat | WI | &lt;50M | 2025-03-11 | Posting only |   |   |   |   |
| SFX-2238 | 2025-04-01 | Nulltide | LS-04 | V-1930 | Produce | AL | 250M-1B | 2025-02-18 | Posting only |   |   |   |   |
| SFX-2239 | 2025-04-02 | Corvid Team | LS-13 | V-1189 | Dairy | AR | 50-250M | 2025-03-09 | Posting only |   |   |   |   |
| SFX-2240 | 2025-04-02 | Blackdamp | LS-19 | V-1677 | Red meat | ID | &lt;50M | 2025-02-21 | Posting only |   |   |   |   |
| SFX-2241 | 2025-04-04 | Cinderlock | LS-01 | V-1097 | Poultry | AL | &gt;1B | 2025-03-06 | Case report | Not determined | 2025-03-27 08:50 | 363 | Unassigned |
| SFX-2242 | 2025-04-05 | Veinglass | LS-11 | V-1452 | Grain &amp; milling | CA | &lt;50M | 2025-03-12 | Posting only |   |   |   |   |
| SFX-2243 | 2025-04-06 | Grayling | LS-09 | V-1021 | Grain &amp; milling | TX | 250M-1B | 2025-03-16 | Case report | Not determined | 2025-04-01 12:30 | 377 | Unassigned |
| SFX-2244 | 2025-04-07 | Cinderlock | LS-01 | V-1581 | Beverage | WI | &gt;1B | 2025-03-22 | Posting only |   |   |   |   |
| SFX-2245 | 2025-04-09 | Tallow | LS-10 | V-1306 | Packaged foods | TX | &lt;50M | 2025-03-02 | Posting only |   |   |   |   |
| SFX-2246 | 2025-04-12 | Drywell | LS-17 | V-1348 | Beverage | IL | 50-250M | 2025-03-23 | Posting only |   |   |   |   |
| SFX-2247 | 2025-04-15 | Ninth Ward | LS-12 | V-1289 | Dairy | MS | 50-250M | 2025-02-27 | Case report | Phishing | 2025-04-03 23:50 | 248 | Unassigned |
| SFX-2248 | 2025-04-25 | Veinglass | LS-11 | V-1284 | Produce | TX | 50-250M | 2025-03-06 | Posting only |   |   |   |   |
| SFX-2249 | 2025-04-25 | Cinderlock | LS-01 | V-1657 | Poultry | MS | 50-250M | 2025-03-22 | Posting only |   |   |   |   |
| SFX-2250 | 2025-04-25 | Kestrel Locker | LS-08 | V-1813 | Packaged foods | SC | &lt;50M | 2025-04-06 | Case report | Edge device exploit | 2025-04-13 07:50 | 155 | Unassigned |
| SFX-2251 | 2025-04-28 | Cinderlock | LS-01 | V-1791 | Produce | NY | 50-250M | 2025-04-02 | Case report | Phishing |   |   | Unassigned |
| SFX-2252 | 2025-04-28 | Redfen | LS-06 | V-1953 | Packaged foods | NY | 50-250M | 2025-03-13 | Posting only |   |   |   |   |
| SFX-2253 | 2025-05-02 | Blackdamp | LS-19 | V-1639 | Produce | WI | 50-250M | 2025-04-02 | Case report | Valid account - employee VPN | 2025-04-28 15:40 | 63 | Unassigned |
| SFX-2254 | 2025-05-06 | Kestrel Locker | LS-08 | V-1536 | Grain &amp; milling | AL | &lt;50M | 2025-04-02 | Case report | Valid account - third party | 2025-04-10 23:45 | 64 | Unassigned |
| SFX-2255 | 2025-05-10 | Kestrel Locker | LS-08 | V-1472 | Produce | WI | &lt;50M | 2025-04-02 | Case report | Phishing | 2025-04-10 04:20 | 97 | Unassigned |
| SFX-2256 | 2025-05-12 | Drywell | LS-17 | V-1399 | Cold storage &amp; distribution | OH | 250M-1B | 2025-04-13 | Case report | Edge device exploit | 2025-05-06 21:30 | 469 | Unassigned |
| SFX-2257 | 2025-05-19 | Ninth Ward | LS-12 | V-1487 | Beverage | IA | 50-250M | 2025-04-15 | Posting only |   |   |   |   |
| SFX-2258 | 2025-05-20 | Blackdamp | LS-19 | V-1953 | Packaged foods | NY | 50-250M | 2025-03-13 | Posting only |   |   |   |   |
| SFX-2259 | 2025-05-23 | Nulltide | LS-04 | V-1321 | Dairy | GA | &lt;50M | 2025-04-21 | Posting only |   |   |   |   |

… (314 more rows in the original file)

**Sheet: Sites**

| site\_id | brand | first\_active | first\_tracked | status | note |
|---|---|---|---|---|---|
| LS-01 | Cinderlock | 2024-02-17 | 2024-04-03 | Seized 12 May 2026 | Domain and servers seized. No postings since. |
| LS-02 | Meridian | 2023-03-31 | 2024-03-10 | Active | Took on former Cinderlock crews from June 2026. Re-lists earlier Cinderlock victims under its own name. |
| LS-03 | Ostrakon | 2024-06-10 | 2024-08-06 | Active |   |
| LS-04 | Nulltide | 2023-05-31 | 2024-02-22 | Active |   |
| LS-05 | Brasswork | 2023-10-16 | 2024-04-18 | Active |   |
| LS-06 | Redfen | 2023-07-22 | 2024-05-24 | Active |   |
| LS-07 | Palisade9 | 2023-02-05 | 2024-06-23 | Active |   |
| LS-08 | Kestrel Locker | 2023-06-27 | 2024-08-02 | Active |   |
| LS-09 | Grayling | 2023-09-07 | 2024-03-19 | Active |   |
| LS-10 | Tallow | 2024-05-21 | 2024-06-19 | Active |   |
| LS-11 | Veinglass | 2023-12-07 | 2024-06-03 | Active |   |
| LS-12 | Ninth Ward | 2023-12-20 | 2024-03-31 | Active |   |
| LS-13 | Corvid Team | 2023-11-11 | 2024-06-17 | Dormant since Nov 2025 |   |
| LS-14 | Saltpan | 2023-07-07 | 2024-02-06 | Active |   |
| LS-15 | Hexmoor | 2023-10-22 | 2024-03-23 | Active |   |
| LS-16 | Lastlight | 2024-06-23 | 2024-08-06 | Active |   |
| LS-17 | Drywell | 2024-04-18 | 2024-05-10 | Active |   |
| LS-18 | Orpiment | 2023-01-18 | 2024-06-18 | Active |   |
| LS-19 | Blackdamp | 2024-02-16 | 2024-05-28 | Active |   |
| LS-20 | Fallowgate | 2025-05-06 | 2026-03-02 | Active |   |
| LS-21 | Tinderbox | 2025-05-21 | 2026-03-02 | Active |   |
| LS-22 | Morrow | 2025-05-19 | 2026-03-02 | Active |   |
| LS-23 | Cold Lantern | 2025-05-23 | 2026-03-02 | Active |   |
| LS-24 | Stillwater Team | 2024-10-16 | 2026-03-02 | Active |   |
| LS-25 | Nightjar | 2024-12-25 | 2026-03-02 | Active |   |
| LS-26 | Pumice | 2025-05-03 | 2026-03-02 | Active |   |
| LS-27 | Quarrel | 2024-03-05 | 2026-03-02 | Active |   |
| LS-28 | Underkeel | 2024-10-11 | 2026-03-02 | Active |   |
| LS-29 | Wexel | 2024-10-09 | 2026-03-02 | Active |   |
| LS-30 | Sable Court | 2025-04-05 | 2026-03-02 | Active |   |
| LS-31 | Lockjaw | 2024-11-16 | 2026-03-02 | Active |   |
| LS-32 | Rimefall | 2024-04-28 | 2026-03-02 | Active |   |
| LS-33 | Thornback | 2025-04-20 | 2026-03-02 | Active |   |
| LS-34 | Vesper | 2024-11-18 | 2026-03-02 | Active |   |
| LS-35 | Copperhead Data | 2026-07-06 | 2026-07-10 | Active |   |
| LS-36 | Ironbark | 2026-05-27 | 2026-05-31 | Active |   |

**Sheet: Population**

| sub\_sector | &lt;50M | 50-250M | 250M-1B | &gt;1B | total |
|---|---|---|---|---|---|
| Poultry | 118 | 56 | 26 | 14 | 214 |
| Red meat | 142 | 61 | 27 | 17 | 247 |
| Dairy | 158 | 72 | 29 | 16 | 275 |
| Produce | 231 | 84 | 19 | 7 | 341 |
| Grain &amp; milling | 129 | 58 | 24 | 15 | 226 |
| Beverage | 214 | 78 | 31 | 18 | 341 |
| Packaged foods | 198 | 96 | 44 | 26 | 364 |
| Feed &amp; animal health | 96 | 41 | 13 | 6 | 156 |
| Cold storage &amp; distribution | 38 | 20 | 8 | 5 | 71 |
| Seafood | 31 | 11 | 5 | 2 | 49 |
| All sub-sectors | 1355 | 577 | 226 | 126 | 2284 |

## SOC\_indicator\_matches\_2026-07-01\_2026-09-30.csv

[Open the file](inputs/SOC_indicator_matches_2026-07-01_2026-09-30.csv) · CSV table, 163 KB

| match\_id | time\_utc | sensor | indicator\_type | indicator | source | indicator\_added | src | dst | host | action | detail | disposition | analyst\_note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M-88001 | 2026-07-01T12:42:05Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.22.23.185 | 203.0.113.64 | ECF-DT4536 | allowed |   | Unreviewed | ordinary web browsing |
| M-88002 | 2026-07-01T13:27:23Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.20.30.103 | 203.0.113.64 | ECF-LT6989 | allowed |   | Closed - benign |   |
| M-88003 | 2026-07-01T14:20:19Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.14.14.162 | 203.0.113.64 | ECF-DT6714 | allowed |   | Closed - benign |   |
| M-88004 | 2026-07-01T14:37:26Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.14.10.92 | 203.0.113.64 | ECF-DT3277 | allowed |   | Unreviewed |   |
| M-88005 | 2026-07-01T14:52:58Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.22.31.191 | 203.0.113.64 | ECF-LT6778 | allowed |   | Unreviewed | content delivery address |
| M-88006 | 2026-07-01T16:49:50Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.14.18.188 | 203.0.113.64 | ECF-DT5854 | allowed |   | Closed - benign |   |
| M-88007 | 2026-07-01T18:11:57Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.12.21.128 | 203.0.113.64 | ECF-DT1746 | allowed |   | Closed - benign |   |
| M-88008 | 2026-07-01T18:22:01Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.22.31.119 | 203.0.113.64 | ECF-LT1207 | allowed |   | Unreviewed |   |
| M-88009 | 2026-07-01T18:23:32Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.12.21.40 | 203.0.113.64 | ECF-LT1880 | allowed |   | Unreviewed |   |
| M-88010 | 2026-07-01T19:12:08Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.31.11.169 | 203.0.113.64 | ECF-LT3421 | allowed |   | Unreviewed | ordinary web browsing |
| M-88011 | 2026-07-01T19:27:23Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.14.31.172 | 203.0.113.64 | ECF-DT1477 | allowed |   | Unreviewed | content delivery address |
| M-88012 | 2026-07-01T20:56:55Z | dns | domain | relay-us4.net.anydesk.com | ICFP 26-07 | 2026-07-28 | 10.16.4.33 | - | HD-36 | allowed |   | Unreviewed |   |
| M-88013 | 2026-07-01T22:18:55Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.14.37.90 | 203.0.113.64 | ECF-LT3804 | allowed |   | Unreviewed |   |
| M-88014 | 2026-07-01T22:47:44Z | dns | domain | relay-us4.net.anydesk.com | ICFP 26-07 | 2026-07-28 | 10.16.4.48 | - | HD-28 | allowed |   | Unreviewed | approved tool |
| M-88015 | 2026-07-02T12:41:05Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.20.27.194 | 203.0.113.64 | ECF-DT3764 | allowed |   | Closed - benign |   |
| M-88016 | 2026-07-02T12:44:01Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.20.4.85 | 203.0.113.64 | ECF-DT6262 | allowed |   | Unreviewed |   |
| M-88017 | 2026-07-02T13:07:36Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.22.27.170 | 203.0.113.64 | ECF-LT6010 | allowed |   | Unreviewed |   |
| M-88018 | 2026-07-02T13:43:41Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.12.26.165 | 203.0.113.64 | ECF-LT6253 | allowed |   | Unreviewed | ordinary web browsing |
| M-88019 | 2026-07-02T13:45:52Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.22.12.26 | 203.0.113.64 | ECF-LT7390 | allowed |   | Unreviewed |   |
| M-88020 | 2026-07-02T14:06:03Z | dns | domain | relay-us4.net.anydesk.com | ICFP 26-07 | 2026-07-28 | 10.16.4.23 | - | HD-19 | allowed |   | Unreviewed |   |
| M-88021 | 2026-07-02T14:12:20Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.22.31.91 | 203.0.113.64 | ECF-LT5732 | allowed |   | Closed - benign |   |
| M-88022 | 2026-07-02T15:22:27Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.14.16.139 | 203.0.113.64 | ECF-DT2090 | allowed |   | Unreviewed |   |
| M-88023 | 2026-07-02T16:46:14Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.12.9.56 | 203.0.113.64 | ECF-LT2579 | allowed |   | Unreviewed |   |
| M-88024 | 2026-07-02T16:55:01Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.12.40.198 | 203.0.113.64 | ECF-DT3174 | allowed |   | Unreviewed | ordinary web browsing |
| M-88025 | 2026-07-02T19:07:59Z | dns | domain | relay-us4.net.anydesk.com | ICFP 26-07 | 2026-07-28 | 10.16.4.32 | - | HD-25 | allowed |   | Closed - benign |   |
| M-88026 | 2026-07-02T20:00:36Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.20.3.135 | 203.0.113.64 | ECF-DT1006 | allowed |   | Unreviewed |   |
| M-88027 | 2026-07-02T20:09:12Z | dns | domain | relay-us4.net.anydesk.com | ICFP 26-07 | 2026-07-28 | 10.16.4.57 | - | HD-22 | allowed |   | Unreviewed | approved tool |
| M-88028 | 2026-07-02T20:28:20Z | dns | domain | relay-us4.net.anydesk.com | ICFP 26-07 | 2026-07-28 | 10.16.4.35 | - | HD-35 | allowed |   | Closed - benign |   |
| M-88029 | 2026-07-02T21:20:05Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.14.30.66 | 203.0.113.64 | ECF-LT4398 | allowed |   | Closed - benign | ordinary web browsing |
| M-88030 | 2026-07-02T22:17:10Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.20.4.240 | 203.0.113.64 | ECF-LT5502 | allowed |   | Closed - benign |   |
| M-88031 | 2026-07-02T22:34:56Z | dns | domain | relay-us4.net.anydesk.com | ICFP 26-07 | 2026-07-28 | 10.16.4.27 | - | HD-29 | allowed |   | Closed - benign |   |
| M-88032 | 2026-07-02T22:54:58Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.22.36.169 | 203.0.113.64 | ECF-DT3757 | allowed |   | Unreviewed |   |
| M-88033 | 2026-07-03T11:53:01Z | vpn | ip | 192.0.2.17 | SFX 26-091 | 2026-06-30 | 192.0.2.17 | GAI-VPN-01 | - | login failed | unknown user support | Unreviewed |   |
| M-88034 | 2026-07-03T12:44:47Z | dns | domain | relay-us4.net.anydesk.com | ICFP 26-07 | 2026-07-28 | 10.16.4.39 | - | HD-38 | allowed |   | Closed - benign | approved tool |
| M-88035 | 2026-07-03T14:06:01Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.12.5.151 | 203.0.113.64 | ECF-LT1287 | allowed |   | Closed - benign |   |
| M-88036 | 2026-07-03T15:14:10Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.20.24.74 | 203.0.113.64 | ECF-LT4293 | allowed |   | Closed - benign |   |
| M-88037 | 2026-07-03T16:57:32Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.20.9.124 | 203.0.113.64 | ECF-LT7932 | allowed |   | Unreviewed |   |
| M-88038 | 2026-07-03T17:47:11Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.22.38.131 | 203.0.113.64 | ECF-LT4608 | allowed |   | Unreviewed |   |
| M-88039 | 2026-07-03T18:23:49Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.31.39.12 | 203.0.113.64 | ECF-DT1194 | allowed |   | Unreviewed |   |
| M-88040 | 2026-07-03T18:32:56Z | vpn | ip | 192.0.2.139 | SFX 26-091 | 2026-06-30 | 192.0.2.139 | GAI-VPN-01 | - | login failed | unknown user test | Unreviewed |   |
| M-88041 | 2026-07-03T19:16:16Z | dns | domain | relay-us4.net.anydesk.com | ICFP 26-07 | 2026-07-28 | 10.16.4.29 | - | HD-23 | allowed |   | Unreviewed |   |
| M-88042 | 2026-07-03T19:42:33Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.14.18.164 | 203.0.113.64 | ECF-DT5471 | allowed |   | Unreviewed |   |
| M-88043 | 2026-07-03T19:59:59Z | dns | domain | relay-us4.net.anydesk.com | ICFP 26-07 | 2026-07-28 | 10.16.4.28 | - | HD-15 | allowed |   | Unreviewed | approved tool |
| M-88044 | 2026-07-03T20:03:02Z | dns | domain | relay-us4.net.anydesk.com | ICFP 26-07 | 2026-07-28 | 10.16.4.20 | - | HD-17 | allowed |   | Unreviewed |   |
| M-88045 | 2026-07-03T21:35:39Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.12.4.53 | 203.0.113.64 | ECF-LT3993 | allowed |   | Unreviewed |   |
| M-88046 | 2026-07-03T22:04:34Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.31.37.97 | 203.0.113.64 | ECF-DT2197 | allowed |   | Unreviewed |   |
| M-88047 | 2026-07-04T08:10:45Z | vpn | ip | 192.0.2.17 | SFX 26-091 | 2026-06-30 | 192.0.2.17 | MAC-VPN-01 | - | login failed | unknown user test | Closed - blocked |   |
| M-88048 | 2026-07-06T13:06:29Z | dns | domain | relay-us4.net.anydesk.com | ICFP 26-07 | 2026-07-28 | 10.16.4.42 | - | HD-21 | allowed |   | Unreviewed | help desk session |
| M-88049 | 2026-07-06T13:08:51Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.31.40.212 | 203.0.113.64 | ECF-LT3465 | allowed |   | Unreviewed |   |
| M-88050 | 2026-07-06T14:24:30Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.31.33.160 | 203.0.113.64 | ECF-LT1999 | allowed |   | Unreviewed |   |
| M-88051 | 2026-07-06T16:10:20Z | dns | domain | relay-us4.net.anydesk.com | ICFP 26-07 | 2026-07-28 | 10.16.4.51 | - | HD-16 | allowed |   | Unreviewed |   |
| M-88052 | 2026-07-06T16:17:21Z | dns | domain | relay-us4.net.anydesk.com | ICFP 26-07 | 2026-07-28 | 10.16.4.25 | - | HD-17 | allowed |   | Unreviewed | help desk session |
| M-88053 | 2026-07-06T18:05:17Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.20.19.115 | 203.0.113.64 | ECF-DT4990 | allowed |   | Unreviewed |   |
| M-88054 | 2026-07-06T18:25:01Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.20.30.135 | 203.0.113.64 | ECF-DT6096 | allowed |   | Unreviewed | ordinary web browsing |
| M-88055 | 2026-07-06T18:54:40Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.20.18.215 | 203.0.113.64 | ECF-LT1254 | allowed |   | Unreviewed |   |
| M-88056 | 2026-07-06T20:02:14Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.12.18.224 | 203.0.113.64 | ECF-LT1679 | allowed |   | Unreviewed |   |
| M-88057 | 2026-07-06T20:22:10Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.20.14.78 | 203.0.113.64 | ECF-LT5031 | allowed |   | Unreviewed | content delivery address |
| M-88058 | 2026-07-06T21:31:22Z | dns | domain | relay-us4.net.anydesk.com | ICFP 26-07 | 2026-07-28 | 10.16.4.42 | - | HD-14 | allowed |   | Unreviewed | approved tool |
| M-88059 | 2026-07-06T21:40:44Z | web proxy | ip | 203.0.113.64 | SFX 26-091 | 2026-06-30 | 10.22.28.150 | 203.0.113.64 | ECF-DT4664 | allowed |   | Unreviewed |   |

… (1,119 more rows in the original file)
