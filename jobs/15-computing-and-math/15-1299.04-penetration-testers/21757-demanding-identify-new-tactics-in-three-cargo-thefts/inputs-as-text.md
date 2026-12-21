# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Call\_notes\_missing\_loads.docx

[Open the file](inputs/Call_notes_missing_loads.docx) · Word document, 38 KB

#### Call notes, missing loads

Tammy Montgomery, Saucon Ridge Logistics. Typed up from my pad, Feb 18 to Mar 16. Times are whatever the person told me.

| Load       | Carrier        | Pickup     | To           | Goods         | Value     |
|------------|----------------|------------|--------------|---------------|-----------|
| SR26-10633 | Kistler Valley | Tue Feb 17 | Groveport OH | Energy drinks | \$146,200 |
| SR26-10729 | Stony Run      | Wed Feb 25 | Leetsdale PA | Detergent     | \$88,900  |
| SR26-10905 | Mahoning Creek | Tue Mar 10 | Charlotte NC | Cosmetics     | \$312,400 |

##### Joyce Simmons, our track and trace, Feb 18 and Mar 11

Both the Groveport load and the Charlotte load tracked fine the whole way. No gaps. Normal speeds, a fuel stop, a break. At bedtime on the 17th she had the Groveport truck sitting in eastern Ohio and thought nothing of it. System marked both arrived. Then the consignees called to ask where their freight was.

Stony Run was different. Three or four pings and then nothing, and the driver cell went straight to voicemail. She flagged it inside two hours.

She does not call the carrier when tracking looks good. I have asked her to start.

##### Tuan Dubois, our carrier rep, Feb 19 and Mar 12

Anything declared at \$100,000 or up gets a call back to the number on file before the rate con goes out. He did it for Kistler Valley and for Mahoning Creek. Both times a man answered with the company name and had the load number, the MC and the truck without being asked twice. He says he would do the same again.

Stony Run was under the line so no call. They haul for us most weeks.

##### Ruben Harvey, dispatcher, Kistler Valley, Feb 20

Never booked it, never heard of the driver. Truck 219 is not theirs. Phones were working all day on the 17th, he was on them.

He did have one of our guys call the week before about a load he had not booked either. Figured somebody typed the wrong carrier.

They changed the dispatch Microsoft password and the Waybridge password on the 19th and he thinks that is the end of it. Millrace looks after their computers and logs in to fix things when he calls them. Nothing strange on the screens.

##### Elizabeth, NJ police, Feb 20

Trailer from the Groveport load was tagged at 11:50 p.m. on Tuesday the 17th on a side street off North Avenue East. Doors open, empty. Incident number to follow.

##### Gloria Patterson, owner, Stony Run, Feb 27

She opened a rate confirmation on the 20th that wanted a viewer. The following Tuesday, after supper, she walked past the office and saw the mouse moving on its own. Her nephew told her it was an update.

Sven from Parkland took that computer off the network on the 26th.

##### Bruce Guzman, operations, Mahoning Creek, Mar 13

Same story as Ruben. No booking, not his truck, not his driver. He was covering the desk on the morning of the 10th and the phone rang normally. Took several calls himself. Nobody from Saucon Ridge called, he is certain.

Their phone box is in the closet behind the shop and predates him. Parkland put their software on three of the computers on the 12th. He has eight.

##### Sven Carlson, Parkland Managed IT, Mar 16

Sent his write-up. He is comfortable it is one thing and that it is the remote software. Happy to come to the meeting.

## HFS\_procedure\_register.xlsx

[Open the file](inputs/HFS_procedure_register.xlsx) · Excel workbook, 16 KB

**Sheet: How we use this**

| Adversary procedure register |   |
|---|---|
| Hokendauqua Freight Systems, Offensive Security. Owner: Sergio Nichols. Internal; entries may be given to customers, with no customer or carrier named in them. |   |
| One entry per procedure. Not one per case, not one per tool. |   |
| Anything we look at in a case gets one of these labels: |   |
| NEW PROCEDURE | Not described here or in public reporting, and whatever catches its nearest relative on this list does not catch it. Name the relative and say why its check misses. |
| VARIANT | Already here with a different tool, lure, address or setting. The existing check still works. Amend the entry. |
| KNOWN | Already here as written. |
| GAP | Documented in public before now, missing from this list. Add it and say where it was described. We do not call it new. |
| NOT HOSTILE | Looked odd, turned out to be ordinary business. Say what it was. |
| OPEN | Cannot be settled from what we hold. Say what would settle it. |
| ATT&amp;CK: Enterprise v18 unless marked. If nothing fits, write that and give the nearest. Do not stretch an ID to fill the box. |   |
| What catches it: something a colleague could run without asking you. Run it on everything in hand before it goes in, the quiet customers too, and write down hits, misses and false alarms. |   |
| No group names. Say how sure you are and what you would expect to see if you were wrong. |   |
| Last full review: 6 February 2026 (SN, RC) |   |

**Sheet: Register**

| ID | Added | Phase | Short name | How it is done | ATT&amp;CK | Where seen | Source | What catches it | Last reviewed |
|---|---|---|---|---|---|---|---|---|---|
| R-001 | 2023-02 | Access | Proxy login page | Victim signs in through a look-alike page that relays to the real one; session cookie is kept and replayed. | T1557, T1539 | Customers, several | Public; our cases | Sign-in from new ASN within minutes of a mail click; token replay alert | 2026-02 |
| R-002 | 2023-02 | Access | MFA push flood | Repeated push prompts until the user accepts. | T1621 | Customers, 2 | Public | More than 5 denied prompts in 10 min | 2026-02 |
| R-003 | 2023-02 | Access | Consent to rogue app | User is sent to a genuine consent screen for an attacker-registered app that asks for mail and file scopes. | T1528 | 1 brokerage | Public | New service principal with Mail.\* scopes; consent by non-admin | 2025-11 |
| R-004 | 2023-02 | Access | Password spray, rotating addresses | A few guesses per account from rented or shared exits, low and slow. | T1110.003 | All tenants, weekly | Our logs | Failures across more than 4 accounts per address per hour | 2025-08 |
| R-005 | 2023-02 | Access | Stuffed carrier-portal logins | Leaked e-mail and password pairs tried against TMS and load-board portals. | T1110.004 | Portal, continuous | Our logs | Portal lockouts; failed login ratio | 2026-02 |
| R-006 | 2023-03 | Access | Help-desk vishing | Caller poses as staff member and talks help desk into a password or MFA reset. | T1566.004 | 1 shipper | Public | Reset followed by first sign-in from new device same day | 2026-02 |
| R-007 | 2023-03 | Access | SIM swap for text codes | Mobile number moved to attacker SIM; text codes follow. | T1451 (Mobile) | Owner-operators | Public | Carrier port notice; move portal codes off SMS | 2025-08 |
| R-008 | 2023-03 | Access | QR code in PDF | Link hidden as a QR code so it opens on a personal phone. | T1566.001 | 2 customers | Public | Mail gateway QR decode | 2025-11 |
| R-009 | 2023-03 | Access | HTML attachment builds file locally | Script in an HTML attachment assembles the archive in the browser. | T1027.006 | 1 customer | Public | Browser writes archive with no download URL | 2026-02 |
| R-010 | 2023-03 | Access | Macro rate confirmation | Rate con as .docm or .xlsm with macro loader. | T1566.001, T1204.002 | Customers, 3 | Public; our cases | Office spawning script host | 2026-02 |
| R-011 | 2023-04 | Access | Disk image with shortcut | ISO or IMG holding a .lnk to dodge mark-of-the-web. | T1553.005 | 1 customer | Public | Mount event then .lnk child process | 2025-08 |
| R-012 | 2023-04 | Access | Poisoned search result | Fake ELD or fuel-card login page pushed up search results. | T1608.006 | Owner-operators | Public | New domain in web log for a vendor we know | 2025-08 |
| R-013 | 2023-04 | Access | Malvertised installer | Paid ad leads to trojanised PDF tool. | T1583.008 | 1 customer | Public | Unsigned installer from a domain under 30 days old | 2025-08 |
| R-014 | 2023-05 | Access | Reply inside a real thread | Compromised broker mailbox answers an existing load thread with a link or attachment. | T1586.002, T1566.002 | Customers, 6 | Our cases | Reply-to mismatch; link domain not seen in the thread before | 2026-02 |
| R-015 | 2023-05 | Access | Look-alike broker domain | One-letter variant of a broker domain used for setup packets. | T1583.001 | Customers, many | Our cases | Edit-distance check on sender domains | 2026-02 |
| R-016 | 2024-11 | Access | Paste-and-run prompt | Fake CAPTCHA or error tells the user to paste a command into Run. | T1204.004 | 2 customers | Public | Run dialog followed by script host with a URL | 2026-02 |
| R-017 | 2023-05 | Access | VPN box exploit | Unpatched edge appliance exploited for a session or shell. | T1190 | 1 shipper | Public | Patch state; new admin account on appliance | 2025-08 |
| R-018 | 2023-05 | Access | VPN with no second factor | Valid password on a VPN that never asks for a second factor. | T1133, T1078 | 2 customers | Pen tests | VPN login from new ASN | 2026-02 |
| R-019 | 2023-06 | Access | Through the IT supplier | Supplier's remote admin account used against its customers. | T1199 | 1 carrier | Public | Supplier account outside supplier address range | 2026-02 |
| R-020 | 2023-06 | Access | Voicemail default PIN | Mailbox PIN left at default, messages and codes read. | no clean match | Pen tests | Pen tests | PIN age and default-PIN report | 2026-02 |
| R-021 | 2025-01 | Access | Teams message from fake IT | External tenant chats the user as IT support and asks to share the screen. | T1566.003 | 1 customer | Public | First-contact external chat with a display name like ours | 2026-02 |
| R-022 | 2023-06 | Access | Rogue Wi-Fi at truck stop | Open SSID cloned; portal logins captured. | T1557.004 | Drivers | Pen tests | None in place | 2025-11 |
| R-023 | 2023-06 | Persist | Hidden inbox rule | Rule moves or deletes security and booking mail, often to RSS or Archive, marked read. Rule name is a dot or one letter. | T1564.008 | Customers, 9 | Our cases | New-InboxRule with delete or move plus mark-read; short name | 2026-02 |
| R-024 | 2023-06 | Persist | Auto-forward to outside mailbox | Mailbox or rule forwards all mail to an external address. | T1114.003 | Customers, 4 | Our cases | Forwarding SMTP address set; outbound auto-forward block | 2025-11 |
| R-025 | 2023-06 | Persist | Extra MFA method | Attacker's phone or app added as a second method. | T1556.006 | Customers, 3 | Our cases | Security info registered within 24 h of risky sign-in | 2025-08 |
| R-026 | 2023-07 | Persist | Secret added to existing app | New client secret on a legitimate app registration. | T1098.001 | None yet | Public | Credential added to service principal | 2025-08 |
| R-027 | 2024-03 | Persist | Integration key left in a SaaS tenant | After portal takeover the intruder creates an integration user, API key or feed credential. It outlives the password reset. | T1098.001 | 1 shipper, 1 carrier | Our cases | List keys created between first bad login and reset; revoke them all | 2025-08 |
| R-028 | 2023-07 | Persist | Remote tool as a service | Signed remote-support client set to start with Windows, reports to attacker's relay. | T1219 | Customers, 5 | Public; our cases | Remote tool whose relay host is not the customer's IT supplier | 2025-08 |
| R-029 | 2023-07 | Persist | Second remote tool as spare | A different remote tool is dropped through the first. | T1219 | Customers, 2 | Public | More than one remote tool on a host | 2025-08 |
| R-031 | 2023-07 | Persist | Scheduled task | Task with vendor-like name runs loader. | T1053.005 | 1 customer | Public | New task with script action | 2026-02 |
| R-032 | 2023-07 | Persist | Run key | Loader in user Run key. | T1547.001 | 1 customer | Public | Run key pointing at user profile | 2025-11 |
| R-033 | 2023-07 | Persist | WMI subscription | Permanent event consumer runs a script. | T1546.003 | None yet | Public | Sysmon 19-21 | 2026-02 |
| R-034 | 2023-08 | Credential | Browser password dump | Utility or stealer reads saved passwords from the browser. | T1555.003 | Customers, 4 | Our cases | Known utility names; non-browser read of Login Data | 2026-02 |
| R-035 | 2023-08 | Credential | Stealer cookie log | Purchased session cookies replayed. | T1539 | Customers, 2 | Public | Same session, new ASN | 2026-02 |
| R-036 | 2023-08 | Credential | LSASS read | Memory of LSASS read or dumped. | T1003.001 | 1 shipper | Pen tests | Credential Guard; LSASS access alert | 2025-08 |
| R-037 | 2023-08 | Credential | Kerberoast | Service tickets requested and cracked offline. | T1558.003 | Pen tests | Pen tests | RC4 service ticket burst | 2026-02 |
| R-038 | 2023-08 | Credential | AS-REP roast | Accounts without pre-auth queried. | T1558.004 | Pen tests | Pen tests | 4768 with pre-auth type 0 | 2025-11 |
| R-039 | 2023-08 | Credential | Weak certificate template | Template lets a user ask for a certificate in another name. | T1649 | Pen tests | Pen tests | 4886/4887 with odd SAN | 2025-08 |
| R-040 | 2023-08 | Credential | Directory replication pull | Rogue replication request pulls hashes. | T1003.006 | 1 shipper | Public | 4662 replication rights from non-DC | 2025-11 |
| R-041 | 2023-09 | Discover | Load and lane shopping | Intruder in a portal searches the board by value and lane before booking. | T1213 | Portal, 4 cases | Our cases | Search volume against the account's normal | 2025-08 |
| R-042 | 2023-09 | Discover | Mailbox search for rate cons | Searches for rate con, BOL, insurance certificate, W-9. | T1114.002 | Customers, 7 | Our cases | Search terms in mailbox audit | 2025-08 |
| R-043 | 2023-09 | Move | Portal password reset through mailbox | With mail access, the intruder asks other portals (TMS, voice, factoring) for reset links and deletes the messages. | T1114.002, T1078 | Customers, 5 | Our cases | Reset mail hard-deleted within minutes | 2025-11 |
| R-044 | 2023-09 | Move | RDP between office PCs | Same local admin password everywhere. | T1021.001 | 1 carrier | Pen tests | RDP between workstations | 2025-08 |
| R-045 | 2023-09 | Move | Remote service start | Service created on peer over admin shares. | T1569.002, T1021.002 | 1 shipper | Public | 7045 with odd path | 2026-02 |
| R-046 | 2023-09 | Move | SSH tunnel out | Reverse tunnel from a server to a rented host. | T1572 | 1 shipper | Public | Long-lived outbound 22 or 443 with SSH banner | 2025-11 |
| R-047 | 2023-10 | Evade | Metro-matched home addresses | Traffic leaves through household connections in the victim's own metro, so travel alerts stay quiet. | T1090 | Customers, most | Public; our cases | New ASN and device together; address alone is useless | 2026-02 |
| R-048 | 2023-10 | Evade | Renamed remote tool | Remote tool binary renamed to look like a document. | T1036.003 | 1 customer | Public | Original filename differs from name on disk | 2025-11 |
| R-049 | 2023-10 | Evade | Vulnerable driver kills agent | Signed but vulnerable driver loaded to stop the endpoint agent. | T1562.001, T1068 | None yet | Public | Driver block list | 2026-02 |
| R-050 | 2023-10 | Evade | Log clear | Windows logs wiped at exit. | T1070.001 | 1 shipper | Public | 1102 | 2025-11 |
| R-051 | 2023-10 | Evade | Mail flood as cover | Thousands of sign-up mails bury the one that matters. | T1667 | 1 brokerage | Public | Inbound volume spike per mailbox | 2026-02 |
| R-052 | 2023-10 | Evade | Encoded PowerShell | Base64 command line. | T1059.001, T1027 | Customers, 4 | Public | Script block logging | 2026-02 |
| R-053 | 2023-11 | Exfil | Sync tool to cloud | rclone or similar to commercial storage. | T1567.002 | 1 shipper | Public | rclone config or user agent | 2025-11 |
| R-055 | 2023-11 | Exfil | DNS tunnel | Data in lookups. | T1071.004 | Pen tests | Pen tests | Query length and volume | 2025-11 |
| R-056 | 2023-11 | Impact | Shadow copies deleted | Recovery points removed before encryption. | T1490 | 1 shipper | Public | vssadmin or WMI delete | 2026-02 |
| R-057 | 2023-11 | Impact | Encryption of servers | Ransomware on Windows or hypervisor. | T1486 | 1 shipper | Public | Canary files; host isolation | 2026-02 |
| R-058 | 2024-01 | Cargo | Fake posting from stolen board account | Broker's load-board account used to post bait loads to carriers. | T1078, T1566 | Board users | Public | Posting from new device; call the broker | 2025-08 |
| R-059 | 2024-01 | Cargo | Booking in a real carrier's name | Intruder in a carrier's portal, mail or PC books freight as that carrier, then hands it to own truck or a dupe. | T1078, T1656 | Customers, 6 | Public; our cases | Call-back to number on file; driver and truck not on carrier roster | 2025-08 |
| R-060 | 2024-01 | Cargo | Registry contact swap | Phone or e-mail in the federal carrier record changed so checks reach the thief. | T1565.001 | 2 brokerages | Public | Compare against older registry snapshot | 2026-02 |
| R-061 | 2024-01 | Cargo | Driver swap after booking | Truck, driver and cell changed once the load is booked. | T1565.001 | Customers, 5 | Our cases | Change after rate con; driver cell not seen before | 2025-11 |

… (13 more rows in the original file)

**Sheet: Retired**

| ID | Added | Phase | Short name | Why retired |
|---|---|---|---|---|
| R-030 | 2023-07 | Persist | Fax relay account | Nobody has fax any more (RC) |
| R-054 | 2023-11 | Exfil | FTP to free host | Merged with sync tool |

## Parkland\_incident\_summary\_PMI-2026-031.pdf

[Open the file](inputs/Parkland_incident_summary_PMI-2026-031.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Parkland Managed IT, PMI-2026-031
Page 1
Incident summary PMI-2026-031
Prepared for Saucon Ridge Logistics by Sven Carlson, Parkland Managed IT. 16 March 2026. Covers
three stolen loads booked in the names of Kistler Valley Transport, Stony Run Carriers and Mahoning
Creek Trucking.
Conclusion
All three thefts are the work of one crew using the ScreenConnect cargo-theft method that has been
reported nationally since last year. A dispatcher opens a fake rate confirmation, a remote-support client is
installed, and the crew books freight from the carrier's own computer. Nothing in these cases departs from
that method. We recommend blocking ScreenConnect at every carrier and treating the matter as closed.
What we found at each carrier
Carrier
Remote software
Finding
Stony Run Carriers
ScreenConnect client on
STR-DISP01, installed 20 Feb
2026, 1:28 p.m.
Delivered as RateCon_Viewer_SR26.msi. Saved browser
passwords dumped that night. Remote session open 24
Feb, 6:02 p.m. while the load was booked. Computer
isolated 26 Feb.
Kistler Valley Transport
ScreenConnect client on all five
computers
Same product as Stony Run. Not our customer. We were
given read access to the endpoint console and did not
visit.
Mahoning Creek
Trucking
None found
Our agent went on three computers on 12 March, two
days after the theft. The client was most likely removed by
the intruder before we arrived.
What ties them together
Address 203.0.113.50 signed in to the Stony Run owner's mailbox on 21, 22 and 24 February. The same
address appears in the Microsoft 365 sign-in logs of Kistler Valley and Mahoning Creek. With
ScreenConnect at two of the three sites this is a strong match.
Tracking on the Groveport and Charlotte loads showed normal progress although the freight was never
delivered. This is consistent with a mock-location app on the driver's phone, which is a known trick. The
call-backs made by Saucon Ridge were answered by an accomplice. We did not look at the telephone
systems, which Parkland does not manage.

--- page 2 of 2 ---
Parkland Managed IT, PMI-2026-031
Page 2
Timeline (Eastern)
When
Where
What
Feb 17, 3:40 p.m.
Breinigsville
Load SR26-10633 collected, Kistler Valley name
Feb 18
Groveport
Consignee reports no delivery
Feb 20, 1:27 p.m.
Stony Run
Link opened, installer saved
Feb 20, 1:28 p.m.
Stony Run
ScreenConnect service installed, relay.ratecon-docs.example
Feb 20, 9:58 p.m.
Stony Run
Browser password utility run
Feb 20, 10:12 p.m.
Stony Run
First mailbox sign-in from 203.0.113.50
Feb 24, 6:02 p.m.
Stony Run
Remote session starts
Feb 24, 6:12 p.m.
Waybridge
Load SR26-10729 booked from Stony Run's office address
Feb 25, 8:05 a.m.
Fogelsville
Load SR26-10729 collected; tracking lost within the hour
Feb 26, 9:55 a.m.
Stony Run
STR-DISP01 isolated
Mar 10, 3:55 p.m.
Breinigsville
Load SR26-10905 collected, Mahoning Creek name
Mar 11
Charlotte
Consignee reports no delivery
Mar 12
Mahoning Creek
Parkland agent installed on 3 of 8 computers
Indicators
Type
Value
Note
Host
relay.ratecon-docs.example
Relay used at Stony Run
Address
203.0.113.77
Download and relay
Address
203.0.113.50
Mailbox sign-ins; seen at all three carriers
File
RateCon_Viewer_SR26.msi
Signed installer
Rule
"sr"
Deletes mail from Saucon Ridge, Stony Run owner
mailbox
Recommendations
1. Block ScreenConnect by publisher at all carriers.
2. Reset passwords for anyone who opened the rate confirmation.
3. Ask drivers to share a photo of the trailer seal on arrival.
4. No further investigation is proposed.
```

## RE\_Setup\_packet\_2026\_renewal.eml

[Open the file](inputs/RE_Setup_packet_2026_renewal.eml) · email, 1 KB

```
From: Carrier Setup <carriersetup@wexcombe-onboarding.example>
To: dispatch@kistlervalleytransport.com
Date: Tue, 10 Feb 2026 10:41:33 -0500
Subject: RE: Setup packet 2026 renewal, MC on file

Thanks for getting back to me so fast.

Your packet is ready in our document room. It opens with your normal
work Microsoft account, nothing to download.

1. Go to https://microsoft.com/devicelogin
2. Enter code  FQK7 M2RDN
3. Sign in and press Continue, then reply "done" and I will release
   the packet

The code is only good for 15 minutes so please do it while you are
at the desk. Two lanes are waiting on this, Columbus and Charlotte.

Carrier Setup
Wexcombe Consumer Brands


On Tue, Feb 10, 2026 at 10:33 AM Dispatch wrote:
> Yes I am here till 5. Send it over.
> Ruben

On Tue, Feb 10, 2026 at 9:30 AM Carrier Setup wrote:
> Good morning, we are renewing carrier packets for 2026 and yours
> has lapsed. Are you at your desk this morning? It takes five minutes.
```

## Waybridge\_carrier\_portal\_and\_feeds\_r8.4.pdf

[Open the file](inputs/Waybridge_carrier_portal_and_feeds_r8.4.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Hokendauqua Freight Systems, Waybridge r8.4
Page 1
Waybridge carrier portal and tracking feeds
Release 8.4, live 3 March 2026. Hokendauqua Freight Systems, Product. For brokers, carriers and feed
vendors.
1. Booking and verification
A broker posts a tender. A carrier user with a valid login books it. If the broker's rules call for it, the system
raises a verification and the rate confirmation is held until the broker clears it. Each broker sets its own
rules; the usual ones are declared value and a lane the carrier has not run.
Stage
Broker sees
Carrier portal shows
Booked
Booked, not verified
Booked
VERIFY.REQUESTED
Call-back due, number on file
Verification pending. Broker will call the number
on file.
VERIFY.CLEARED
Verified by callback
Verified. Rate confirmation on its way.
VERIFY.FAILED
Failed, release or retry
Booking under review
RATECON.SENT
Sent
Rate confirmation ready
The status tab refreshes when the user reloads the page. Every reload is written to the audit trail as
LOAD.VIEW with tab=status.
2. Tracking feeds
A feed is anything that posts positions for a carrier: an ELD vendor, a driver app, a trailer unit, or a script. A
carrier can have any number. A carrier user adds a feed in the portal and is shown its key once. The feed
is then picked when a driver is assigned.
A feed key can do two things for the carrier it belongs to: post positions to that carrier's open loads, and
read position history for loads that carrier has run. It cannot see another carrier.
Keys belong to the carrier, not to the person who made them. They stay live until somebody deletes the
feed under Settings, Feeds. Changing a user's password has no effect on them.
Field
Required
Notes
device_utc
yes
Time the device took the fix. Accepted as sent.
lat, lon
yes
Decimal degrees, five places
speed_mph, heading
no
Shown on the map if present
odo_mi
no
From the engine where the vendor has it. Phones and trailer units leave it
out.
received_utc
set by us
Arrival time at Waybridge
Arrival and departure are worked out from positions. A position within half a mile of the consignee raises
GEOFENCE.ARRIVE. No person confirms it.

--- page 2 of 2 ---
Hokendauqua Freight Systems, Waybridge r8.4
Page 2
3. Position history
Broker users can export history for any of their loads. Carrier users and feed keys can export history for the
carrier's own loads. Formats are PDF, CSV and JSON. History is kept for 24 months. Exports appear in
the audit trail as TRACK.HISTORY.EXPORT.
4. Audit trail
All times are UTC. The actor is a user, the system, or feedkey: followed by the feed number when a key
was used directly. Session is blank where none exists. Carriers on a shared or mobile connection will show
more than one address in a day.
5. What changed in 8.4
Feed numbering. All existing feeds were renumbered at 07:00 UTC on 3 March. Keys did not change and
vendors have nothing to do. The old and new numbers are recorded as FEED.MIGRATED.
Regression loads. Loads with the prefix QA- belong to us. They run on the live system after a release and
play back a stored trip. They are not freight and do not show on broker reports.
Late positions. When a vendor re-sends after an outage, both copies are kept.
Partials. Two loads on one truck can share a feed. Each load keeps its own copy of the positions.
Coming in 8.5. Delete-by-date for feeds. Map redraw for trips over 1,000 miles.
6. Hosted and on-site voice
Customers who take telephone service from us are in one of two arrangements. Hosted sites run on our
platform. Premise gateway sites keep their own box and we collect its records nightly. Both write the same
records: calls, with the number that finally answered, and configuration changes. Selective call forward
applies only to the callers listed in the rule; everyone else rings through as usual.
The forwarding report goes out at 17:00 each Friday. It lists numbers that are forwarding outside the site
when it runs.
Support: Reggie Chavez, customer success, 610-555-0100.
```

## edr\_events\_3\_carriers.csv

[Open the file](inputs/edr_events_3_carriers.csv) · CSV table, 649 KB

| event\_utc | org | host | user | event\_type | parent | process | command\_line\_or\_path | remote\_host | remote\_ip | signer |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-02-01T10:53:52Z | Kistler Valley Transport | KV-DISP2 | SYSTEM | ProcessCreate | wininit.exe | services.exe | C:\\Windows\\System32\\services.exe |   |   | Microsoft Windows |
| 2026-02-01T10:54:12Z | Kistler Valley Transport | KV-DISP2 | SYSTEM | ProcessCreate | services.exe | ScreenConnect.ClientService.exe | "C:\\Program Files (x86)\\ScreenConnect Client (6b1f0e2a94c7d315)\\ScreenConnect.ClientService.exe" "?e=Access&amp;y=Guest&amp;h=support.millrace-it.com&amp;p=8041&amp;s=938a71d9-52d6-4289-abc6-5f9e3702a03b&amp;k=BgIAAACkAABSU0Ex" |   |   | ConnectWise, LLC |
| 2026-02-01T10:54:18Z | Kistler Valley Transport | KV-DISP2 | SYSTEM | NetworkConnect | services.exe | ScreenConnect.ClientService.exe |   | support.millrace-it.com | 198.51.100.90 | ConnectWise, LLC |
| 2026-02-01T11:21:23Z | Kistler Valley Transport | KV-DISP2 | nights | NetworkConnect | explorer.exe | msedge.exe |   | teams.microsoft.com |   | Microsoft Corporation |
| 2026-02-01T11:25:15Z | Kistler Valley Transport | KV-DISP1 | SYSTEM | ProcessCreate | wininit.exe | services.exe | C:\\Windows\\System32\\services.exe |   |   | Microsoft Windows |
| 2026-02-01T11:25:35Z | Kistler Valley Transport | KV-DISP1 | SYSTEM | ProcessCreate | services.exe | ScreenConnect.ClientService.exe | "C:\\Program Files (x86)\\ScreenConnect Client (6b1f0e2a94c7d315)\\ScreenConnect.ClientService.exe" "?e=Access&amp;y=Guest&amp;h=support.millrace-it.com&amp;p=8041&amp;s=4c54c132-cda1-43d4-a82f-133679af2599&amp;k=BgIAAACkAABSU0Ex" |   |   | ConnectWise, LLC |
| 2026-02-01T11:25:41Z | Kistler Valley Transport | KV-DISP1 | SYSTEM | NetworkConnect | services.exe | ScreenConnect.ClientService.exe |   | support.millrace-it.com | 198.51.100.90 | ConnectWise, LLC |
| 2026-02-01T12:15:43Z | Kistler Valley Transport | KV-DISP1 | SYSTEM | ProcessCreate | svchost.exe | taskhostw.exe | taskhostw.exe |   |   | Microsoft Windows |
| 2026-02-01T12:22:02Z | Kistler Valley Transport | KV-DISP1 | rharvey | ProcessCreate | explorer.exe | Acrobat.exe | "Acrobat.exe" "C:\\Users\\rharvey\\Downloads\\RateCon\_SR26-10771.pdf" |   |   | Adobe Inc. |
| 2026-02-01T12:52:52Z | Kistler Valley Transport | KV-DISP2 | nights | NetworkConnect | explorer.exe | chrome.exe |   | www.google.com |   | Google LLC |
| 2026-02-01T13:13:17Z | Kistler Valley Transport | KV-DISP2 | nights | NetworkConnect | explorer.exe | chrome.exe |   | waybridge.hokendauquafs.com |   | Microsoft Corporation |
| 2026-02-01T13:23:18Z | Kistler Valley Transport | KV-DISP2 | SYSTEM | ProcessCreate | svchost.exe | taskhostw.exe | taskhostw.exe |   |   | Microsoft Windows |
| 2026-02-01T13:43:34Z | Kistler Valley Transport | KV-DISP1 | SYSTEM | ProcessCreate | services.exe | MpCmdRun.exe | MpCmdRun.exe SignatureUpdate |   |   | Microsoft Windows |
| 2026-02-01T14:17:50Z | Kistler Valley Transport | KV-DISP1 | SYSTEM | ProcessCreate | svchost.exe | taskhostw.exe | taskhostw.exe |   |   | Microsoft Windows |
| 2026-02-01T14:33:31Z | Kistler Valley Transport | KV-DISP1 | rharvey | NetworkConnect | explorer.exe | msedge.exe |   | weather.gov |   | Microsoft Corporation |
| 2026-02-01T15:09:01Z | Kistler Valley Transport | KV-DISP2 | SYSTEM | ProcessCreate | svchost.exe | taskhostw.exe | taskhostw.exe |   |   | Microsoft Windows |
| 2026-02-01T15:11:53Z | Kistler Valley Transport | KV-DISP1 | rharvey | NetworkConnect | explorer.exe | chrome.exe |   | teams.microsoft.com |   | Microsoft Corporation |
| 2026-02-01T15:42:27Z | Kistler Valley Transport | KV-DISP2 | nights | NetworkConnect | explorer.exe | chrome.exe |   | teams.microsoft.com |   | Microsoft Corporation |
| 2026-02-01T15:52:02Z | Kistler Valley Transport | KV-DISP2 | nights | NetworkConnect | explorer.exe | msedge.exe |   | fuelcards.example |   | Microsoft Corporation |
| 2026-02-01T16:13:55Z | Kistler Valley Transport | KV-DISP2 | nights | ProcessCreate | explorer.exe | Acrobat.exe | "Acrobat.exe" "C:\\Users\\nights\\Downloads\\RateCon\_SR26-10863.pdf" |   |   | Adobe Inc. |
| 2026-02-01T17:09:17Z | Kistler Valley Transport | KV-DISP1 | rharvey | NetworkConnect | explorer.exe | chrome.exe |   | waybridge.hokendauquafs.com |   | Microsoft Corporation |
| 2026-02-01T17:26:11Z | Kistler Valley Transport | KV-DISP1 | SYSTEM | ProcessCreate | services.exe | MpCmdRun.exe | MpCmdRun.exe SignatureUpdate |   |   | Microsoft Windows |
| 2026-02-01T17:57:18Z | Kistler Valley Transport | KV-DISP2 | nights | ProcessCreate | explorer.exe | EXCEL.EXE | "C:\\Program Files\\Microsoft Office\\root\\Office16\\EXCEL.EXE" "Detention log.xlsx" |   |   | Microsoft Corporation |
| 2026-02-01T18:03:53Z | Kistler Valley Transport | KV-DISP1 | SYSTEM | ProcessCreate | svchost.exe | taskhostw.exe | taskhostw.exe |   |   | Microsoft Windows |
| 2026-02-01T18:13:04Z | Kistler Valley Transport | KV-DISP2 | nights | ProcessCreate | explorer.exe | EXCEL.EXE | "C:\\Program Files\\Microsoft Office\\root\\Office16\\EXCEL.EXE" "Dispatch board.xlsx" |   |   | Microsoft Corporation |
| 2026-02-01T18:23:27Z | Kistler Valley Transport | KV-DISP2 | nights | ProcessCreate | explorer.exe | OUTLOOK.EXE | OUTLOOK.EXE |   |   | Microsoft Corporation |
| 2026-02-01T18:37:57Z | Kistler Valley Transport | KV-DISP1 | rharvey | NetworkConnect | explorer.exe | chrome.exe |   | loadboard.truckfreight.example |   | Microsoft Corporation |
| 2026-02-01T18:40:05Z | Kistler Valley Transport | KV-DISP2 | SYSTEM | ProcessCreate | svchost.exe | taskhostw.exe | taskhostw.exe |   |   | Microsoft Windows |
| 2026-02-01T18:42:05Z | Kistler Valley Transport | KV-DISP2 | nights | ProcessCreate | explorer.exe | EXCEL.EXE | "C:\\Program Files\\Microsoft Office\\root\\Office16\\EXCEL.EXE" "Settlements.xlsx" |   |   | Microsoft Corporation |
| 2026-02-01T18:49:50Z | Kistler Valley Transport | KV-DISP2 | nights | ProcessCreate | explorer.exe | EXCEL.EXE | "C:\\Program Files\\Microsoft Office\\root\\Office16\\EXCEL.EXE" "Detention log.xlsx" |   |   | Microsoft Corporation |
| 2026-02-01T19:01:56Z | Kistler Valley Transport | KV-DISP1 | rharvey | ProcessCreate | explorer.exe | OUTLOOK.EXE | OUTLOOK.EXE |   |   | Microsoft Corporation |
| 2026-02-01T19:19:17Z | Kistler Valley Transport | KV-DISP1 | SYSTEM | ProcessCreate | services.exe | MpCmdRun.exe | MpCmdRun.exe SignatureUpdate |   |   | Microsoft Windows |
| 2026-02-01T19:21:50Z | Kistler Valley Transport | KV-DISP1 | rharvey | ProcessCreate | explorer.exe | EXCEL.EXE | "C:\\Program Files\\Microsoft Office\\root\\Office16\\EXCEL.EXE" "Settlements.xlsx" |   |   | Microsoft Corporation |
| 2026-02-01T19:26:55Z | Kistler Valley Transport | KV-DISP2 | nights | NetworkConnect | explorer.exe | chrome.exe |   | www.google.com |   | Microsoft Corporation |
| 2026-02-01T19:54:07Z | Kistler Valley Transport | KV-DISP1 | rharvey | ProcessCreate | explorer.exe | Acrobat.exe | "Acrobat.exe" "C:\\Users\\rharvey\\Downloads\\RateCon\_SR26-10739.pdf" |   |   | Adobe Inc. |
| 2026-02-02T11:01:21Z | Kistler Valley Transport | KV-DISP2 | SYSTEM | ProcessCreate | wininit.exe | services.exe | C:\\Windows\\System32\\services.exe |   |   | Microsoft Windows |
| 2026-02-02T11:01:41Z | Kistler Valley Transport | KV-DISP2 | SYSTEM | ProcessCreate | services.exe | ScreenConnect.ClientService.exe | "C:\\Program Files (x86)\\ScreenConnect Client (6b1f0e2a94c7d315)\\ScreenConnect.ClientService.exe" "?e=Access&amp;y=Guest&amp;h=support.millrace-it.com&amp;p=8041&amp;s=938a71d9-52d6-4289-abc6-5f9e3702a03b&amp;k=BgIAAACkAABSU0Ex" |   |   | ConnectWise, LLC |
| 2026-02-02T11:01:47Z | Kistler Valley Transport | KV-DISP2 | SYSTEM | NetworkConnect | services.exe | ScreenConnect.ClientService.exe |   | support.millrace-it.com | 198.51.100.90 | ConnectWise, LLC |
| 2026-02-02T11:03:12Z | Stony Run Carriers | STR-DISP01 | SYSTEM | ProcessCreate | wininit.exe | services.exe | C:\\Windows\\System32\\services.exe |   |   | Microsoft Windows |
| 2026-02-02T11:21:09Z | Kistler Valley Transport | KV-ACCT1 | SYSTEM | ProcessCreate | wininit.exe | services.exe | C:\\Windows\\System32\\services.exe |   |   | Microsoft Windows |
| 2026-02-02T11:21:29Z | Kistler Valley Transport | KV-ACCT1 | SYSTEM | ProcessCreate | services.exe | ScreenConnect.ClientService.exe | "C:\\Program Files (x86)\\ScreenConnect Client (6b1f0e2a94c7d315)\\ScreenConnect.ClientService.exe" "?e=Access&amp;y=Guest&amp;h=support.millrace-it.com&amp;p=8041&amp;s=f82b69f7-8f67-4cda-ae2f-fdc83134aa75&amp;k=BgIAAACkAABSU0Ex" |   |   | ConnectWise, LLC |
| 2026-02-02T11:21:35Z | Kistler Valley Transport | KV-ACCT1 | SYSTEM | NetworkConnect | services.exe | ScreenConnect.ClientService.exe |   | support.millrace-it.com | 198.51.100.90 | ConnectWise, LLC |
| 2026-02-02T11:34:17Z | Kistler Valley Transport | KV-DISP1 | SYSTEM | ProcessCreate | wininit.exe | services.exe | C:\\Windows\\System32\\services.exe |   |   | Microsoft Windows |
| 2026-02-02T11:34:37Z | Kistler Valley Transport | KV-DISP1 | SYSTEM | ProcessCreate | services.exe | ScreenConnect.ClientService.exe | "C:\\Program Files (x86)\\ScreenConnect Client (6b1f0e2a94c7d315)\\ScreenConnect.ClientService.exe" "?e=Access&amp;y=Guest&amp;h=support.millrace-it.com&amp;p=8041&amp;s=4c54c132-cda1-43d4-a82f-133679af2599&amp;k=BgIAAACkAABSU0Ex" |   |   | ConnectWise, LLC |
| 2026-02-02T11:34:43Z | Kistler Valley Transport | KV-DISP1 | SYSTEM | NetworkConnect | services.exe | ScreenConnect.ClientService.exe |   | support.millrace-it.com | 198.51.100.90 | ConnectWise, LLC |
| 2026-02-02T11:47:25Z | Kistler Valley Transport | KV-SHOP1 | SYSTEM | ProcessCreate | wininit.exe | services.exe | C:\\Windows\\System32\\services.exe |   |   | Microsoft Windows |
| 2026-02-02T11:47:45Z | Kistler Valley Transport | KV-SHOP1 | SYSTEM | ProcessCreate | services.exe | ScreenConnect.ClientService.exe | "C:\\Program Files (x86)\\ScreenConnect Client (6b1f0e2a94c7d315)\\ScreenConnect.ClientService.exe" "?e=Access&amp;y=Guest&amp;h=support.millrace-it.com&amp;p=8041&amp;s=cd1e0834-342c-4388-a061-dd622a31ecf0&amp;k=BgIAAACkAABSU0Ex" |   |   | ConnectWise, LLC |
| 2026-02-02T11:47:51Z | Kistler Valley Transport | KV-SHOP1 | SYSTEM | NetworkConnect | services.exe | ScreenConnect.ClientService.exe |   | support.millrace-it.com | 198.51.100.90 | ConnectWise, LLC |
| 2026-02-02T11:50:35Z | Kistler Valley Transport | KV-DISP2 | nights | NetworkConnect | explorer.exe | chrome.exe |   | teams.microsoft.com |   | Google LLC |
| 2026-02-02T11:56:26Z | Stony Run Carriers | STR-DISP01 | gpatterson | NetworkConnect | explorer.exe | msedge.exe |   | login.microsoftonline.com |   | Google LLC |
| 2026-02-02T11:58:39Z | Kistler Valley Transport | KV-DISP2 | SYSTEM | ProcessCreate | svchost.exe | taskhostw.exe | taskhostw.exe |   |   | Microsoft Windows |
| 2026-02-02T11:59:13Z | Kistler Valley Transport | KV-DISP2 | nights | NetworkConnect | explorer.exe | chrome.exe |   | www.google.com |   | Microsoft Corporation |
| 2026-02-02T12:01:18Z | Stony Run Carriers | STR-OFF02 | SYSTEM | ProcessCreate | wininit.exe | services.exe | C:\\Windows\\System32\\services.exe |   |   | Microsoft Windows |
| 2026-02-02T12:02:30Z | Stony Run Carriers | STR-DISP01 | gpatterson | NetworkConnect | explorer.exe | chrome.exe |   | fuelcards.example |   | Microsoft Corporation |
| 2026-02-02T12:06:04Z | Kistler Valley Transport | KV-SHOP1 | maint | NetworkConnect | explorer.exe | chrome.exe |   | outlook.office.com |   | Microsoft Corporation |
| 2026-02-02T12:13:57Z | Kistler Valley Transport | KV-LT07 | SYSTEM | ProcessCreate | wininit.exe | services.exe | C:\\Windows\\System32\\services.exe |   |   | Microsoft Windows |
| 2026-02-02T12:14:17Z | Kistler Valley Transport | KV-LT07 | SYSTEM | ProcessCreate | services.exe | ScreenConnect.ClientService.exe | "C:\\Program Files (x86)\\ScreenConnect Client (6b1f0e2a94c7d315)\\ScreenConnect.ClientService.exe" "?e=Access&amp;y=Guest&amp;h=support.millrace-it.com&amp;p=8041&amp;s=60d03bcf-7ef7-4f37-a3cf-4a3f3764abbe&amp;k=BgIAAACkAABSU0Ex" |   |   | ConnectWise, LLC |
| 2026-02-02T12:14:23Z | Kistler Valley Transport | KV-LT07 | SYSTEM | NetworkConnect | services.exe | ScreenConnect.ClientService.exe |   | support.millrace-it.com | 198.51.100.90 | ConnectWise, LLC |
| 2026-02-02T12:16:44Z | Kistler Valley Transport | KV-SHOP1 | SYSTEM | ProcessCreate | services.exe | MpCmdRun.exe | MpCmdRun.exe SignatureUpdate |   |   | Microsoft Windows |

… (3,945 more rows in the original file)

## m365\_audit\_3\_tenants.csv

[Open the file](inputs/m365_audit_3_tenants.csv) · CSV table, 147 KB

| CreationTime | Tenant | Operation | UserId | ClientIP | Workload | ObjectId | Detail |
|---|---|---|---|---|---|---|---|
| 2026-02-01T11:50:17Z | Kistler Valley Transport | SoftDelete | tkistler@kistlervalleytransport.com | 198.51.100.12 | Exchange | \\Inbox |   |
| 2026-02-01T14:08:19Z | Mahoning Creek Trucking | FileModified | billing@mahoningcreektrucking.com | 203.0.113.18 | SharePoint | Dispatch board.xlsx |   |
| 2026-02-01T16:25:10Z | Mahoning Creek Trucking | MailItemsAccessed | safety@mahoningcreektrucking.com | 203.0.113.18 | Exchange | \\Inbox | count=20 |
| 2026-02-01T17:17:59Z | Stony Run Carriers | MailItemsAccessed | gpatterson@stonyruncarriers.com | 192.0.2.175 | Exchange | \\Inbox | count=12 |
| 2026-02-01T17:45:45Z | Kistler Valley Transport | FileAccessed | tkistler@kistlervalleytransport.com | 203.0.113.234 | SharePoint | Detention log.xlsx |   |
| 2026-02-01T21:13:24Z | Mahoning Creek Trucking | FileModified | safety@mahoningcreektrucking.com | 203.0.113.222 | SharePoint | Dispatch board.xlsx |   |
| 2026-02-01T21:14:13Z | Stony Run Carriers | MailItemsAccessed | jpatterson@stonyruncarriers.com | 203.0.113.214 | Exchange | \\Inbox | count=2 |
| 2026-02-01T21:30:01Z | Mahoning Creek Trucking | Send | dispatch@mahoningcreektrucking.com | 203.0.113.18 | Exchange |   |   |
| 2026-02-01T23:47:54Z | Mahoning Creek Trucking | MailItemsAccessed | yard@mahoningcreektrucking.com | 203.0.113.18 | Exchange | \\Inbox | count=27 |
| 2026-02-02T11:29:39Z | Stony Run Carriers | FileModified | jpatterson@stonyruncarriers.com | 198.51.100.38 | SharePoint | Detention log.xlsx |   |
| 2026-02-02T11:34:27Z | Mahoning Creek Trucking | FileModified | yard@mahoningcreektrucking.com | 203.0.113.18 | SharePoint | Detention log.xlsx |   |
| 2026-02-02T13:05:07Z | Mahoning Creek Trucking | Send | dock@mahoningcreektrucking.com | 203.0.113.18 | Exchange |   |   |
| 2026-02-02T13:07:13Z | Mahoning Creek Trucking | MoveToDeletedItems | dispatch@mahoningcreektrucking.com | 203.0.113.224 | Exchange | \\Inbox |   |
| 2026-02-02T13:47:11Z | Mahoning Creek Trucking | FileModified | hr@mahoningcreektrucking.com | 192.0.2.169 | SharePoint | Dispatch board.xlsx |   |
| 2026-02-02T13:57:25Z | Kistler Valley Transport | MoveToDeletedItems | safety@kistlervalleytransport.com | 203.0.113.246 | Exchange | \\Inbox |   |
| 2026-02-02T14:44:56Z | Stony Run Carriers | MoveToDeletedItems | gpatterson@stonyruncarriers.com | 198.51.100.38 | Exchange | \\Inbox |   |
| 2026-02-02T14:47:37Z | Mahoning Creek Trucking | FileAccessed | billing@mahoningcreektrucking.com | 203.0.113.248 | SharePoint | Fuel card recon.xlsx |   |
| 2026-02-02T15:18:57Z | Mahoning Creek Trucking | Send | bguzman@mahoningcreektrucking.com | 203.0.113.18 | Exchange |   |   |
| 2026-02-02T15:26:52Z | Kistler Valley Transport | MailItemsAccessed | dispatch@kistlervalleytransport.com | 198.51.100.12 | Exchange | \\Inbox | count=12 |
| 2026-02-02T15:28:40Z | Kistler Valley Transport | MailItemsAccessed | ap@kistlervalleytransport.com | 198.51.100.12 | Exchange | \\Inbox | count=12 |
| 2026-02-02T15:35:35Z | Kistler Valley Transport | Send | recruiting@kistlervalleytransport.com | 198.51.100.12 | Exchange |   |   |
| 2026-02-02T16:22:16Z | Mahoning Creek Trucking | MailItemsAccessed | dock@mahoningcreektrucking.com | 203.0.113.18 | Exchange | \\Inbox | count=9 |
| 2026-02-02T16:57:19Z | Mahoning Creek Trucking | SoftDelete | safety@mahoningcreektrucking.com | 203.0.113.18 | Exchange | \\Inbox |   |
| 2026-02-02T16:58:30Z | Kistler Valley Transport | SoftDelete | maint@kistlervalleytransport.com | 203.0.113.220 | Exchange | \\Inbox |   |
| 2026-02-02T17:20:06Z | Mahoning Creek Trucking | Send | safety@mahoningcreektrucking.com | 203.0.113.18 | Exchange |   |   |
| 2026-02-02T18:53:39Z | Mahoning Creek Trucking | Send | dock@mahoningcreektrucking.com | 192.0.2.179 | Exchange |   |   |
| 2026-02-02T19:24:58Z | Mahoning Creek Trucking | MailItemsAccessed | safety@mahoningcreektrucking.com | 203.0.113.18 | Exchange | \\Inbox | count=15 |
| 2026-02-02T20:37:48Z | Kistler Valley Transport | SoftDelete | nights@kistlervalleytransport.com | 203.0.113.225 | Exchange | \\Inbox |   |
| 2026-02-02T21:14:18Z | Kistler Valley Transport | Send | recruiting@kistlervalleytransport.com | 198.51.100.12 | Exchange |   |   |
| 2026-02-02T21:18:50Z | Kistler Valley Transport | MoveToDeletedItems | nights@kistlervalleytransport.com | 198.51.100.12 | Exchange | \\Inbox |   |
| 2026-02-02T21:30:09Z | Mahoning Creek Trucking | FileAccessed | dispatch@mahoningcreektrucking.com | 203.0.113.225 | SharePoint | Driver files/2026 |   |
| 2026-02-02T21:56:50Z | Kistler Valley Transport | Send | tkistler@kistlervalleytransport.com | 203.0.113.220 | Exchange |   |   |
| 2026-02-02T22:02:18Z | Stony Run Carriers | SoftDelete | gpatterson@stonyruncarriers.com | 198.51.100.38 | Exchange | \\Inbox |   |
| 2026-02-02T22:23:30Z | Kistler Valley Transport | SoftDelete | maint@kistlervalleytransport.com | 198.51.100.12 | Exchange | \\Inbox |   |
| 2026-02-02T22:54:47Z | Kistler Valley Transport | FileAccessed | safety@kistlervalleytransport.com | 203.0.113.241 | SharePoint | Detention log.xlsx |   |
| 2026-02-02T23:07:53Z | Mahoning Creek Trucking | MoveToDeletedItems | bguzman@mahoningcreektrucking.com | 203.0.113.18 | Exchange | \\Inbox |   |
| 2026-02-02T23:10:53Z | Mahoning Creek Trucking | MoveToDeletedItems | hr@mahoningcreektrucking.com | 203.0.113.18 | Exchange | \\Inbox |   |
| 2026-02-02T23:32:50Z | Kistler Valley Transport | MailItemsAccessed | maint@kistlervalleytransport.com | 192.0.2.184 | Exchange | \\Inbox | count=26 |
| 2026-02-02T23:50:38Z | Kistler Valley Transport | Send | ap@kistlervalleytransport.com | 192.0.2.181 | Exchange |   |   |
| 2026-02-02T23:51:24Z | Mahoning Creek Trucking | FileAccessed | dispatch@mahoningcreektrucking.com | 203.0.113.18 | SharePoint | Fuel card recon.xlsx |   |
| 2026-02-03T00:39:37Z | Kistler Valley Transport | FileAccessed | rharvey@kistlervalleytransport.com | 198.51.100.12 | SharePoint | Fuel card recon.xlsx |   |
| 2026-02-03T00:44:39Z | Stony Run Carriers | Send | jpatterson@stonyruncarriers.com | 203.0.113.230 | Exchange |   |   |
| 2026-02-03T01:10:16Z | Kistler Valley Transport | Send | maint@kistlervalleytransport.com | 203.0.113.239 | Exchange |   |   |
| 2026-02-03T10:45:31Z | Mahoning Creek Trucking | MailItemsAccessed | safety@mahoningcreektrucking.com | 203.0.113.238 | Exchange | \\Inbox | count=18 |
| 2026-02-03T10:53:45Z | Kistler Valley Transport | FileAccessed | rharvey@kistlervalleytransport.com | 198.51.100.12 | SharePoint | Safety/DVIR scans |   |
| 2026-02-03T12:17:24Z | Kistler Valley Transport | MailItemsAccessed | nights@kistlervalleytransport.com | 198.51.100.12 | Exchange | \\Inbox | count=17 |
| 2026-02-03T12:49:40Z | Mahoning Creek Trucking | MailItemsAccessed | dock@mahoningcreektrucking.com | 203.0.113.18 | Exchange | \\Inbox | count=11 |
| 2026-02-03T14:04:21Z | Mahoning Creek Trucking | Send | dispatch@mahoningcreektrucking.com | 192.0.2.171 | Exchange |   |   |
| 2026-02-03T15:08:47Z | Mahoning Creek Trucking | Send | bguzman@mahoningcreektrucking.com | 203.0.113.213 | Exchange |   |   |
| 2026-02-03T15:13:30Z | Mahoning Creek Trucking | Send | safety@mahoningcreektrucking.com | 192.0.2.162 | Exchange |   |   |
| 2026-02-03T15:41:17Z | Kistler Valley Transport | MailItemsAccessed | recruiting@kistlervalleytransport.com | 203.0.113.223 | Exchange | \\Inbox | count=3 |
| 2026-02-03T16:05:39Z | Stony Run Carriers | FileAccessed | gpatterson@stonyruncarriers.com | 203.0.113.212 | SharePoint | Detention log.xlsx |   |
| 2026-02-03T16:44:46Z | Kistler Valley Transport | FileModified | dispatch@kistlervalleytransport.com | 203.0.113.231 | SharePoint | Fuel card recon.xlsx |   |
| 2026-02-03T16:50:11Z | Kistler Valley Transport | MailItemsAccessed | nights@kistlervalleytransport.com | 198.51.100.12 | Exchange | \\Inbox | count=22 |
| 2026-02-03T16:59:31Z | Kistler Valley Transport | FileModified | dispatch@kistlervalleytransport.com | 198.51.100.12 | SharePoint | Safety/DVIR scans |   |
| 2026-02-03T17:02:10Z | Mahoning Creek Trucking | MailItemsAccessed | dispatch@mahoningcreektrucking.com | 203.0.113.18 | Exchange | \\Inbox | count=4 |
| 2026-02-03T17:20:38Z | Stony Run Carriers | SoftDelete | gpatterson@stonyruncarriers.com | 198.51.100.38 | Exchange | \\Inbox |   |
| 2026-02-03T17:22:49Z | Kistler Valley Transport | Send | maint@kistlervalleytransport.com | 203.0.113.237 | Exchange |   |   |
| 2026-02-03T18:06:58Z | Mahoning Creek Trucking | Send | hr@mahoningcreektrucking.com | 203.0.113.18 | Exchange |   |   |

… (1,100 more rows in the original file)

## m365\_signins\_3\_tenants.csv

[Open the file](inputs/m365_signins_3_tenants.csv) · CSV table, 754 KB

| createdDateTime | tenant | userPrincipalName | appDisplayName | resourceDisplayName | ipAddress | city | state | asn | clientAppUsed | authenticationProtocol | isInteractive | deviceId | statusCode | failureReason | conditionalAccess |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-02-01T05:01:35Z | Stony Run Carriers | accounting@stonyruncarriers.com | Office 365 Exchange Online | Office 365 Exchange Online | 203.0.113.50 | Ashburn | VA | 64510 | Other clients | none | True |   | 50034 | User account does not exist in tenant | notApplied |
| 2026-02-01T05:02:45Z | Stony Run Carriers | gpatterson@stonyruncarriers.com | Office 365 Exchange Online | Office 365 Exchange Online | 203.0.113.50 | Ashburn | VA | 64510 | Authenticated SMTP | none | True |   | 50126 | Invalid username or password | notApplied |
| 2026-02-01T05:03:51Z | Stony Run Carriers | jpatterson@stonyruncarriers.com | Office 365 Exchange Online | Office 365 Exchange Online | 203.0.113.50 | Ashburn | VA | 64510 | Authenticated SMTP | none | True |   | 50126 | Invalid username or password | notApplied |
| 2026-02-01T05:04:20Z | Stony Run Carriers | claims@stonyruncarriers.com | Office 365 Exchange Online | Office 365 Exchange Online | 198.51.100.240 | Ashburn | VA | 64510 | Other clients | none | True |   | 50034 | User account does not exist in tenant | notApplied |
| 2026-02-01T06:53:28Z | Mahoning Creek Trucking | yard@mahoningcreektrucking.com | Office 365 Exchange Online | Office 365 Exchange Online | 203.0.113.50 | Ashburn | VA | 64510 | Other clients | none | True |   | 50126 | Invalid username or password | notApplied |
| 2026-02-01T06:54:59Z | Mahoning Creek Trucking | bguzman@mahoningcreektrucking.com | Office 365 Exchange Online | Office 365 Exchange Online | 203.0.113.50 | Ashburn | VA | 64510 | Other clients | none | True |   | 50126 | Invalid username or password | notApplied |
| 2026-02-01T06:56:36Z | Mahoning Creek Trucking | claims@mahoningcreektrucking.com | Office 365 Exchange Online | Office 365 Exchange Online | 203.0.113.50 | Ashburn | VA | 64510 | Other clients | none | True |   | 50034 | User account does not exist in tenant | notApplied |
| 2026-02-01T06:56:59Z | Mahoning Creek Trucking | sales@mahoningcreektrucking.com | Office 365 Exchange Online | Office 365 Exchange Online | 203.0.113.50 | Ashburn | VA | 64510 | Other clients | none | True |   | 50034 | User account does not exist in tenant | notApplied |
| 2026-02-01T10:47:03Z | Mahoning Creek Trucking | billing@mahoningcreektrucking.com | SharePoint Online | SharePoint Online | 203.0.113.18 | Tamaqua | PA | 64502 | Browser | none | False | b146c0a2-b762-48b8-a199-f9dded22c6c8 | 0 |   | notApplied |
| 2026-02-01T11:40:21Z | Kistler Valley Transport | tkistler@kistlervalleytransport.com | SharePoint Online | SharePoint Online | 198.51.100.12 | Kutztown | PA | 64502 | Browser | none | False | 6be82cd8-35b8-47e2-acc5-b06f78a0061a | 0 |   | notApplied |
| 2026-02-01T13:32:37Z | Mahoning Creek Trucking | hr@mahoningcreektrucking.com | Microsoft Office | Microsoft Graph | 203.0.113.18 | Tamaqua | PA | 64502 | Mobile Apps and Desktop clients | none | False | 6777efa1-c07e-4512-a76f-7834e9df1a7f | 0 |   | notApplied |
| 2026-02-01T14:00:27Z | Mahoning Creek Trucking | billing@mahoningcreektrucking.com | Microsoft Teams | Microsoft Teams Services | 203.0.113.18 | Tamaqua | PA | 64502 | Mobile Apps and Desktop clients | none | True | b146c0a2-b762-48b8-a199-f9dded22c6c8 | 0 |   | notApplied |
| 2026-02-01T16:24:47Z | Mahoning Creek Trucking | safety@mahoningcreektrucking.com | OfficeHome | OfficeHome | 203.0.113.18 | Tamaqua | PA | 64502 | Browser | none | False | 26495748-3943-44f8-a2a0-144b98c83c74 | 0 |   | notApplied |
| 2026-02-01T16:34:44Z | Kistler Valley Transport | nights@kistlervalleytransport.com | OfficeHome | OfficeHome | 203.0.113.213 | Harrisburg | PA | 64505 | Browser | none | True | 187d7976-be13-462c-a14d-ea9b3fa4163f | 0 |   | notApplied |
| 2026-02-01T17:04:17Z | Kistler Valley Transport | nights@kistlervalleytransport.com | One Outlook Web | Office 365 Exchange Online | 198.51.100.12 | Kutztown | PA | 64502 | Browser | none | True | 49249a29-f4bf-47b9-aa3c-0efb3e5c7bfe | 0 |   | notApplied |
| 2026-02-01T17:05:55Z | Stony Run Carriers | gpatterson@stonyruncarriers.com | One Outlook Web | Office 365 Exchange Online | 192.0.2.175 | Nazareth | PA | 64502 | Browser | none | False | fc70a18d-404e-4e03-a67b-d3247e4e37ec | 0 |   | notApplied |
| 2026-02-01T17:18:34Z | Kistler Valley Transport | rharvey@kistlervalleytransport.com | One Outlook Web | Office 365 Exchange Online | 203.0.113.232 | Reading | PA | 64505 | Browser | none | True | 6bf14496-18fa-433b-af88-6da3a8b15bd8 | 0 |   | notApplied |
| 2026-02-01T17:33:40Z | Kistler Valley Transport | tkistler@kistlervalleytransport.com | OfficeHome | OfficeHome | 203.0.113.234 | Philadelphia | PA | 64505 | Browser | none | False | d80cf88d-58fc-4b2b-ad16-94df8ff7de6f | 0 |   | notApplied |
| 2026-02-01T18:15:59Z | Kistler Valley Transport | safety@kistlervalleytransport.com | Microsoft Office | Microsoft Graph | 198.51.100.12 | Kutztown | PA | 64502 | Mobile Apps and Desktop clients | none | False | 43071be1-e0bf-479d-ae1a-f85d54cc4503 | 0 |   | notApplied |
| 2026-02-01T19:39:26Z | Stony Run Carriers | gpatterson@stonyruncarriers.com | SharePoint Online | SharePoint Online | 198.51.100.38 | Nazareth | PA | 64507 | Browser | none | False | fc70a18d-404e-4e03-a67b-d3247e4e37ec | 0 |   | notApplied |
| 2026-02-01T19:46:02Z | Kistler Valley Transport | dispatch@kistlervalleytransport.com | Office 365 Exchange Online | Office 365 Exchange Online | 203.0.113.227 | Reading | PA | 64505 | Browser | none | True | 0177c3e1-40b3-4120-a769-4c739317a0fc | 0 |   | notApplied |
| 2026-02-01T21:01:31Z | Stony Run Carriers | jpatterson@stonyruncarriers.com | Outlook Mobile | Office 365 Exchange Online | 203.0.113.214 | Philadelphia | PA | 64505 | Mobile Apps and Desktop clients | none | False | 54b55c1a-1786-4e4e-a83e-5fbbdb02cb56 | 0 |   | notApplied |
| 2026-02-01T21:12:17Z | Mahoning Creek Trucking | safety@mahoningcreektrucking.com | Office 365 Exchange Online | Office 365 Exchange Online | 203.0.113.222 | Harrisburg | PA | 64505 | Browser | none | False | 1c1f92ae-a4d9-4457-ab51-ca0671339afc | 0 |   | notApplied |
| 2026-02-01T21:19:36Z | Mahoning Creek Trucking | dispatch@mahoningcreektrucking.com | OfficeHome | OfficeHome | 203.0.113.18 | Tamaqua | PA | 64502 | Browser | none | False | 112f1372-4811-43eb-afb9-bdfed13e3788 | 0 |   | notApplied |
| 2026-02-01T21:52:19Z | Kistler Valley Transport | ap@kistlervalleytransport.com | One Outlook Web | Office 365 Exchange Online | 198.51.100.12 | Kutztown | PA | 64502 | Browser | none | False | f2868c85-f6f8-4579-a8cb-1445447282cd | 0 |   | notApplied |
| 2026-02-01T22:56:46Z | Mahoning Creek Trucking | hr@mahoningcreektrucking.com | Outlook Mobile | Office 365 Exchange Online | 203.0.113.228 | Reading | PA | 64505 | Mobile Apps and Desktop clients | none | True | bba5a9f5-ec96-4b73-ab48-a9120e66501e | 0 |   | notApplied |
| 2026-02-01T23:33:54Z | Mahoning Creek Trucking | yard@mahoningcreektrucking.com | OfficeHome | OfficeHome | 203.0.113.18 | Tamaqua | PA | 64502 | Browser | none | True | 6f0d5fad-47ba-414b-aa18-b2963567b000 | 0 |   | notApplied |
| 2026-02-02T10:56:43Z | Stony Run Carriers | gpatterson@stonyruncarriers.com | Microsoft Teams | Microsoft Teams Services | 203.0.113.211 | Philadelphia | PA | 64505 | Mobile Apps and Desktop clients | none | False | e196a6e8-9340-406f-a952-4368971c46aa | 0 |   | notApplied |
| 2026-02-02T10:59:55Z | Kistler Valley Transport | tkistler@kistlervalleytransport.com | Microsoft Teams | Microsoft Teams Services | 198.51.100.12 | Kutztown | PA | 64502 | Mobile Apps and Desktop clients | none | False | 6be82cd8-35b8-47e2-acc5-b06f78a0061a | 0 |   | notApplied |
| 2026-02-02T11:18:17Z | Stony Run Carriers | jpatterson@stonyruncarriers.com | One Outlook Web | Office 365 Exchange Online | 198.51.100.38 | Nazareth | PA | 64507 | Browser | none | True | b4ef61b4-5055-47a1-a6d8-682d603f873f | 0 |   | notApplied |
| 2026-02-02T11:19:53Z | Mahoning Creek Trucking | yard@mahoningcreektrucking.com | Microsoft Teams | Microsoft Teams Services | 203.0.113.18 | Tamaqua | PA | 64502 | Mobile Apps and Desktop clients | none | False | 6f0d5fad-47ba-414b-aa18-b2963567b000 | 0 |   | notApplied |
| 2026-02-02T11:21:28Z | Mahoning Creek Trucking | bguzman@mahoningcreektrucking.com | One Outlook Web | Office 365 Exchange Online | 203.0.113.18 | Tamaqua | PA | 64502 | Browser | none | False | dc74e90e-b41e-44bd-a978-3e22167c63db | 0 |   | notApplied |
| 2026-02-02T11:28:39Z | Stony Run Carriers | jpatterson@stonyruncarriers.com | Office 365 Exchange Online | Office 365 Exchange Online | 198.51.100.38 | Nazareth | PA | 64507 | Browser | none | True | b4ef61b4-5055-47a1-a6d8-682d603f873f | 0 |   | notApplied |
| 2026-02-02T12:07:09Z | Stony Run Carriers | office@stonyruncarriers.com | Office 365 Exchange Online | Office 365 Exchange Online | 198.51.100.38 | Nazareth | PA | 64507 | Browser | none | False | 7e680d9d-b8bd-4b72-a288-f116a0cd5114 | 0 |   | notApplied |
| 2026-02-02T12:50:45Z | Mahoning Creek Trucking | dock@mahoningcreektrucking.com | SharePoint Online | SharePoint Online | 203.0.113.18 | Tamaqua | PA | 64502 | Browser | none | False | 7c9337d5-2465-4de4-a1c8-c321977ff3c3 | 0 |   | notApplied |
| 2026-02-02T12:57:12Z | Mahoning Creek Trucking | dispatch@mahoningcreektrucking.com | SharePoint Online | SharePoint Online | 203.0.113.224 | Reading | PA | 64505 | Browser | none | False | 89b722ad-d52b-408b-a95c-3b6849fee863 | 0 |   | notApplied |
| 2026-02-02T13:08:49Z | Stony Run Carriers | jpatterson@stonyruncarriers.com | SharePoint Online | SharePoint Online | 198.51.100.38 | Nazareth | PA | 64507 | Browser | none | True | b4ef61b4-5055-47a1-a6d8-682d603f873f | 0 |   | notApplied |
| 2026-02-02T13:37:10Z | Mahoning Creek Trucking | hr@mahoningcreektrucking.com | One Outlook Web | Office 365 Exchange Online | 192.0.2.169 | Tamaqua | PA | 64502 | Browser | none | False | 6777efa1-c07e-4512-a76f-7834e9df1a7f | 0 |   | notApplied |
| 2026-02-02T13:47:23Z | Kistler Valley Transport | ap@kistlervalleytransport.com | Microsoft Office | Microsoft Graph | 198.51.100.12 | Kutztown | PA | 64502 | Mobile Apps and Desktop clients | none | False | f2868c85-f6f8-4579-a8cb-1445447282cd | 0 |   | notApplied |
| 2026-02-02T13:53:14Z | Kistler Valley Transport | safety@kistlervalleytransport.com | OfficeHome | OfficeHome | 203.0.113.246 | Allentown | PA | 64505 | Browser | none | True | 8f063614-126b-48a2-abc6-ebc28cb4ad42 | 0 |   | notApplied |
| 2026-02-02T14:11:03Z | Stony Run Carriers | gpatterson@stonyruncarriers.com | SharePoint Online | SharePoint Online | 192.0.2.175 | Nazareth | PA | 64502 | Browser | none | True | fc70a18d-404e-4e03-a67b-d3247e4e37ec | 0 |   | notApplied |
| 2026-02-02T14:14:56Z | Kistler Valley Transport | recruiting@kistlervalleytransport.com | Outlook Mobile | Office 365 Exchange Online | 203.0.113.214 | Philadelphia | PA | 64505 | Mobile Apps and Desktop clients | none | True | f7b804a8-6395-4c7c-a5a7-76e60b7bc77e | 0 |   | notApplied |
| 2026-02-02T14:37:40Z | Stony Run Carriers | gpatterson@stonyruncarriers.com | SharePoint Online | SharePoint Online | 198.51.100.38 | Nazareth | PA | 64507 | Browser | none | False | fc70a18d-404e-4e03-a67b-d3247e4e37ec | 0 |   | notApplied |
| 2026-02-02T14:46:44Z | Mahoning Creek Trucking | billing@mahoningcreektrucking.com | Microsoft Office | Microsoft Graph | 203.0.113.248 | Allentown | PA | 64505 | Mobile Apps and Desktop clients | none | False | 641841e4-0bcf-4354-a850-97a0a3b9a84c | 0 |   | notApplied |
| 2026-02-02T15:06:41Z | Mahoning Creek Trucking | bguzman@mahoningcreektrucking.com | Microsoft Office | Microsoft Graph | 203.0.113.18 | Tamaqua | PA | 64502 | Mobile Apps and Desktop clients | none | False | dc74e90e-b41e-44bd-a978-3e22167c63db | 0 |   | notApplied |
| 2026-02-02T15:13:44Z | Kistler Valley Transport | ap@kistlervalleytransport.com | SharePoint Online | SharePoint Online | 198.51.100.12 | Kutztown | PA | 64502 | Browser | none | True | f2868c85-f6f8-4579-a8cb-1445447282cd | 0 |   | notApplied |
| 2026-02-02T15:19:17Z | Kistler Valley Transport | dispatch@kistlervalleytransport.com | Microsoft Teams | Microsoft Teams Services | 198.51.100.12 | Kutztown | PA | 64502 | Mobile Apps and Desktop clients | none | True | f87831a3-adc5-4ecd-a487-63a1a5f03296 | 0 |   | notApplied |
| 2026-02-02T15:28:01Z | Kistler Valley Transport | recruiting@kistlervalleytransport.com | OfficeHome | OfficeHome | 198.51.100.12 | Kutztown | PA | 64502 | Browser | none | False | 64775e8d-b5f6-462a-ab98-9d1d8826554c | 0 |   | notApplied |
| 2026-02-02T15:48:45Z | Kistler Valley Transport | safety@kistlervalleytransport.com | Office 365 Exchange Online | Office 365 Exchange Online | 198.51.100.12 | Kutztown | PA | 64502 | Browser | none | True | 43071be1-e0bf-479d-ae1a-f85d54cc4503 | 0 |   | notApplied |
| 2026-02-02T16:07:44Z | Mahoning Creek Trucking | dock@mahoningcreektrucking.com | Microsoft Office | Microsoft Graph | 203.0.113.18 | Tamaqua | PA | 64502 | Mobile Apps and Desktop clients | none | False | 7c9337d5-2465-4de4-a1c8-c321977ff3c3 | 0 |   | notApplied |
| 2026-02-02T16:14:47Z | Stony Run Carriers | office@stonyruncarriers.com | Microsoft Office | Microsoft Graph | 198.51.100.38 | Nazareth | PA | 64507 | Mobile Apps and Desktop clients | none | True | 7e680d9d-b8bd-4b72-a288-f116a0cd5114 | 0 |   | notApplied |
| 2026-02-02T16:48:50Z | Mahoning Creek Trucking | safety@mahoningcreektrucking.com | One Outlook Web | Office 365 Exchange Online | 203.0.113.18 | Tamaqua | PA | 64502 | Browser | none | False | 26495748-3943-44f8-a2a0-144b98c83c74 | 0 |   | notApplied |
| 2026-02-02T16:56:43Z | Kistler Valley Transport | maint@kistlervalleytransport.com | OfficeHome | OfficeHome | 203.0.113.220 | Philadelphia | PA | 64505 | Browser | none | False | 40115a0a-cf69-45b2-a035-5ffa9a02de5a | 0 |   | notApplied |
| 2026-02-02T17:16:47Z | Mahoning Creek Trucking | safety@mahoningcreektrucking.com | Microsoft Office | Microsoft Graph | 203.0.113.18 | Tamaqua | PA | 64502 | Mobile Apps and Desktop clients | none | False | 26495748-3943-44f8-a2a0-144b98c83c74 | 0 |   | notApplied |
| 2026-02-02T17:24:42Z | Stony Run Carriers | gpatterson@stonyruncarriers.com | Microsoft Office | Microsoft Graph | 203.0.113.238 | Harrisburg | PA | 64505 | Mobile Apps and Desktop clients | none | False | e196a6e8-9340-406f-a952-4368971c46aa | 0 |   | notApplied |
| 2026-02-02T17:31:15Z | Kistler Valley Transport | nights@kistlervalleytransport.com | Microsoft Office | Microsoft Graph | 198.51.100.12 | Kutztown | PA | 64502 | Mobile Apps and Desktop clients | none | False |   | 50126 | Invalid username or password | notApplied |
| 2026-02-02T17:31:44Z | Mahoning Creek Trucking | yard@mahoningcreektrucking.com | Outlook Mobile | Office 365 Exchange Online | 203.0.113.230 | Reading | PA | 64505 | Mobile Apps and Desktop clients | none | False | 0dbb36fa-be77-480e-ac80-a72137ac0bb6 | 0 |   | notApplied |
| 2026-02-02T18:19:37Z | Mahoning Creek Trucking | dispatch@mahoningcreektrucking.com | SharePoint Online | SharePoint Online | 203.0.113.18 | Tamaqua | PA | 64502 | Browser | none | False | 112f1372-4811-43eb-afb9-bdfed13e3788 | 0 |   | notApplied |
| 2026-02-02T18:39:11Z | Mahoning Creek Trucking | dock@mahoningcreektrucking.com | Microsoft Office | Microsoft Graph | 192.0.2.179 | Tamaqua | PA | 64502 | Mobile Apps and Desktop clients | none | False | 7c9337d5-2465-4de4-a1c8-c321977ff3c3 | 0 |   | notApplied |

… (2,495 more rows and more columns in the original file)

## voice\_export\_6\_sites.xlsx

[Open the file](inputs/voice_export_6_sites.xlsx) · Excel workbook, 234 KB

**Sheet: Sites**

| Site | Customer | System | Main number | Extensions | Managed since |
|---|---|---|---|---|---|
| KVTR | Kistler Valley Transport | Hosted | 610-555-0118 | 6 | 2022-06 |
| SYRC | Stony Run Carriers | Hosted | 610-555-0126 | 4 | 2024-03 |
| MHCK | Mahoning Creek Trucking | Premise GW | 570-555-0133 | 7 | 2017-09 |
| LKTG | Lockatong Freight Lines | Hosted | 908-555-0151 | 4 | 2023-01 |
| PKTX | Perkiomen Trail Express | Premise GW | 215-555-0164 | 7 | 2018-04 |
| SWMF | Swatara Motor Freight | Hosted | 717-555-0109 | 4 | 2021-11 |

**Sheet: CDR**

| Site | Start (site clock) | Dir | From | To | Answered by | Forwarded to | Dur (s) | Result |
|---|---|---|---|---|---|---|---|---|
| KVTR | 2026-01-30 14:00 | In | 610-555-0140 | 610-555-0118 | 104 |   | 110 | Answered |
| SWMF | 2026-02-01 07:03 | In | 704-555-0190 | 717-555-0109 | 22 |   | 228 | Answered |
| SWMF | 2026-02-01 07:08 | In | 614-555-0145 | 717-555-0109 | VM |   | 152 | Voicemail |
| SWMF | 2026-02-01 10:41 | In | 704-555-0196 | 717-555-0109 | VM |   | 238 | Voicemail |
| MHCK | 2026-02-01 11:21 | In | 302-555-0149 | 570-555-0133 | 202 |   | 206 | Answered |
| SYRC | 2026-02-01 11:32 | Out | 610-555-0126 | 704-555-0190 | 102 |   | 351 | Answered |
| LKTG | 2026-02-01 12:05 | In | 704-555-0190 | 908-555-0151 | 14 |   | 261 | Answered |
| KVTR | 2026-02-01 12:39 | In | 610-555-0141 | 610-555-0118 | 101 |   | 161 | Answered |
| PKTX | 2026-02-01 12:44 | In | 215-555-0142 | 215-555-0164 | 302 |   | 122 | Answered |
| KVTR | 2026-02-01 12:45 | Out | 610-555-0118 | 410-555-0109 | 104 |   | 19 | Answered |
| MHCK | 2026-02-01 13:06 | In | 484-555-0177 | 570-555-0133 | 205 |   | 391 | Answered |
| LKTG | 2026-02-01 13:38 | Out | 908-555-0151 | 484-555-0112 | 10 |   | 85 | Answered |
| PKTX | 2026-02-01 14:56 | In | 484-555-0138 | 215-555-0164 | VM |   | 178 | Voicemail |
| KVTR | 2026-02-01 17:01 | In | 410-555-0109 | 610-555-0118 | 104 |   | 64 | Answered |
| KVTR | 2026-02-02 07:02 | In | 908-555-0190 | 610-555-0118 | VM |   | 181 | Voicemail |
| LKTG | 2026-02-02 07:03 | In | 484-555-0138 | 908-555-0151 | VM |   | 246 | Voicemail |
| SWMF | 2026-02-02 07:11 | In | 908-555-0190 | 717-555-0109 | 21 |   | 409 | Answered |
| MHCK | 2026-02-02 07:13 | Out | 570-555-0133 | 215-555-0117 | 205 |   | 13 | Answered |
| KVTR | 2026-02-02 07:13 | Out | 610-555-0118 | 704-555-0142 | 104 |   | 147 | Answered |
| KVTR | 2026-02-02 07:19 | Out | 610-555-0118 | 614-555-0160 | 101 |   | 165 | Answered |
| PKTX | 2026-02-02 07:22 | Out | 215-555-0164 | 215-555-0195 | 302 |   | 319 | Answered |
| KVTR | 2026-02-02 07:28 | Out | 610-555-0118 | 302-555-0193 | 104 |   | 357 | No answer |
| SWMF | 2026-02-02 07:31 | In | 704-555-0196 | 717-555-0109 | 21 |   | 173 | Answered |
| SWMF | 2026-02-02 07:37 | Out | 717-555-0109 | 614-555-0146 | 21 |   | 255 | Answered |
| KVTR | 2026-02-02 07:47 | In | 215-555-0199 | 610-555-0118 | 104 |   | 176 | Answered |
| MHCK | 2026-02-02 07:48 | Out | 570-555-0133 | 201-555-0157 | 201 |   | 166 | Answered |
| LKTG | 2026-02-02 07:52 | Out | 908-555-0151 | 614-555-0146 | 14 |   | 144 | Answered |
| KVTR | 2026-02-02 08:02 | In | 410-555-0109 | 610-555-0118 | 101 |   | 201 | Answered |
| KVTR | 2026-02-02 08:09 | In | 570-555-0127 | 610-555-0118 | 102 |   | 27 | Answered |
| PKTX | 2026-02-02 08:14 | Out | 215-555-0164 | 302-555-0198 | 301 |   | 364 | Answered |
| SWMF | 2026-02-02 08:19 | Out | 717-555-0109 | 908-555-0190 | 21 |   | 126 | Answered |
| PKTX | 2026-02-02 08:24 | In | 302-555-0193 | 215-555-0164 | 301 |   | 271 | Answered |
| SYRC | 2026-02-02 08:27 | In | 704-555-0196 | 610-555-0126 | 102 |   | 327 | Answered |
| LKTG | 2026-02-02 08:32 | In | 704-555-0190 | 908-555-0151 | VM |   | 44 | Voicemail |
| SYRC | 2026-02-02 08:36 | In | 717-555-0124 | 610-555-0126 | 102 |   | 283 | Answered |
| MHCK | 2026-02-02 08:45 | In | 484-555-0112 | 570-555-0133 | VM |   | 29 | Voicemail |
| MHCK | 2026-02-02 08:47 | Out | 570-555-0133 | 908-555-0190 | 201 |   | 42 | Answered |
| PKTX | 2026-02-02 08:58 | In | 201-555-0178 | 215-555-0164 | VM |   | 156 | Voicemail |
| PKTX | 2026-02-02 09:08 | In | 215-555-0176 | 215-555-0164 | 302 |   | 287 | Answered |
| PKTX | 2026-02-02 09:09 | In | 614-555-0134 | 215-555-0164 | 301 |   | 325 | Answered |
| LKTG | 2026-02-02 09:21 | In | 215-555-0195 | 908-555-0151 | 10 |   | 374 | Answered |
| MHCK | 2026-02-02 09:32 | In | 302-555-0137 | 570-555-0133 | VM |   | 66 | Voicemail |
| SYRC | 2026-02-02 09:38 | In | 908-555-0193 | 610-555-0126 | 102 |   | 364 | Answered |
| MHCK | 2026-02-02 09:43 | Out | 570-555-0133 | 610-555-0157 | 205 |   | 107 | No answer |
| LKTG | 2026-02-02 09:44 | In | 302-555-0137 | 908-555-0151 | 14 |   | 242 | Answered |
| MHCK | 2026-02-02 09:44 | Out | 570-555-0133 | 201-555-0197 | 201 |   | 263 | No answer |
| LKTG | 2026-02-02 09:45 | In | 717-555-0124 | 908-555-0151 | VM |   | 159 | Voicemail |
| KVTR | 2026-02-02 09:46 | In | 704-555-0153 | 610-555-0118 | 104 |   | 371 | Answered |
| PKTX | 2026-02-02 09:47 | Out | 215-555-0164 | 484-555-0138 | 302 |   | 170 | Answered |
| KVTR | 2026-02-02 09:58 | Out | 610-555-0118 | 484-555-0112 | 104 |   | 319 | No answer |
| SWMF | 2026-02-02 10:00 | In | 201-555-0197 | 717-555-0109 | 22 |   | 65 | Answered |
| SWMF | 2026-02-02 10:01 | In | 704-555-0196 | 717-555-0109 | 22 |   | 253 | Answered |
| MHCK | 2026-02-02 10:07 | In | 717-555-0133 | 570-555-0133 | 202 |   | 259 | Answered |
| MHCK | 2026-02-02 10:12 | Out | 570-555-0133 | 717-555-0124 | 205 |   | 32 | No answer |
| LKTG | 2026-02-02 10:13 | In | 201-555-0197 | 908-555-0151 | 14 |   | 329 | Answered |
| SWMF | 2026-02-02 10:13 | In | 484-555-0138 | 717-555-0109 | 21 |   | 226 | Answered |
| PKTX | 2026-02-02 10:22 | In | 908-555-0190 | 215-555-0164 | 302 |   | 125 | Answered |
| MHCK | 2026-02-02 10:22 | Out | 570-555-0133 | 215-555-0181 | 201 |   | 215 | Answered |
| SWMF | 2026-02-02 10:30 | Out | 717-555-0109 | 614-555-0145 | 21 |   | 376 | Answered |

… (4,558 more rows in the original file)

**Sheet: Config changes**

| Site | Changed (site clock) | Object | Action | Old value | New value | Changed by | From IP |
|---|---|---|---|---|---|---|---|
| LKTG | 2026-02-02 08:40 | Admin portal | Login |   |   | admin | 192.0.2.41 |
| LKTG | 2026-02-02 08:41 | Extension | Edit |   | ext 11 display name | admin | 192.0.2.41 |
| KVTR | 2026-02-02 12:25 | Admin portal | Login |   |   | admin | 198.51.100.12 |
| PKTX | 2026-02-02 12:26 | Admin portal | Login |   |   | admin | 192.0.2.77 |
| KVTR | 2026-02-02 12:26 | Auto attendant | Upload |   | greeting\_102.wav | admin | 198.51.100.12 |
| PKTX | 2026-02-02 12:27 | Voicemail PIN | Reset |   | ext 302 | admin | 192.0.2.77 |
| PKTX | 2026-02-03 08:20 | Admin portal | Login |   |   | admin | 192.0.2.77 |
| PKTX | 2026-02-03 08:22 | Extension | Edit |   | ext 302 display name | admin | 192.0.2.77 |
| SYRC | 2026-02-03 09:10 | Admin portal | Login |   |   | admin | 198.51.100.38 |
| SYRC | 2026-02-03 09:11 | Extension | Edit |   | ext 102 display name | admin | 198.51.100.38 |
| MHCK | 2026-02-03 09:29 | Admin portal | Login |   |   | admin | 203.0.113.18 |
| MHCK | 2026-02-03 09:30 | Holiday schedule | Edit |   | Presidents' Day open | admin | 203.0.113.18 |
| SYRC | 2026-02-03 10:10 | Selective call forward | Add |   | caller in (484-555-0120) -&gt; ext 102 | admin | 198.51.100.38 |
| SYRC | 2026-02-04 09:46 | Admin portal | Login |   |   | admin | 198.51.100.38 |
| SYRC | 2026-02-04 09:47 | Ring group | Edit |   | order 101 | admin | 198.51.100.38 |
| SWMF | 2026-02-04 10:42 | Admin portal | Login |   |   | admin | 203.0.113.130 |
| SWMF | 2026-02-04 10:43 | Extension | Edit |   | ext 21 display name | admin | 203.0.113.130 |
| SWMF | 2026-02-04 12:00 | Call forward all | On |   | 717-555-0166 | ext 21 | 203.0.113.130 |
| SWMF | 2026-02-04 12:46 | Call forward all | Off | 717-555-0166 |   | ext 21 | 203.0.113.130 |
| SWMF | 2026-02-04 13:09 | Admin portal | Login |   |   | admin | 203.0.113.130 |
| SWMF | 2026-02-04 13:10 | Holiday schedule | Edit |   | Presidents' Day open | admin | 203.0.113.130 |
| PKTX | 2026-02-04 14:32 | Admin portal | Login |   |   | admin | 192.0.2.77 |
| PKTX | 2026-02-04 14:32 | Holiday schedule | Edit |   | Presidents' Day open | admin | 192.0.2.77 |
| KVTR | 2026-02-04 15:06 | Admin portal | Login |   |   | admin | 198.51.100.12 |
| KVTR | 2026-02-04 15:07 | Voicemail PIN | Reset |   | ext 104 | admin | 198.51.100.12 |
| SWMF | 2026-02-05 12:04 | Call forward all | On |   | 717-555-0166 | ext 21 | 203.0.113.130 |
| SWMF | 2026-02-05 12:44 | Call forward all | Off | 717-555-0166 |   | ext 21 | 203.0.113.130 |
| SWMF | 2026-02-06 09:10 | Admin portal | Login |   |   | admin | 203.0.113.130 |
| SWMF | 2026-02-06 09:11 | Ring group | Edit |   | order 21 | admin | 203.0.113.130 |
| SWMF | 2026-02-06 12:02 | Call forward all | On |   | 717-555-0166 | ext 21 | 203.0.113.130 |
| SWMF | 2026-02-06 12:55 | Call forward all | Off | 717-555-0166 |   | ext 21 | 203.0.113.130 |
| MHCK | 2026-02-06 16:02 | Admin portal | Login |   |   | admin | 203.0.113.18 |
| MHCK | 2026-02-06 16:03 | Holiday schedule | Edit |   | Presidents' Day open | admin | 203.0.113.18 |
| MHCK | 2026-02-09 09:02 | Selective call forward | Add |   | caller in (570-555-0102, 570-555-0103) -&gt; ext 205 | admin | 203.0.113.18 |
| SWMF | 2026-02-09 12:06 | Call forward all | On |   | 717-555-0166 | ext 21 | 203.0.113.130 |
| SWMF | 2026-02-09 13:06 | Call forward all | Off | 717-555-0166 |   | ext 21 | 203.0.113.130 |
| KVTR | 2026-02-09 13:34 | Admin portal | Login |   |   | admin | 198.51.100.12 |
| KVTR | 2026-02-09 13:35 | Voicemail PIN | Reset |   | ext 101 | admin | 198.51.100.12 |
| SWMF | 2026-02-10 12:01 | Call forward all | On |   | 717-555-0166 | ext 21 | 203.0.113.130 |
| SWMF | 2026-02-10 12:56 | Call forward all | Off | 717-555-0166 |   | ext 21 | 203.0.113.130 |
| KVTR | 2026-02-10 16:21 | Admin portal | Login |   |   | admin | 198.51.100.12 |
| KVTR | 2026-02-10 16:22 | Auto attendant | Upload |   | greeting\_102.wav | admin | 198.51.100.12 |
| KVTR | 2026-02-10 21:31 | Admin portal | Password reset by email |   |   | admin | 198.51.100.23 |
| MHCK | 2026-02-11 08:44 | Admin portal | Login |   |   | admin | 203.0.113.18 |
| MHCK | 2026-02-11 08:46 | Auto attendant | Upload |   | greeting\_205.wav | admin | 203.0.113.18 |
| SWMF | 2026-02-11 12:00 | Call forward all | On |   | 717-555-0166 | ext 21 | 203.0.113.130 |
| SWMF | 2026-02-11 12:49 | Call forward all | Off | 717-555-0166 |   | ext 21 | 203.0.113.130 |
| SYRC | 2026-02-11 16:13 | Admin portal | Login |   |   | admin | 198.51.100.38 |
| SYRC | 2026-02-11 16:14 | Holiday schedule | Edit |   | Presidents' Day open | admin | 198.51.100.38 |
| SWMF | 2026-02-12 08:15 | Admin portal | Login |   |   | admin | 203.0.113.130 |
| SWMF | 2026-02-12 08:17 | Holiday schedule | Edit |   | Presidents' Day open | admin | 203.0.113.130 |
| PKTX | 2026-02-12 11:19 | Admin portal | Login |   |   | admin | 192.0.2.77 |
| PKTX | 2026-02-12 11:20 | Holiday schedule | Edit |   | Presidents' Day open | admin | 192.0.2.77 |
| SWMF | 2026-02-12 12:11 | Call forward all | On |   | 717-555-0166 | ext 21 | 203.0.113.130 |
| SWMF | 2026-02-12 13:03 | Call forward all | Off | 717-555-0166 |   | ext 21 | 203.0.113.130 |
| PKTX | 2026-02-13 08:57 | Admin portal | Login |   |   | admin | 192.0.2.77 |
| PKTX | 2026-02-13 08:58 | Extension | Edit |   | ext 302 display name | admin | 192.0.2.77 |
| KVTR | 2026-02-13 09:45 | Admin portal | Login |   |   | admin | 198.51.100.23 |
| KVTR | 2026-02-13 09:46 | Selective call forward | Add |   | caller in (610-555-0140, 610-555-0141) -&gt; 973-555-0146 | admin | 198.51.100.23 |

… (162 more rows in the original file)

## waybridge\_audit\_2026-02-01\_2026-03-17.csv

[Open the file](inputs/waybridge_audit_2026-02-01_2026-03-17.csv) · CSV table, 980 KB

| event\_utc | event\_id | org | actor | session | src\_ip | event | load\_no | detail |
|---|---|---|---|---|---|---|---|---|
| 2026-02-01T06:16:55Z | 88120402 | Tulpehocken Trucking | dispatch@tulpehockentrucking.com |   | 198.51.100.170 | LOAD.VIEW | SR26-10431 | tab=summary |
| 2026-02-01T07:57:02Z | 88120406 | Kistler Valley Transport | dispatch@kistlervalleytransport.com |   | 198.51.100.12 | LOAD.VIEW | SR26-10423 | tab=summary |
| 2026-02-01T11:24:38Z | 88120407 | Saucon Ridge Logistics | mkessler@sauconridge |   | 198.51.100.140 | LOAD.VIEW | SR26-10423 | tab=status |
| 2026-02-01T12:45:38Z | 88120408 | Kistler Valley Transport | dispatch@kistlervalleytransport.com |   | 198.51.100.12 | LOAD.VIEW | SR26-10429 | tab=docs |
| 2026-02-01T13:32:19Z | 88120413 | Saucon Ridge Logistics | tdubois@sauconridge | bad438c3 | 198.51.100.140 | LOGIN |   | mfa=app; portal=broker |
| 2026-02-01T13:56:45Z | 88120421 | Swatara Motor Freight | dispatch@swataramotorfreight.com |   | 203.0.113.130 | LOAD.VIEW | SR26-10425 | tab=status |
| 2026-02-01T14:25:52Z | 88120424 | Tohickon Transfer | ops@tohickontransfer.com | a07495c3 | 192.0.2.112 | LOGIN |   | mfa=n/a; portal=carrier |
| 2026-02-01T14:34:17Z | 88120425 | Tohickon Transfer | ops@tohickontransfer.com | a07495c3 | 192.0.2.112 | BOARD.SEARCH |   | lane=CLT; results=12 |
| 2026-02-01T16:46:52Z | 88120432 | Saucon Ridge Logistics | shipper-dock |   | - | PICKUP.CONFIRMED | SR26-10413 | truck=210; seal=9604122 |
| 2026-02-01T17:04:34Z | 88120434 | system | waybridge |   | - | GEOFENCE.DEPART | SR26-10413 |   |
| 2026-02-01T17:25:55Z | 88120441 | Saucon Ridge Logistics | jsimmons@sauconridge |   | 198.51.100.140 | TRACK.VIEW | SR26-10413 |   |
| 2026-02-01T17:27:46Z | 88120448 | Swatara Motor Freight | dispatch@swataramotorfreight.com |   | 203.0.113.223 | LOAD.VIEW | SR26-10425 | tab=docs |
| 2026-02-01T17:42:26Z | 88120452 | Saucon Ridge Logistics | jsimmons@sauconridge |   | 198.51.100.140 | CALL.LOGGED | SR26-10413 | purpose=check call; dialed=610-555-0118; from=610-555-0141; placed=17:39Z; outcome=on time |
| 2026-02-01T17:45:09Z | 88120458 | Perkiomen Trail Express | dispatch@perkiomentrail.com | 164e435d | 192.0.2.77 | LOGIN |   | mfa=n/a; portal=carrier |
| 2026-02-01T18:49:41Z | 88120460 | Saucon Ridge Logistics | jsimmons@sauconridge |   | 198.51.100.140 | TRACK.VIEW | SR26-10413 |   |
| 2026-02-01T19:32:20Z | 88120464 | Saucon Ridge Logistics | jsimmons@sauconridge |   | 198.51.100.140 | TRACK.VIEW | SR26-10413 |   |
| 2026-02-01T19:52:53Z | 88120465 | Saucon Ridge Logistics | jsimmons@sauconridge |   | 198.51.100.140 | TRACK.VIEW | SR26-10413 |   |
| 2026-02-01T20:09:01Z | 88120469 | Saucon Ridge Logistics | jsimmons@sauconridge |   | 198.51.100.140 | TRACK.VIEW | SR26-10413 |   |
| 2026-02-01T20:15:09Z | 88120470 | Lockatong Freight Lines | loads@lockatongfreight.com |   | 192.0.2.41 | LOAD.VIEW | SR26-10417 | tab=summary |
| 2026-02-01T21:27:01Z | 88120474 | Catawissa Carriers | loads@catawissacarriers.com | 86ad9306 | 203.0.113.152 | LOGIN |   | mfa=n/a; portal=carrier |
| 2026-02-01T21:35:18Z | 88120475 | Catawissa Carriers | loads@catawissacarriers.com | 86ad9306 | 203.0.113.152 | BOARD.SEARCH |   | lane=ATL; results=9 |
| 2026-02-01T21:57:35Z | 88120481 | Saucon Ridge Logistics | jsimmons@sauconridge |   | 198.51.100.140 | TRACK.VIEW | SR26-10413 |   |
| 2026-02-01T22:02:53Z | 88120490 | Swatara Motor Freight | dispatch@swataramotorfreight.com |   | 203.0.113.130 | LOAD.VIEW | SR26-10425 | tab=docs |
| 2026-02-01T22:08:40Z | 88120496 | Big Boulder Cartage | dispatch@bigbouldercartage.com | fdb32fcc | 203.0.113.160 | LOGIN |   | mfa=n/a; portal=carrier |
| 2026-02-01T22:10:06Z | 88120505 | Big Boulder Cartage | dispatch@bigbouldercartage.com | fdb32fcc | 203.0.113.160 | BOARD.SEARCH |   | lane=IND; results=0 |
| 2026-02-01T22:12:13Z | 88120510 | Big Boulder Cartage | dispatch@bigbouldercartage.com | fdb32fcc | 203.0.113.160 | BOARD.SEARCH |   | lane=ATL; results=1 |
| 2026-02-01T22:18:18Z | 88120516 | Big Boulder Cartage | dispatch@bigbouldercartage.com | fdb32fcc | 203.0.113.160 | BOARD.SEARCH |   | lane=RIC; results=9 |
| 2026-02-01T22:21:08Z | 88120521 | Big Boulder Cartage | dispatch@bigbouldercartage.com | fdb32fcc | 203.0.113.160 | BOARD.SEARCH |   | lane=JOL; results=2 |
| 2026-02-01T22:34:00Z | 88120524 | Saucon Ridge Logistics | jsimmons@sauconridge |   | 198.51.100.140 | LOAD.VIEW | SR26-10431 | tab=status |
| 2026-02-01T22:42:20Z | 88120529 | Lockatong Freight Lines | loads@lockatongfreight.com | 2aaadf4d | 192.0.2.41 | LOGIN |   | mfa=n/a; portal=carrier |
| 2026-02-01T22:45:37Z | 88120538 | Lockatong Freight Lines | loads@lockatongfreight.com | 2aaadf4d | 192.0.2.41 | BOARD.SEARCH |   | lane=IND; results=10 |
| 2026-02-01T22:49:42Z | 88120545 | Lockatong Freight Lines | loads@lockatongfreight.com | 2aaadf4d | 192.0.2.41 | BOARD.SEARCH |   | lane=CLT; results=4 |
| 2026-02-01T22:51:49Z | 88120552 | Lockatong Freight Lines | loads@lockatongfreight.com | 2aaadf4d | 192.0.2.41 | BOARD.SEARCH |   | lane=ATL; results=9 |
| 2026-02-01T22:54:48Z | 88120560 | Lockatong Freight Lines | loads@lockatongfreight.com |   | 192.0.2.203 | LOAD.VIEW | SR26-10417 | tab=status |
| 2026-02-01T23:26:33Z | 88120562 | system | waybridge |   | - | GEOFENCE.ARRIVE | SR26-10413 |   |
| 2026-02-01T23:45:54Z | 88120563 | Mahoning Creek Trucking | dispatch@mahoningcreektrucking.com | bb148a9b | 203.0.113.18 | LOGIN |   | mfa=n/a; portal=carrier |
| 2026-02-01T23:58:23Z | 88120566 | Mahoning Creek Trucking | dispatch@mahoningcreektrucking.com | bb148a9b | 203.0.113.18 | BOARD.SEARCH |   | lane=CLT; results=8 |
| 2026-02-01T23:58:30Z | 88120569 | Mahoning Creek Trucking | dispatch@mahoningcreektrucking.com | bb148a9b | 203.0.113.18 | BOARD.SEARCH |   | lane=COL; results=3 |
| 2026-02-02T01:31:49Z | 88120570 | Kistler Valley Transport | Marcus Kuhns |   | 203.0.113.246 | POD.UPLOADED | SR26-10413 | pages=3 |
| 2026-02-02T02:34:39Z | 88120575 | Tulpehocken Trucking | dispatch@tulpehockentrucking.com |   | 198.51.100.170 | LOAD.VIEW | SR26-10431 | tab=summary |
| 2026-02-02T02:43:05Z | 88120577 | system | waybridge |   | - | STATUS.DELIVERED | SR26-10413 |   |
| 2026-02-02T05:21:21Z | 88120580 | Saucon Ridge Logistics | jsimmons@sauconridge |   | 198.51.100.140 | LOAD.VIEW | SR26-10425 | tab=summary |
| 2026-02-02T08:01:59Z | 88120589 | Saucon Ridge Logistics | akline@sauconridge | 3e58a3bc | 198.51.100.140 | TENDER.POSTED | SR26-10437 | lane=JOL; equip=53V; value=68250 |
| 2026-02-02T08:45:25Z | 88120596 | Saucon Ridge Logistics | mkessler@sauconridge | 734a710e | 198.51.100.140 | TENDER.POSTED | SR26-10435 | lane=SYR; equip=53V; value=41800 |
| 2026-02-02T09:58:47Z | 88120598 | Saucon Ridge Logistics | mkessler@sauconridge |   | 198.51.100.140 | LOAD.VIEW | SR26-10425 | tab=summary |
| 2026-02-02T10:11:59Z | 88120604 | Saucon Ridge Logistics | tdubois@sauconridge | 0c73d89d | 198.51.100.140 | TENDER.POSTED | SR26-10443 | lane=JOL; equip=53V; value=45500 |
| 2026-02-02T10:20:08Z | 88120613 | Saucon Ridge Logistics | mkessler@sauconridge | 4c28cfe0 | 198.51.100.140 | TENDER.POSTED | SR26-10453 | lane=JOL; equip=53V; value=20000 |
| 2026-02-02T10:21:44Z | 88120621 | Saucon Ridge Logistics | mkessler@sauconridge | f69d8bcd | 198.51.100.140 | TENDER.POSTED | SR26-10449 | lane=RIC; equip=53V; value=56250 |
| 2026-02-02T11:01:45Z | 88120629 | Perkiomen Trail Express | dispatch@perkiomentrail.com | 81686b19 | 192.0.2.77 | LOGIN |   | mfa=n/a; portal=carrier |
| 2026-02-02T11:07:49Z | 88120632 | Saucon Ridge Logistics | mkessler@sauconridge | af269713 | 198.51.100.140 | TENDER.POSTED | SR26-10447 | lane=SYR; equip=53V; value=21400 |
| 2026-02-02T11:10:13Z | 88120634 | Perkiomen Trail Express | dispatch@perkiomentrail.com | 81686b19 | 192.0.2.77 | BOARD.SEARCH |   | lane=ATL; results=9 |
| 2026-02-02T11:10:55Z | 88120641 | Perkiomen Trail Express | dispatch@perkiomentrail.com | 81686b19 | 192.0.2.77 | BOARD.SEARCH |   | lane=PIT; results=13 |
| 2026-02-02T11:14:29Z | 88120650 | Stony Run Carriers | gpatterson@stonyruncarriers.com | cb948f70 | 198.51.100.38 | LOGIN |   | mfa=n/a; portal=carrier |
| 2026-02-02T11:23:08Z | 88120656 | Stony Run Carriers | gpatterson@stonyruncarriers.com | cb948f70 | 198.51.100.38 | BOARD.SEARCH |   | lane=COL; results=3 |
| 2026-02-02T11:38:04Z | 88120665 | Kistler Valley Transport | dispatch@kistlervalleytransport.com | 2e87a6bc | 198.51.100.12 | LOGIN |   | mfa=n/a; portal=carrier |
| 2026-02-02T11:46:29Z | 88120667 | Kistler Valley Transport | dispatch@kistlervalleytransport.com | 2e87a6bc | 198.51.100.12 | BOARD.SEARCH |   | lane=WOR; results=6 |
| 2026-02-02T11:48:11Z | 88120670 | Kistler Valley Transport | dispatch@kistlervalleytransport.com | 2e87a6bc | 198.51.100.12 | BOARD.SEARCH |   | lane=JOL; results=7 |
| 2026-02-02T11:51:58Z | 88120678 | Kistler Valley Transport | dispatch@kistlervalleytransport.com | 2e87a6bc | 198.51.100.12 | BOARD.SEARCH |   | lane=RIC; results=4 |
| 2026-02-02T12:10:39Z | 88120681 | Saucon Ridge Logistics | akline@sauconridge | 63be8120 | 198.51.100.140 | LOGIN |   | mfa=app; portal=broker |

… (7,650 more rows in the original file)

## waybridge\_loads\_saucon\_ridge.xlsx

[Open the file](inputs/waybridge_loads_saucon_ridge.xlsx) · Excel workbook, 29 KB

**Sheet: Loads**

| Load # | Status | Customer | Commodity | Declared value | Origin | Origin city | Destination | Dest city | Miles | Carrier | SCAC | Truck | Driver | Driver cell | Pickup (local) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SR26-10413 | DELIVERED | Oriole Beverage Group | Energy drinks | 107000 | Tradeport North 3 | Nazareth, PA | Northlake Park B | Ashland, VA | 318 | Kistler Valley Transport | KVTR | 210 | Marcus Kuhns | 610-555-0101 | 2026-02-01 11:40 |
| SR26-10417 | DELIVERED | Dunmore Tool | PVC fittings | 47250 | Arcadia West Whse | Upper Macungie, PA | Westlake Commerce Center | Charlotte, NC | 548 | Lockatong Freight Lines | LKTG | 712 | Vic Osei | 717-555-0156 | 2026-02-02 09:00 |
| SR26-10419 | DELIVERED | Wexcombe Consumer Brands | Dry grocery mix | 66400 | Arcadia West Whse | Upper Macungie, PA | Westlake Commerce Center | Charlotte, NC | 548 | Stony Run Carriers | SYRC | 11 | Darnell Osei | 908-555-0122 | 2026-02-02 09:05 |
| SR26-10423 | DELIVERED | Larkmoor Grocery | Laundry detergent | 74000 | LVIP VII Bldg 4 | Bethlehem, PA | Leetsdale Ind. Park 9 | Leetsdale, PA | 292 | Kistler Valley Transport | KVTR | 210 | Marcus Kuhns | 610-555-0101 | 2026-02-02 12:20 |
| SR26-10425 | DELIVERED | Larkmoor Grocery | Canned vegetables | 51000 | Boulder Dr Whse | Breinigsville, PA | Leetsdale Ind. Park 9 | Leetsdale, PA | 292 | Swatara Motor Freight | SWMF | 305 | Darnell Dietrich | 717-555-0105 | 2026-02-02 12:35 |
| SR26-10429 | DELIVERED | Brightwater Foods | Snack foods | 42500 | Arcadia West Whse | Upper Macungie, PA | Steelway Blvd Whse | Liverpool, NY | 212 | Kistler Valley Transport | KVTR | 208 | Leon Wirth | 908-555-0128 | 2026-02-02 16:55 |
| SR26-10431 | DELIVERED | Wexcombe Consumer Brands | Snack foods | 58400 | Willow Park Rd DC | Bethlehem, PA | Steelway Blvd Whse | Liverpool, NY | 212 | Tulpehocken Trucking | TLPH | 502 | Anita Colon | 610-555-0104 | 2026-02-02 17:25 |
| SR26-10435 | DELIVERED | Wexcombe Consumer Brands | Pet food | 41800 | Willow Park Rd DC | Bethlehem, PA | Steelway Blvd Whse | Liverpool, NY | 212 | Kistler Valley Transport | KVTR | 208 | Leon Wirth | 908-555-0128 | 2026-02-03 09:10 |
| SR26-10437 | DELIVERED | Wexcombe Consumer Brands | Dry grocery mix | 68250 | Fogelsville Cold 1 | Fogelsville, PA | CenterPoint Bldg 11 | Joliet, IL | 735 | Kistler Valley Transport | KVTR | 212 | Glenn Delgado | 484-555-0118 | 2026-02-03 09:30 |
| SR26-10441 | DELIVERED | Wexcombe Consumer Brands | Pet food | 43400 | Boulder Dr Whse | Breinigsville, PA | Leetsdale Ind. Park 9 | Leetsdale, PA | 292 | Tulpehocken Trucking | TLPH | 504 | Dale Colon | 484-555-0174 | 2026-02-03 12:25 |
| SR26-10443 | DELIVERED | Wexcombe Consumer Brands | Dry grocery mix | 45500 | Willow Park Rd DC | Bethlehem, PA | CenterPoint Bldg 11 | Joliet, IL | 735 | Perkiomen Trail Express | PKTX | 52 | Wes Dietrich | 717-555-0131 | 2026-02-03 14:55 |
| SR26-10447 | DELIVERED | Oriole Beverage Group | Bottled water | 21400 | Fogelsville Cold 1 | Fogelsville, PA | Steelway Blvd Whse | Liverpool, NY | 212 | Tohickon Transfer | THKN | 25 | Dwight Schaffer | 717-555-0109 | 2026-02-03 15:40 |
| SR26-10449 | DELIVERED | Brightwater Foods | Dry grocery mix | 56250 | LVIP VII Bldg 4 | Bethlehem, PA | Northlake Park B | Ashland, VA | 318 | Little Gap Express | LGPX | 8 | Nate Kuhns | 908-555-0194 | 2026-02-03 15:50 |
| SR26-10453 | DELIVERED | Northgate Paper | Corrugated sheets | 20000 | Nestle Way Bldg C | Breinigsville, PA | CenterPoint Bldg 11 | Joliet, IL | 735 | Lockatong Freight Lines | LKTG | 713 | Wes Krause | 570-555-0183 | 2026-02-03 17:00 |
| SR26-10455 | DELIVERED | Brightwater Foods | Laundry detergent | 63000 | Tradeport North 3 | Nazareth, PA | Rickenbacker DC 4 | Groveport, OH | 505 | Swatara Motor Freight | SWMF | 305 | Darnell Dietrich | 717-555-0105 | 2026-02-04 11:30 |
| SR26-10459 | DELIVERED | Northgate Paper | Paper towels / tissue | 24800 | Arcadia West Whse | Upper Macungie, PA | AllPoints Midwest 6 | Plainfield, IN | 655 | Mahoning Creek Trucking | MHCK | 406 | Ray Kuhns | 610-555-0137 | 2026-02-04 16:30 |
| SR26-10461 | DELIVERED | Wexcombe Consumer Brands | Pet food | 62400 | Arcadia West Whse | Upper Macungie, PA | Leetsdale Ind. Park 9 | Leetsdale, PA | 292 | Catawissa Carriers | CTWS | 80 | Hector Kuhns | 717-555-0170 | 2026-02-04 16:50 |
| SR26-10465 | DELIVERED | Dunmore Tool | Power tools | 168250 | Tradeport North 3 | Nazareth, PA | Westlake Commerce Center | Charlotte, NC | 548 | Swatara Motor Freight | SWMF | 304 | Curt Hoch | 570-555-0154 | 2026-02-04 17:35 |
| SR26-10467 | DELIVERED | Larkmoor Grocery | Canned vegetables | 47800 | LVIP VII Bldg 4 | Bethlehem, PA | Northlake Park B | Ashland, VA | 318 | Blackrock Linehaul | BKRL | 610 | Tomas Bascom | 484-555-0106 | 2026-02-05 11:05 |
| SR26-10471 | DELIVERED | Estell Beauty | Cosmetics | 269000 | Tradeport North 3 | Nazareth, PA | Rickenbacker DC 4 | Groveport, OH | 505 | Tohickon Transfer | THKN | 22 | Ramon Alvarez | 570-555-0169 | 2026-02-05 15:50 |
| SR26-10473 | DELIVERED | Larkmoor Grocery | Snack foods | 61400 | Iron Run DC 2 | Breinigsville, PA | Rickenbacker DC 4 | Groveport, OH | 505 | Kistler Valley Transport | KVTR | 208 | Leon Wirth | 908-555-0128 | 2026-02-05 15:55 |
| SR26-10477 | DELIVERED | Brightwater Foods | Snack foods | 44400 | Nestle Way Bldg C | Breinigsville, PA | Rickenbacker DC 4 | Groveport, OH | 505 | Stony Run Carriers | SYRC | 10 | Tomas Schaffer | 717-555-0199 | 2026-02-05 16:10 |
| SR26-10479 | DELIVERED | Northgate Paper | Corrugated sheets | 20500 | Willow Park Rd DC | Bethlehem, PA | Leetsdale Ind. Park 9 | Leetsdale, PA | 292 | Swatara Motor Freight | SWMF | 303 | Darnell Dietrich | 717-555-0108 | 2026-02-05 16:30 |
| SR26-10483 | DELIVERED | Brightwater Foods | Dry grocery mix | 57000 | Iron Run DC 2 | Breinigsville, PA | Northlake Park B | Ashland, VA | 318 | Kistler Valley Transport | KVTR | 214 | Hector Bortz | 484-555-0194 | 2026-02-06 08:35 |
| SR26-10485 | DELIVERED | Northgate Paper | Paper towels / tissue | 28500 | LVIP VII Bldg 4 | Bethlehem, PA | AllPoints Midwest 6 | Plainfield, IN | 655 | Stony Run Carriers | SYRC | 12 | Pete Schaffer | 908-555-0164 | 2026-02-06 09:45 |
| SR26-10489 | DELIVERED | Tannerfield Home | Flat-pack furniture | 66500 | Fogelsville Cold 1 | Fogelsville, PA | Westlake Commerce Center | Charlotte, NC | 548 | Swatara Motor Freight | SWMF | 306 | Leon Wirth | 717-555-0167 | 2026-02-06 10:45 |
| SR26-10491 | DELIVERED | Oriole Beverage Group | Bottled water | 23000 | Nestle Way Bldg C | Breinigsville, PA | Leetsdale Ind. Park 9 | Leetsdale, PA | 292 | Swatara Motor Freight | SWMF | 302 | Ramon Moyer | 717-555-0155 | 2026-02-06 11:35 |
| SR26-10495 | DELIVERED | Brightwater Foods | Dry grocery mix | 76500 | Boulder Dr Whse | Breinigsville, PA | Rickenbacker DC 4 | Groveport, OH | 505 | Perkiomen Trail Express | PKTX | 53 | Tomas Dietrich | 610-555-0118 | 2026-02-06 14:30 |
| SR26-10497 | DELIVERED | Tannerfield Home | Small kitchen appliances | 228250 | Nestle Way Bldg C | Breinigsville, PA | Leetsdale Ind. Park 9 | Leetsdale, PA | 292 | Tohickon Transfer | THKN | 23 | Anita Delgado | 484-555-0113 | 2026-02-06 15:25 |
| SR26-10501 | DELIVERED | Larkmoor Grocery | Dry grocery mix | 56000 | Fogelsville Cold 1 | Fogelsville, PA | Westlake Commerce Center | Charlotte, NC | 548 | Stony Run Carriers | SYRC | 14 | Dwight Nunez | 484-555-0173 | 2026-02-07 09:45 |
| SR26-10503 | DELIVERED | Northgate Paper | Corrugated sheets | 29000 | LVIP VII Bldg 4 | Bethlehem, PA | Greenwood Industrial 2 | McDonough, GA | 795 | Lockatong Freight Lines | LKTG | 715 | Lou Reinert | 570-555-0171 | 2026-02-08 16:35 |
| SR26-10507 | DELIVERED | Wexcombe Consumer Brands | Canned vegetables | 45400 | Tradeport North 3 | Nazareth, PA | CenterPoint Bldg 11 | Joliet, IL | 735 | Swatara Motor Freight | SWMF | 305 | Darnell Dietrich | 717-555-0105 | 2026-02-09 09:10 |
| SR26-10509 | DELIVERED | Larkmoor Grocery | Canned vegetables | 45250 | LVIP VII Bldg 4 | Bethlehem, PA | Steelway Blvd Whse | Liverpool, NY | 212 | Blackrock Linehaul | BKRL | 608 | Stan Mazur | 484-555-0178 | 2026-02-09 09:50 |
| SR26-10513 | DELIVERED | Wexcombe Consumer Brands | Canned vegetables | 41250 | Fogelsville Cold 1 | Fogelsville, PA | Southbridge St DC | Auburn, MA | 262 | Blackrock Linehaul | BKRL | 600 | Stan Mazur | 484-555-0182 | 2026-02-09 13:45 |
| SR26-10515 | DELIVERED | Tannerfield Home | Small kitchen appliances | 168000 | Nestle Way Bldg C | Breinigsville, PA | AllPoints Midwest 6 | Plainfield, IN | 655 | Lockatong Freight Lines | LKTG | 711 | Marcus Moyer | 610-555-0179 | 2026-02-09 14:10 |
| SR26-10519 | DELIVERED | Northgate Paper | Corrugated sheets | 33250 | Nestle Way Bldg C | Breinigsville, PA | AllPoints Midwest 6 | Plainfield, IN | 655 | Mahoning Creek Trucking | MHCK | 416 | Vic Krause | 610-555-0146 | 2026-02-09 15:20 |
| SR26-10521 | DELIVERED | Brightwater Foods | Canned vegetables | 32250 | Boulder Dr Whse | Breinigsville, PA | AllPoints Midwest 6 | Plainfield, IN | 655 | Perkiomen Trail Express | PKTX | 57 | Tomas Pruitt | 570-555-0181 | 2026-02-09 15:55 |
| SR26-10525 | DELIVERED | Larkmoor Grocery | Laundry detergent | 88250 | Boulder Dr Whse | Breinigsville, PA | Westlake Commerce Center | Charlotte, NC | 548 | Kistler Valley Transport | KVTR | 210 | Marcus Kuhns | 610-555-0101 | 2026-02-09 16:20 |
| SR26-10527 | DELIVERED | Wexcombe Consumer Brands | Consumer electronics | 331400 | Willow Park Rd DC | Bethlehem, PA | Westlake Commerce Center | Charlotte, NC | 548 | Lockatong Freight Lines | LKTG | 713 | Wes Krause | 570-555-0183 | 2026-02-10 09:20 |
| SR26-10531 | DELIVERED | Northgate Paper | Paper towels / tissue | 29250 | Fogelsville Cold 1 | Fogelsville, PA | AllPoints Midwest 6 | Plainfield, IN | 655 | Swatara Motor Freight | SWMF | 301 | Stan Schaffer | 570-555-0135 | 2026-02-10 10:15 |
| SR26-10533 | DELIVERED | Wexcombe Consumer Brands | Snack foods | 58250 | Tradeport North 3 | Nazareth, PA | Steelway Blvd Whse | Liverpool, NY | 212 | Tohickon Transfer | THKN | 24 | Leon Schaffer | 908-555-0113 | 2026-02-10 12:20 |
| SR26-10537 | DELIVERED | Northgate Paper | Paper towels / tissue | 30000 | Iron Run DC 2 | Breinigsville, PA | Southbridge St DC | Auburn, MA | 262 | Mahoning Creek Trucking | MHCK | 406 | Ray Kuhns | 610-555-0137 | 2026-02-10 12:25 |
| SR26-10539 | DELIVERED | Wexcombe Consumer Brands | Canned vegetables | 52000 | Arcadia West Whse | Upper Macungie, PA | CenterPoint Bldg 11 | Joliet, IL | 735 | Perkiomen Trail Express | PKTX | 56 | Wes Pruitt | 610-555-0124 | 2026-02-10 12:35 |
| SR26-10543 | DELIVERED | Northgate Paper | Corrugated sheets | 28500 | Willow Park Rd DC | Bethlehem, PA | Rickenbacker DC 4 | Groveport, OH | 505 | Big Boulder Cartage | BBCT | 34 | Anita Colon | 484-555-0120 | 2026-02-10 13:55 |
| SR26-10545 | DELIVERED | Tannerfield Home | Flat-pack furniture | 67000 | Iron Run DC 2 | Breinigsville, PA | Steelway Blvd Whse | Liverpool, NY | 212 | Swatara Motor Freight | SWMF | 300 | Darnell Hoch | 717-555-0100 | 2026-02-11 10:15 |
| SR26-10549 | DELIVERED | Larkmoor Grocery | Laundry detergent | 97000 | Fogelsville Cold 1 | Fogelsville, PA | Rickenbacker DC 4 | Groveport, OH | 505 | Mahoning Creek Trucking | MHCK | 410 | Hector Fritzinger | 717-555-0107 | 2026-02-11 10:45 |
| SR26-10551 | DELIVERED | Brightwater Foods | Dry grocery mix | 66400 | Arcadia West Whse | Upper Macungie, PA | Westlake Commerce Center | Charlotte, NC | 548 | Kistler Valley Transport | KVTR | 216 | Marcus Krause | 717-555-0131 | 2026-02-11 13:45 |
| SR26-10555 | DELIVERED | Oriole Beverage Group | Bottled water | 21000 | Iron Run DC 2 | Breinigsville, PA | CenterPoint Bldg 11 | Joliet, IL | 735 | Perkiomen Trail Express | PKTX | 51 | Kev Alvarez | 570-555-0151 | 2026-02-11 13:50 |
| SR26-10557 | DELIVERED | Larkmoor Grocery | Laundry detergent | 68400 | Iron Run DC 2 | Breinigsville, PA | Northlake Park B | Ashland, VA | 318 | Swatara Motor Freight | SWMF | 303 | Darnell Dietrich | 717-555-0108 | 2026-02-11 16:10 |
| SR26-10561 | DELIVERED | Brightwater Foods | Snack foods | 46500 | Nestle Way Bldg C | Breinigsville, PA | Leetsdale Ind. Park 9 | Leetsdale, PA | 292 | Mahoning Creek Trucking | MHCK | 406 | Ray Kuhns | 610-555-0137 | 2026-02-11 16:15 |
| SR26-10563 | DELIVERED | Tannerfield Home | Flat-pack furniture | 69800 | LVIP VII Bldg 4 | Bethlehem, PA | Southbridge St DC | Auburn, MA | 262 | Lockatong Freight Lines | LKTG | 712 | Vic Osei | 717-555-0156 | 2026-02-12 09:00 |
| SR26-10567 | DELIVERED | Northgate Paper | Paper towels / tissue | 31000 | LVIP VII Bldg 4 | Bethlehem, PA | Southbridge St DC | Auburn, MA | 262 | Lockatong Freight Lines | LKTG | 712 | Vic Osei | 717-555-0156 | 2026-02-12 09:00 |
| SR26-10569 | DELIVERED | Estell Beauty | Cosmetics | 270400 | Boulder Dr Whse | Breinigsville, PA | Rickenbacker DC 4 | Groveport, OH | 505 | Kistler Valley Transport | KVTR | 204 | Leon Wirth | 570-555-0160 | 2026-02-12 09:20 |
| SR26-10573 | DELIVERED | Northgate Paper | Corrugated sheets | 19250 | Tradeport North 3 | Nazareth, PA | Northlake Park B | Ashland, VA | 318 | Big Boulder Cartage | BBCT | 31 | Dwight Mazur | 908-555-0106 | 2026-02-12 09:45 |
| SR26-10575 | DELIVERED | Larkmoor Grocery | Laundry detergent | 78000 | Boulder Dr Whse | Breinigsville, PA | Northlake Park B | Ashland, VA | 318 | Big Boulder Cartage | BBCT | 30 | Craig Colon | 717-555-0166 | 2026-02-12 13:50 |
| SR26-10579 | DELIVERED | Larkmoor Grocery | Pet food | 62800 | Boulder Dr Whse | Breinigsville, PA | Southbridge St DC | Auburn, MA | 262 | Lockatong Freight Lines | LKTG | 715 | Lou Reinert | 570-555-0171 | 2026-02-12 16:05 |
| SR26-10581 | DELIVERED | Northgate Paper | Corrugated sheets | 24000 | Boulder Dr Whse | Breinigsville, PA | CenterPoint Bldg 11 | Joliet, IL | 735 | Lockatong Freight Lines | LKTG | 713 | Wes Krause | 570-555-0183 | 2026-02-12 16:40 |
| SR26-10585 | DELIVERED | Dunmore Tool | Copper fittings | 234000 | Tradeport North 3 | Nazareth, PA | Rickenbacker DC 4 | Groveport, OH | 505 | Perkiomen Trail Express | PKTX | 54 | Kev Kuhns | 610-555-0118 | 2026-02-13 10:10 |
| SR26-10587 | DELIVERED | Larkmoor Grocery | Dry grocery mix | 76250 | Iron Run DC 2 | Breinigsville, PA | Rickenbacker DC 4 | Groveport, OH | 505 | Catawissa Carriers | CTWS | 85 | Nate Haines | 908-555-0165 | 2026-02-13 14:35 |

… (140 more rows and more columns in the original file)

## waybridge\_tracking\_pings.csv

[Open the file](inputs/waybridge_tracking_pings.csv) · CSV table, 1.7 MB

| load\_no | feed\_id | device\_utc | received\_utc | lat | lon | speed\_mph | heading | odo\_mi |
|---|---|---|---|---|---|---|---|---|
| SR26-10413 | FD-1101 | 2026-02-01T16:57:24Z | 2026-02-01T16:57:37Z | 40.73680 | -75.35080 | 36 | 253 | 121416.6 |
| SR26-10413 | FD-1101 | 2026-02-01T17:04:23Z | 2026-02-01T17:04:34Z | 40.72239 | -75.40207 | 21 | 245 | 121419.4 |
| SR26-10413 | FD-1101 | 2026-02-01T17:10:18Z | 2026-02-01T17:10:37Z | 40.70562 | -75.50598 | 58 | 262 | 121424.9 |
| SR26-10413 | FD-1101 | 2026-02-01T17:17:00Z | 2026-02-01T17:17:18Z | 40.64782 | -75.61158 | 58 | 239 | 121431.7 |
| SR26-10413 | FD-1101 | 2026-02-01T17:24:06Z | 2026-02-01T17:24:11Z | 40.62826 | -75.73930 | 56 | 276 | 121438.5 |
| SR26-10413 | FD-1101 | 2026-02-01T17:31:11Z | 2026-02-01T17:31:20Z | 40.58826 | -75.86033 | 59 | 247 | 121445.4 |
| SR26-10413 | FD-1101 | 2026-02-01T17:37:20Z | 2026-02-01T17:37:28Z | 40.55938 | -75.97308 | 62 | 251 | 121451.4 |
| SR26-10413 | FD-1101 | 2026-02-01T17:44:09Z | 2026-02-01T17:44:22Z | 40.51923 | -76.09992 | 61 | 268 | 121458.7 |
| SR26-10413 | FD-1101 | 2026-02-01T17:51:11Z | 2026-02-01T17:51:26Z | 40.49753 | -76.21824 | 57 | 276 | 121465.4 |
| SR26-10413 | FD-1101 | 2026-02-01T17:57:08Z | 2026-02-01T17:57:12Z | 40.46456 | -76.32008 | 58 | 234 | 121471.2 |
| SR26-10413 | FD-1101 | 2026-02-01T18:03:07Z | 2026-02-01T18:03:20Z | 40.43836 | -76.42720 | 56 | 236 | 121477.0 |
| SR26-10413 | FD-1101 | 2026-02-01T18:09:15Z | 2026-02-01T18:09:24Z | 40.41044 | -76.52726 | 57 | 256 | 121482.6 |
| SR26-10413 | FD-1101 | 2026-02-01T18:15:04Z | 2026-02-01T18:15:12Z | 40.37559 | -76.62802 | 63 | 251 | 121488.6 |
| SR26-10413 | FD-1101 | 2026-02-01T18:22:15Z | 2026-02-01T18:22:39Z | 40.33035 | -76.75283 | 60 | 227 | 121496.0 |
| SR26-10413 | FD-1101 | 2026-02-01T18:28:02Z | 2026-02-01T18:28:15Z | 40.30301 | -76.85906 | 58 | 242 | 121501.9 |
| SR26-10413 | FD-1101 | 2026-02-01T18:35:23Z | 2026-02-01T18:35:33Z | 40.26528 | -76.97622 | 56 | 244 | 121508.5 |
| SR26-10413 | FD-1101 | 2026-02-01T18:42:04Z | 2026-02-01T18:42:07Z | 40.23593 | -77.08278 | 55 | 231 | 121514.8 |
| SR26-10413 | FD-1101 | 2026-02-01T18:49:00Z | 2026-02-01T18:49:08Z | 40.19780 | -77.19860 | 59 | 227 | 121521.4 |
| SR26-10413 | FD-1101 | 2026-02-01T18:55:07Z | 2026-02-01T18:55:18Z | 40.14668 | -77.28306 | 60 | 262 | 121527.3 |
| SR26-10413 | FD-1101 | 2026-02-01T19:02:13Z | 2026-02-01T19:02:30Z | 40.07227 | -77.35869 | 54 | 243 | 121534.0 |
| SR26-10413 | FD-1101 | 2026-02-01T19:09:15Z | 2026-02-01T19:09:36Z | 40.03789 | -77.47805 | 59 | 244 | 121540.7 |
| SR26-10413 | FD-1101 | 2026-02-01T19:15:11Z | 2026-02-01T19:15:31Z | 39.97751 | -77.55086 | 56 | 245 | 121546.4 |
| SR26-10413 | FD-1101 | 2026-02-01T19:22:04Z | 2026-02-01T19:22:16Z | 39.91144 | -77.63671 | 57 | 193 | 121552.9 |
| SR26-10413 | FD-1101 | 2026-02-01T19:29:06Z | 2026-02-01T19:29:31Z | 39.82187 | -77.67381 | 55 | 197 | 121559.4 |
| SR26-10413 | FD-1101 | 2026-02-01T19:35:05Z | 2026-02-01T19:35:16Z | 39.74982 | -77.72554 | 55 | 180 | 121565.0 |
| SR26-10413 | FD-1101 | 2026-02-01T19:41:05Z | 2026-02-01T19:41:25Z | 39.67655 | -77.75413 | 54 | 185 | 121570.4 |
| SR26-10413 | FD-1101 | 2026-02-01T19:48:18Z | 2026-02-01T19:48:39Z | 39.59765 | -77.81602 | 55 | 252 | 121577.0 |
| SR26-10413 | FD-1101 | 2026-02-01T19:54:04Z | 2026-02-01T19:54:27Z | 39.54447 | -77.88230 | 58 | 183 | 121582.8 |
| SR26-10413 | FD-1101 | 2026-02-01T20:00:21Z | 2026-02-01T20:00:31Z | 39.48609 | -77.95392 | 60 | 249 | 121588.8 |
| SR26-10413 | FD-1101 | 2026-02-01T20:06:23Z | 2026-02-01T20:06:33Z | 39.40821 | -78.01559 | 63 | 208 | 121595.0 |
| SR26-10413 | FD-1101 | 2026-02-01T20:13:12Z | 2026-02-01T20:13:42Z | 39.30957 | -78.06727 | 62 | 197 | 121602.5 |
| SR26-10413 | FD-1101 | 2026-02-01T20:20:23Z | 2026-02-01T20:20:28Z | 39.21306 | -78.11560 | 61 | 205 | 121609.7 |
| SR26-10413 | FD-1101 | 2026-02-01T20:26:03Z | 2026-02-01T20:26:09Z | 39.12740 | -78.15130 | 62 | 190 | 121615.8 |
| SR26-10413 | FD-1101 | 2026-02-01T20:33:12Z | 2026-02-01T20:33:26Z | 39.02751 | -78.17049 | 61 | 204 | 121622.8 |
| SR26-10413 | FD-1101 | 2026-02-01T20:40:18Z | 2026-02-01T20:40:47Z | 38.94816 | -78.13723 | 61 | 108 | 121629.9 |
| SR26-10413 | FD-1101 | 2026-02-01T20:47:09Z | 2026-02-01T20:47:29Z | 38.92480 | -78.06337 | 14 | 91 | 121634.1 |
| SR26-10413 | FD-1101 | 2026-02-01T20:54:18Z | 2026-02-01T20:54:41Z | 38.92787 | -78.02640 | 20 | 91 | 121636.0 |
| SR26-10413 | FD-1101 | 2026-02-01T21:01:01Z | 2026-02-01T21:01:10Z | 38.90836 | -77.98820 | 55 | 145 | 121638.6 |
| SR26-10413 | FD-1101 | 2026-02-01T21:07:04Z | 2026-02-01T21:07:21Z | 38.88941 | -77.89990 | 58 | 81 | 121644.3 |
| SR26-10413 | FD-1101 | 2026-02-01T21:13:12Z | 2026-02-01T21:13:47Z | 38.84557 | -77.80362 | 60 | 103 | 121650.3 |
| SR26-10413 | FD-1101 | 2026-02-01T21:19:20Z | 2026-02-01T21:19:35Z | 38.82591 | -77.69810 | 58 | 90 | 121656.1 |
| SR26-10413 | FD-1101 | 2026-02-01T21:25:05Z | 2026-02-01T21:25:19Z | 38.77834 | -77.61524 | 59 | 170 | 121662.0 |
| SR26-10413 | FD-1101 | 2026-02-01T21:31:02Z | 2026-02-01T21:31:18Z | 38.69293 | -77.58693 | 59 | 169 | 121668.0 |
| SR26-10413 | FD-1101 | 2026-02-01T21:37:01Z | 2026-02-01T21:37:12Z | 38.60725 | -77.57806 | 57 | 169 | 121673.7 |
| SR26-10413 | FD-1101 | 2026-02-01T21:43:20Z | 2026-02-01T21:43:45Z | 38.52816 | -77.54236 | 60 | 193 | 121679.6 |
| SR26-10413 | FD-1101 | 2026-02-01T21:50:18Z | 2026-02-01T22:25:21Z | 38.43266 | -77.53594 | 59 | 156 | 121686.4 |
| SR26-10413 | FD-1101 | 2026-02-01T22:16:12Z | 2026-02-01T22:25:34Z | 38.04800 | -77.49184 | 55 | 195 | 121712.5 |
| SR26-10413 | FD-1101 | 2026-02-01T22:22:16Z | 2026-02-01T22:25:35Z | 38.02183 | -77.49659 | 0 | 176 | 121714.3 |
| SR26-10413 | FD-1101 | 2026-02-01T21:56:14Z | 2026-02-01T22:25:39Z | 38.34266 | -77.51120 | 60 | 166 | 121692.6 |
| SR26-10413 | FD-1101 | 2026-02-01T22:02:16Z | 2026-02-01T22:25:52Z | 38.25112 | -77.49631 | 62 | 181 | 121698.8 |
| SR26-10413 | FD-1101 | 2026-02-01T22:09:03Z | 2026-02-01T22:25:55Z | 38.14526 | -77.49367 | 59 | 178 | 121705.9 |
| SR26-10413 | FD-1101 | 2026-02-01T22:28:04Z | 2026-02-01T22:28:14Z | 38.02194 | -77.49668 | 0 | 176 | 121714.3 |
| SR26-10413 | FD-1101 | 2026-02-01T22:35:20Z | 2026-02-01T22:35:43Z | 38.02178 | -77.49663 | 0 | 176 | 121714.3 |
| SR26-10413 | FD-1101 | 2026-02-01T22:42:22Z | 2026-02-01T22:42:32Z | 38.02185 | -77.49653 | 0 | 176 | 121714.3 |
| SR26-10413 | FD-1101 | 2026-02-01T22:49:00Z | 2026-02-01T22:49:08Z | 38.02182 | -77.49671 | 0 | 176 | 121714.3 |
| SR26-10413 | FD-1101 | 2026-02-01T22:56:21Z | 2026-02-01T22:56:25Z | 38.02181 | -77.49663 | 0 | 176 | 121714.3 |
| SR26-10413 | FD-1101 | 2026-02-01T23:03:07Z | 2026-02-01T23:03:45Z | 37.98223 | -77.48329 | 56 | 160 | 121717.1 |
| SR26-10413 | FD-1101 | 2026-02-01T23:09:24Z | 2026-02-01T23:09:37Z | 37.89453 | -77.46227 | 62 | 172 | 121723.1 |
| SR26-10413 | FD-1101 | 2026-02-01T23:15:05Z | 2026-02-01T23:15:14Z | 37.80357 | -77.46826 | 62 | 171 | 121729.2 |

… (19,021 more rows in the original file)
