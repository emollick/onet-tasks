# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## How\_They\_Get\_In\_2025.pptx

[Open the file](inputs/How_They_Get_In_2025.pptx) · PowerPoint slides, 91 KB

**Slide 1**

How They Get In  
What hit our members in 2024, and what to do about it  
Spring member meeting, March 20, 2025  
Caleb Johnston, Valley Districts Security Cooperative

*Speaker notes:* Hi everyone. I'm Caleb, I'm one of the testers at the co-op. My job is to break into your districts before somebody worse does. Today is the short version of what worked last year, for them and for us.

---

**Slide 2**

Where this comes from

Valley Districts Security Cooperative   \|   How They Get In, 2025   \|   2

Your calls.  40 confirmed incidents at member districts in 2024  
Our own attempts.  25 test engagements at member districts in 2024  
What we read.  Verizon DBIR 2024, M-Trends 2024, CISA advisories, the NorCal roundtable  
House rule.  No member is ever named

*Speaker notes:* Two piles of paper. One is what you called us about. The other is what happened when we tried it ourselves, with your permission. We never name a member. If you think you recognize yourself, keep a straight face.

---

**Slide 3**

2024 by the numbers

Valley Districts Security Cooperative   \|   How They Get In, 2025   \|   3

40  
confirmed incidents (31 in 2023)

26  
accounts taken over (19 in 2023)

\$302,650  
lost after recoveries (\$168,650 in 2023)

17  
days disrupted (25 in 2023)

•  57 member districts at year end  
•  Losses came from just six incidents. Four were a vendor whose mailbox had been hacked.

*Speaker notes:* 40 confirmed incidents, up from 31 the year before. Somebody's account was taken over in 26 of those. Money lost is after whatever the bank got back. Disruption is days where the office or a system was down or running by hand.

---

**Slide 4**

How they got in

Valley Districts Security Cooperative   \|   How They Get In, 2025   \|   4

(chart)

Confirmed member incidents by date reported. 2023: 31. 2024: 40.

*Speaker notes:* Each incident is counted once, by the first thing that worked. Fake sign-in pages are still the front door. Look at QR codes, two to seven. Attachments and push prompts went down a little.

---

**Slide 5**

Climbing: sign-in pages that steal the token

Valley Districts Security Cooperative   \|   How They Get In, 2025   \|   5

•  Adversary-in-the-middle (AiTM) proxy relays the real Microsoft page  
•  User passes MFA, attacker captures the session token  
•  Token replay works from anywhere until it is revoked  
•  First sign is usually a new inbox rule  
•  13 incidents in 2024, 10 in 2023

*Speaker notes:* The old fake page took your password. The new one sits in the middle. You type the password, you approve the MFA prompt, and the page keeps the token Microsoft hands back. The attacker uses the token and is in. Reset the password and revoke sessions, both.

---

**Slide 6**

Climbing: QR code phishing

Valley Districts Security Cooperative   \|   How They Get In, 2025   \|   6

•  QR in a PDF or memo, so the mail filter sees no link  
•  Scanned on a personal phone, outside anything we manage  
•  Lures: benefits, bonus, MFA re-enrollment  
•  7 incidents in 2024, 2 in 2023  
•  Worked for us at 7 of 12 districts where we tried it

*Speaker notes:* This was the story of the year. The filter can't read the picture, and the phone people scan it with is usually their own. Usual lure is an HR memo or 'your authenticator is expiring'.

---

**Slide 7**

Climbing: paying the wrong vendor

Valley Districts Security Cooperative   \|   How They Get In, 2025   \|   7

•  The vendor's mailbox is hacked, not yours  
•  Real invoice, real thread, new bank details  
•  4 incidents, \$254,250 lost after recoveries  
•  84% of all member losses in 2024  
•  Calling the number in the email does not count as checking

*Speaker notes:* This one isn't really about your computers. It's your vendor's mailbox. The invoice is real, the thread is real, the bank account isn't. One clerk did call to check. She called the number in the email.

---

**Slide 8**

Steady: firewalls and VPNs

Valley Districts Security Cooperative   \|   How They Get In, 2025   \|   8

•  VPN appliance patched five weeks after the fix came out  
•  Firewall admin page open to the internet  
•  Two remote connections on the pump side  
•  Nationally: break-ins starting with a software flaw up 180% (Verizon DBIR 2024)

*Speaker notes:* Four last year, three the year before. Nationally Verizon has break-ins that start with a software flaw nearly tripling. Ours were a late patch, an open admin page, and two on the pump side that I'll come back to.

---

**Slide 9**

MFA was on in most takeovers

Valley Districts Security Cooperative   \|   How They Get In, 2025   \|   9

(chart)

•  2023: 7 of 19 (37%)  
•  2024: 17 of 26 (65%)  
•  Token theft and QR codes both get past it  
•  Still stops plain password guessing

*Speaker notes:* In 2023 it was 7 of 19. Last year 17 of 26. That doesn't mean MFA is useless. It means nearly everybody has it now, so the attackers had to learn to get around it. Keep it on.

---

**Slide 10**

Steady: MFA push bombing

Valley Districts Security Cooperative   \|   How They Get In, 2025   \|   10

•  Password already stolen, then prompts at 3 am until someone taps yes  
•  3 incidents in 2024, 4 in 2023  
•  Number matching fixes it. Microsoft turned it on for everyone in May 2023  
•  Two of the three in 2024 were VPNs without it

*Speaker notes:* They have the password already. They send prompts until you hit approve to make it stop. If your app makes you type a number, this mostly goes away. Check your VPN, that's the one people forget.

---

**Slide 11**

A story: the progress payment

Valley Districts Security Cooperative   \|   How They Get In, 2025   \|   11

Week 1.  Engineering firm's project manager signs in to a fake page  
Weeks 2 to 4.  Attacker reads along and waits for the invoice  
Invoice day.  Real invoice arrives. An hour later, "our bank has changed"  
Payday.  About \$140,000 goes to the wrong account  
Nine days later.  The firm asks where its money is. The bank recovers \$55,000

*Speaker notes:* A member had a pipeline job going. The engineering firm's mailbox was hacked for about a month. The attacker waited for the real invoice, then sent new bank details an hour later in the same thread. About \$140,000 went out. The bank got back \$55,000. The only thing that would have caught it was a phone call to a number already on file.

---

**Slide 12**

The pump side

Valley Districts Security Cooperative   \|   How They Get In, 2025   \|   12

•  2024: tank level display open with no password. Lift station modem on its default login  
•  2 incidents in 2024, 1 in 2023. No harm to service  
•  Aliquippa, PA (Nov 2023): booster station controller defaced, crew ran by hand  
•  Arkansas City, KS (Sept 2024): treatment plant went to manual as a precaution  
•  Know what is reachable from outside, and practice running by hand

*Speaker notes:* Two of ours in 2024, one in 2023, all the same: something that controls water was sitting on the internet with a default password or none. Aliquippa, Pennsylvania was the same thing in late 2023. Go find your cellular modems.

---

**Slide 13**

What worked when we tried it

Valley Districts Security Cooperative   \|   How They Get In, 2025   \|   13

(chart)

•  Noticed the same day: 16 of 51 (31%), up from 9 of 41 (22%)

*Speaker notes:* Share of engagements where the technique got us in, out of the times we tried it. QR and help desk calls are new in 2024. When we did get in, the member noticed the same day 16 times out of 51. The year before it was 9 of 41.

---

**Slide 14**

Fading, and two to watch

Valley Districts Security Cooperative   \|   How They Get In, 2025   \|   14

Fading: bad attachments.  5 to 3. Filters strip most of them  
Fading: password guessing.  Worked for us at 9 of 24, was 10 of 20  
Watch: fake CAPTCHA.  "Press Windows+R, paste, Enter." One in November  
Watch: help desk calls.  "I got a new phone, can you reset my MFA?" One in October

*Speaker notes:* Attachments keep dropping because the filters got good. Guessing is dropping because MFA is everywhere. The two to watch only happened once each, but they're the ones I'd worry about.

---

**Slide 15**

Five things to do this year

Valley Districts Security Cooperative   \|   How They Get In, 2025   \|   15

1.  Turn on MFA for every mailbox, including shared ones and board members  
2.  Make sure MFA asks for a number, on email and on the VPN  
3.  Patch the firewall within 14 days of a security fix  
4.  Call the vendor on a number you already have before changing bank details  
5.  Tell staff: do not scan QR codes that arrive by email. Call us if you did

*Speaker notes:* If you only take one slide home, take this one. Number 4 costs nothing and it's where the money goes.

---

**Slide 16**

Questions

Valley Districts Security Cooperative   \|   How They Get In, 2025   \|   16

Report something:  help@vdsc-coop.org, any hour  
Sources:  VDSC incident log and engagement results, 2023 and 2024. Verizon DBIR 2024. M-Trends 2024. CISA advisory AA23-335A (Unitronics controllers).

*Speaker notes:* Ten minutes for questions. If it's about your own district, grab me at the break.

## engagement\_results.csv

[Open the file](inputs/engagement_results.csv) · CSV table, 16 KB

| engagement | start\_date | member | technique | tried | got\_in | noticed\_same\_day | note |
|---|---|---|---|---|---|---|---|
| E23-01 | 2023-01-16 | M33 | ATTACH | 14 | 2 | N | simulated payload ran |
| E23-01 | 2023-01-16 | M33 | EXTERNAL | 9 | 0 |   |   |
| E23-01 | 2023-01-16 | M33 | PASSWORD PAGE | 29 | 0 |   | security keys on finance accts |
| E23-01 | 2023-01-16 | M33 | SPRAY | 31 | 3 | N | service acct, no MFA |
| E23-02 | 2023-01-27 | M17 | ATTACH | 25 | 0 |   |   |
| E23-02 | 2023-01-27 | M17 | EXTERNAL | 6 | 0 |   |   |
| E23-02 | 2023-01-27 | M17 | PASSWORD PAGE | 51 | 4 | N | session taken |
| E23-02 | 2023-01-27 | M17 | PUSH | 4 | 1 | N |   |
| E23-02 | 2023-01-27 | M17 | SPRAY | 60 | 0 |   |   |
| E23-03 | 2023-02-01 | M43 | ATTACH | 23 | 2 | N |   |
| E23-03 | 2023-02-01 | M43 | EXTERNAL | 10 | 0 |   |   |
| E23-03 | 2023-02-01 | M43 | PASSWORD PAGE | 47 | 3 | Y | session taken |
| E23-03 | 2023-02-01 | M43 | PUSH | 2 | 1 | N |   |
| E23-04 | 2023-02-14 | M32 | ATTACH | 25 | 0 |   |   |
| E23-04 | 2023-02-14 | M32 | EXTERNAL | 14 | 0 |   |   |
| E23-04 | 2023-02-14 | M32 | PASSWORD PAGE | 50 | 0 |   | reported in 6 min |
| E23-04 | 2023-02-14 | M32 | SPRAY | 58 | 1 | Y |   |
| E23-05 | 2023-03-07 | M36 | EXTERNAL | 9 | 0 |   |   |
| E23-05 | 2023-03-07 | M36 | PASSWORD PAGE | 30 | 1 | N |   |
| E23-05 | 2023-03-07 | M36 | PUSH | 2 | 0 |   |   |
| E23-05 | 2023-03-07 | M36 | SPRAY | 37 | 0 |   |   |
| E23-06 | 2023-03-10 | M07 | EXTERNAL | 5 | 0 |   | nothing to hit |
| E23-06 | 2023-03-10 | M07 | PASSWORD PAGE | 7 | 1 | N | session taken |
| E23-06 | 2023-03-10 | M07 | SPRAY | 14 | 0 |   | lockout |
| E23-07 | 2023-04-24 | M46 | ATTACH | 4 | 0 |   | stripped by filter |
| E23-07 | 2023-04-24 | M46 | EXTERNAL | 5 | 0 |   |   |
| E23-07 | 2023-04-24 | M46 | PASSWORD PAGE | 8 | 0 |   | security keys on finance accts |
| E23-07 | 2023-04-24 | M46 | PUSH | 1 | 1 | N | approved on 4th prompt |
| E23-07 | 2023-04-24 | M46 | SPRAY | 12 | 0 |   |   |
| E23-08 | 2023-05-11 | M39 | ATTACH | 8 | 0 |   |   |
| E23-08 | 2023-05-11 | M39 | EXTERNAL | 13 | 0 |   | nothing to hit |
| E23-08 | 2023-05-11 | M39 | PUSH | 3 | 0 |   |   |
| E23-08 | 2023-05-11 | M39 | SPRAY | 19 | 0 |   | MFA everywhere |
| E23-09 | 2023-05-23 | M23 | ATTACH | 34 | 0 |   |   |
| E23-09 | 2023-05-23 | M23 | PASSWORD PAGE | 68 | 4 | N | session taken |
| E23-09 | 2023-05-23 | M23 | SPRAY | 77 | 0 |   |   |
| E23-10 | 2023-06-02 | M26 | ATTACH | 4 | 1 | N | beacon only |
| E23-10 | 2023-06-02 | M26 | EXTERNAL | 5 | 0 |   |   |
| E23-10 | 2023-06-02 | M26 | PASSWORD PAGE | 9 | 1 | Y |   |
| E23-10 | 2023-06-02 | M26 | SPRAY | 15 | 1 | Y |   |
| E23-11 | 2023-06-28 | M30 | ATTACH | 17 | 1 | N | beacon only |
| E23-11 | 2023-06-28 | M30 | EXTERNAL | 12 | 0 |   | nothing to hit |
| E23-11 | 2023-06-28 | M30 | PASSWORD PAGE | 34 | 3 | N | docusign lure |
| E23-11 | 2023-06-28 | M30 | PUSH | 4 | 1 | N |   |
| E23-11 | 2023-06-28 | M30 | SPRAY | 41 | 3 | N |   |
| E23-12 | 2023-07-24 | M05 | ATTACH | 11 | 0 |   | stripped by filter |
| E23-12 | 2023-07-24 | M05 | EXTERNAL | 13 | 1 | N |   |
| E23-12 | 2023-07-24 | M05 | PASSWORD PAGE | 22 | 1 | Y |   |
| E23-12 | 2023-07-24 | M05 | SPRAY | 29 | 1 | N | shared mailbox |
| E23-13 | 2023-07-28 | M25 | EXTERNAL | 3 | 1 | N | exposed admin page |
| E23-13 | 2023-07-28 | M25 | PASSWORD PAGE | 46 | 4 | N | session taken |
| E23-13 | 2023-07-28 | M25 | SPRAY | 50 | 0 |   |   |
| E23-14 | 2023-08-11 | M06 | EXTERNAL | 12 | 1 | N | exposed admin page |
| E23-14 | 2023-08-11 | M06 | PASSWORD PAGE | 43 | 6 | N | policy acknowledgment lure |
| E23-14 | 2023-08-11 | M06 | SPRAY | 46 | 3 | N |   |
| E23-15 | 2023-09-26 | M37 | ATTACH | 22 | 1 | Y |   |
| E23-15 | 2023-09-26 | M37 | EXTERNAL | 2 | 0 |   | nothing to hit |
| E23-15 | 2023-09-26 | M37 | PUSH | 1 | 1 | Y |   |
| E23-15 | 2023-09-26 | M37 | SPRAY | 49 | 2 | N | shared mailbox |

… (295 more rows in the original file)

## incident\_25-043\_timeline.docx

[Open the file](inputs/incident_25-043_timeline.docx) · Word document, 37 KB

#### Incident 25-043: timeline

Member: Putah Bend Recreation & Park District (M12), 48 staff, MSP for IT  
Handled by: Justin Perry  
Reported: Thu 10/16/2025, 9:05 am, by Frank Romero, GM  
Closed: 11/7/2025

##### What happened

| When                        | What                                                                                                                                                                                                                                                               |
|-----------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Thu 10/9, 4:42 pm           | Caller rings the MSP help desk as the district finance manager. New phone, cannot get into email, payroll due. Gives her full name, title, the GM's name and the last four of her desk line. All of that is in the September board packet on the district website. |
| 4:53 pm                     | Tech resets her password and moves MFA to the "new phone". Call lasted 11 minutes. No call back to her number on file. MSP had no written rule for this.                                                                                                           |
| 4:58 pm                     | First sign-in from a home internet address in the Sacramento area. No location alert.                                                                                                                                                                              |
| 5:06 pm                     | Inbox rule created: anything from the payroll provider goes to the RSS Feeds folder, marked read.                                                                                                                                                                  |
| 5:20 to 6:10 pm             | Mailbox searched for "direct deposit", "payroll" and "pay period".                                                                                                                                                                                                 |
| Fri 10/10, 7:30 am          | Finance manager cannot sign in. Calls the MSP. Tech sees yesterday's reset on the ticket, reads her the current password and adds her real phone. The attacker's phone stays on the account and the password still works for both.                                 |
| Fri 10/10, 12:15 to 1:40 pm | Attacker opens the payroll site with her single sign-on. Changes direct deposit for 17 employees. The 17 change notices go to the RSS Feeds folder.                                                                                                                |
| Wed 10/15                   | Payday. 17 deposits, \$61,380.00, go to prepaid card accounts.                                                                                                                                                                                                     |
| Thu 10/16, 8:15 am          | Three employees at the corporation yard say they were not paid.                                                                                                                                                                                                    |
| 9:05 am                     | GM calls us.                                                                                                                                                                                                                                                       |
| 9:20 am                     | Sessions revoked, password reset, extra phone removed, inbox rule removed.                                                                                                                                                                                         |
| 10:30 am                    | Bank starts recall. District cuts paper checks to all 17 the same afternoon.                                                                                                                                                                                       |
| Fri 10/24                   | Bank confirms \$18,900.00 recovered. Net loss \$42,480.00.                                                                                                                                                                                                         |

##### What was in place

- MFA was on, app with number matching. It did not matter because the phone was swapped.

- Payroll site emailed a notice for every change, to one person.

- No second approver on direct deposit changes.

- Sign-in logs kept 90 days, so we could see all of it.

##### Changed since

- MSP calls back on the number in the HR file before any password or MFA reset, for every member it serves. If nobody answers, no reset.

- Direct deposit changes need a second person, and the employee gets a text.

- Security keys for finance, HR and the GM (6 people, 12 keys).

- Staff contact details taken out of the public board packet.

##### Use by VDSC

From Frank Romero, 2/24/2026: "Fine to use it for training. Don't name us, the county or the IT company. Round the money, about \$60,000 taken and some of it came back is OK. And go easy on the tech who took the call, he did what he'd been shown to do."

## incident\_log.xlsx

[Open the file](inputs/incident_log.xlsx) · Excel workbook, 25 KB

**Sheet: Log**

| ID | Date reported | Member | Member name | Way in | What happened | System | Account taken | MFA on | Gross loss \$ | Recovered \$ | Days disrupted | Status | Handled by |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 23-001 | 2023-01-19 | M46 | Harkness Water District | CRED-PHISH | 'Mailbox full' page. 3 staff entered passwords, 1 account used | M365 | Y | N |   |   |   | Confirmed | JB |
| 23-002 | 2023-01-25 | M05 | Pine Saddle Community Services District | ATTACH | OneNote attachment, 2 PCs rebuilt | Workstation | N |   |   |   | 1 | Confirmed | JP |
| 23-003 | 2023-02-02 | M06 | East Levee Irrigation District | MFA-PUSH | 30+ push prompts overnight, user tapped approve | M365 | Y | Y |   |   |   | Confirmed | JB |
| 23-004 | 2023-02-20 | M15 | Montezuma Hills Fire Protection District | WEAK-PW | Seasonal2022! guessed, shared front desk account | M365 | Y | N |   |   |   | Confirmed | JP |
| 23-005 | 2023-02-24 | M21 | Lindero Oaks Water District | CRED-PHISH | Proxy page (passed MFA through, took session). GM mailbox | M365 | Y | Y |   |   |   | Confirmed | JP |
| 23-006 | 2023-03-09 | M35 | Lake Corrales Community Services District | MFA-PUSH | Push prompts during board meeting, approved by accident | M365 | Y | Y |   |   |   | Confirmed | CJ |
| 23-007 | 2023-03-17 | M19 | Grand Island Landing Fire Protection District | CRED-PHISH | Fake M365 page from a board member's hacked personal email | M365 | Y | N |   |   |   | Confirmed | CJ |
| 23-008 | 2023-03-27 | M02 | Winters Road Cemetery District | EDGE | Firewall firmware 14 mo behind, VPN bug. Ransomware attempt, 2 servers | Network | N |   |   |   | 5 | Confirmed | CJ |
| 23-009 | 2023-04-13 | M24 | Smartsville Road Community Services District | ATTACH | ISO in zip, loader blocked after install. PC rebuilt | Workstation | N |   |   |   | 1 | Confirmed | JB |
| 23-010 | 2023-04-14 | M28 | Dry Diggings Fire Protection District | CRED-PHISH | Proxy sign-in page, invoice lure. Inbox rule hid replies. Fake invoice paid | M365 | Y | Y | 31250 | 6000 |   | Confirmed | JB |
| 23-011 | 2023-04-20 | M31 | Tule Bend Fire Protection District | VENDOR | Paving contractor's real mailbox hacked, new bank details on real invoice | Finance | N |   | 58200 |   |   | Confirmed | CJ |
| 23-012 | 2023-04-24 | M22 | Grizzly Bar Water District | CRED-PHISH | Fake DocuSign. Attacker read mailbox 2 wks, sent changed ACH form to a customer | M365 | Y | N | 18400 |   |   | Confirmed | JB |
| 23-013 | 2023-05-17 | M09 | Three Rivers Mosquito Abatement District | UNKNOWN | Ransomware, logs gone | Servers | N |   |   |   | 7 | Confirmed | CJ |
| 23-014 | 2023-05-22 | M20 | Rancho Encina Community Services District | ATTACH | 'Invoice' zip. Ransomware on file server, restored from backup | Servers | N |   |   |   | 6 | Confirmed | JB |
| 23-015 | 2023-05-23 | M43 | Honey Run Fire Protection District | CRED-PHISH | SharePoint 'shared file' link, AP clerk. Forwarding rule found after 9 days | M365 | Y | N |   |   |   | Confirmed | CJ |
| 23-016 | 2023-06-01 | M07 | Lower Solano Resource Conservation District | MFA-PUSH | Push spam + fake IT text message, approved | M365 | Y | Y |   |   |   | Confirmed | JP |
| 23-017 | 2023-06-28 | M37 | Tule Bend Water District | CRED-PHISH | 8 staff got fake DocuSign, reported, nobody signed in | M365 | N |   |   |   |   | Blocked | CJ |
| 23-018 | 2023-07-07 | M38 | Coyote Gulch Water District | ATTACH | HTML attachment, front desk PC | Workstation | N |   |   |   | 1 | Confirmed | JB |
| 23-019 | 2023-07-27 | M08 | Live Oak Crossing Recreation &amp; Park District | VENDOR | ACH change form, clerk called vendor on file number | Finance | N |   |   |   |   | Blocked | JB |
| 23-020 | 2023-08-01 | M01 | Pilot Rock Water District | VENDOR | Insurance broker mailbox hacked, fake premium notice paid | Finance | N |   | 12750 | 12750 |   | Confirmed | CJ |
| 23-021 | 2023-08-03 | M41 | Pheasant Slough Water District | MFA-PUSH | Password from old breach, then push prompts. Approved 11th one | M365 | Y | Y |   |   |   | Confirmed | JB |
| 23-022 | 2023-08-22 | M30 | Elm Street Recreation &amp; Park District | UNKNOWN | Slow PC, turned out to be bad disk | Workstation | N |   |   |   |   | Withdrawn | CJ |
| 23-023 | 2023-09-07 | M25 | Vernal Pool Water District | CRED-PHISH | Fake DocuSign, office mgr typed password. Mailbox used to phish rest of staff | M365 | Y | N |   |   |   | Confirmed | CJ |
| 23-024 | 2023-09-07 | M51 | Odd Fellows Hill Cemetery District | ATTACH | Macro spreadsheet from a vendor's hacked mailbox | Workstation | N |   |   |   | 1 | Confirmed | JP |
| 23-025 | 2023-09-13 | M16 | Clay Station Cemetery District | EDGE | RDP open to internet, brute forced | Servers | N |   |   |   | 2 | Confirmed | CJ |
| 23-026 | 2023-10-18 | M34 | Meridian West Irrigation District | WEAK-PW | Reused password from shopping site breach | M365 | Y | N |   |   |   | Confirmed | JB |
| 23-027 | 2023-10-19 | M32 | Gray Lodge Road Irrigation District | QR | QR in 'MFA re-enrollment' PDF. Scanned on personal phone | M365 | Y | N |   |   |   | Confirmed | JB |
| 23-028 | 2023-10-20 | M48 | Upper Dry Creek Resource Conservation District | CRED-PHISH | Fake payroll portal login, 2 staff | M365 | Y | N |   |   |   | Confirmed | JB |
| 23-029 | 2023-10-25 | M36 | Sunrise Meadows Recreation &amp; Park District | CRED-PHISH | Voicemail notification lure. Attacker sent 400+ emails from account | M365 | Y | N |   |   |   | Confirmed | JP |
| 23-030 | 2023-11-09 | M03 | Cortina Creek Irrigation District | VENDOR | Pump supplier mailbox hacked, ACH change. Bank recalled part | Finance | N |   | 97800 | 31000 |   | Confirmed | JP |
| 23-031 | 2023-11-17 | M39 | Nine Mile House Water District | MFA-PUSH | Push prompts, user denied + called us | M365 | N |   |   |   |   | Blocked | CJ |
| 23-032 | 2023-12-01 | M44 | Almond Grove Recreation &amp; Park District | QR | QR on fake HR memo, 1 account | M365 | Y | Y |   |   |   | Confirmed | JP |
| 23-033 | 2023-12-07 | M49 | Sandhill Water District | EDGE | Pump station screen reachable from internet, default password. Screen defaced, ran in hand 1 day | OT | N |   |   |   | 1 | Confirmed | CJ |
| 23-034 | 2023-12-15 | M17 | Cutler Flat Water District | UNKNOWN | Mailbox rule found at audit, no logs that far back | M365 | Y | N |   |   |   | Confirmed | JP |
| 23-035 | 2023-12-19 | M04 | Feather Bluffs Recreation &amp; Park District | CRED-PHISH | Fake Adobe share from a known contractor's address | M365 | Y | N |   |   |   | Confirmed | JP |
| 24-001 | 2024-01-04 | M50 | Mokelumne Glen Community Services District | EDGE | VPN appliance flaw, patched 5 wks after release. Web shell found | Network | N |   |   |   | 2 | Confirmed | JP |
| 24-002 | 2024-01-17 | M14 | Stonyford Road Fire Protection District | QR | QR code PDF, 'bonus notice'. 2 accounts | M365 | Y | Y |   |   |   | Confirmed | JB |
| 24-003 | 2024-02-06 | M47 | Lincoln Terrace Recreation &amp; Park District | CRED-PHISH | Proxy page via link in a PDF. Finance mgr. Wire request sent to county treasurer, caught there | M365 | Y | Y |   |   |   | Confirmed | CJ |
| 24-004 | 2024-02-23 | M54 | Ryer Slough Irrigation District | UNKNOWN | Facebook page taken over, admin left in 2022 | Social media | N |   |   |   | 3 | Confirmed | CJ |
| 24-005 | 2024-02-26 | M33 | Orchard Siding Water District | QR | QR phish, 'authenticator expiring' | M365 | Y | Y |   |   |   | Confirmed | CJ |
| 24-006 | 2024-02-28 | M18 | Union Landing Fire Protection District | MFA-PUSH | Push prompts on VPN (no number matching on that product) | VPN | Y | Y |   |   |   | Confirmed | JP |
| 24-007 | 2024-03-01 | M10 | Cottonwood Reach Water District | VENDOR | Engineering firm mailbox hacked, progress payment redirected | Finance | N |   | 142600 | 55000 |   | Confirmed | CJ |
| 24-008 | 2024-03-07 | M26 | Quartz Hollow Water District | ATTACH | PDF with link to zip, 1 PC | Workstation | N |   |   |   | 1 | Confirmed | JP |
| 24-009 | 2024-03-26 | M52 | Mule Creek Heights Water District | CRED-PHISH | Proxy page, 'policy acknowledgment'. GM's assistant. Fake GM request for gift cards | M365 | Y | Y | 1500 |   |   | Confirmed | JP |
| 24-010 | 2024-03-27 | M29 | South Amador Fire Protection District | CRED-PHISH | Fake grant portal login | M365 | Y | N |   |   |   | Confirmed | JB |
| 24-011 | 2024-03-27 | M40 | River Garden Fire Protection District | QR | QR memo, reported by 3 staff, none scanned | M365 | N |   |   |   |   | Blocked | JP |
| 24-012 | 2024-04-09 | M27 | Lower Mosher Bend Water District | WEAK-PW | Spray hit scanner service account | M365 | Y | N |   |   |   | Confirmed | JB |
| 24-013 | 2024-04-24 | M13 | Santa Ynela Water District | QR | QR code in fake DocuSign, accounting tech | M365 | Y | N |   |   |   | Confirmed | JB |
| 24-014 | 2024-05-02 | M55 | Placer Foothill Fire Protection District | CRED-PHISH | 'Secure message' lure. Two accounts | M365 | Y | Y |   |   |   | Confirmed | JB |
| 24-015 | 2024-05-07 | M42 | Clements Road Fire Protection District | CRED-PHISH | Fake M365 page, board clerk | M365 | Y | N |   |   |   | Confirmed | JB |
| 24-016 | 2024-05-16 | M23 | Valley Oak Fire Protection District | VENDOR | Chemical supplier ACH change, clerk called number in the email | Finance | N |   | 38900 |   |   | Confirmed | JP |
| 24-017 | 2024-05-20 | M10 | Cottonwood Reach Water District | QR | QR memo sent to all staff, 5 scanned, 1 account used | M365 | Y | Y |   |   |   | Confirmed | JP |
| 24-018 | 2024-05-23 | M37 | Tule Bend Water District | EDGE | Remote screen share to tank level display, open w/ no password. Setpoints viewed, not changed | OT | N |   |   |   |   | Confirmed | JB |
| 24-019 | 2024-05-24 | M11 | Stone Ferry Water District | CRED-PHISH | Password entered, sign-in blocked by country rule, reset | M365 | N |   |   |   |   | Blocked | CJ |
| 24-020 | 2024-06-17 | M45 | Camp Beale Road Fire Protection District | MFA-PUSH | Push spam at 3 am, approved | M365 | Y | Y |   |   |   | Confirmed | JB |
| 24-021 | 2024-06-21 | M53 | Delta Crossing Irrigation District | ATTACH | JS file in zip, 'legal notice'. Office network down | Servers | N |   |   |   | 4 | Confirmed | JP |
| 24-022 | 2024-07-10 | M35 | Lake Corrales Community Services District | CRED-PHISH | Permit application lure, planning tech | M365 | Y | Y |   |   |   | Confirmed | CJ |
| 24-023 | 2024-07-24 | M56 | Iron Mine Fire Protection District | WEAK-PW | Reused password, board member mailbox | M365 | Y | N |   |   |   | Confirmed | JP |
| 24-024 | 2024-07-26 | M57 | Walnut Levee Water District | QR | QR phish to GM's phone | M365 | Y | Y |   |   |   | Confirmed | CJ |

… (89 more rows in the original file)

**Sheet: Codes**

| Code | Plain name (use this on slides) | What goes here |
|---|---|---|
| CRED-PHISH | Fake sign-in page | Email or Teams link to a sign-in page that takes the password, or passes MFA through and takes the session |
| QR | QR code phish | Same thing but the link was a QR code |
| MFA-PUSH | MFA push bombing | Attacker had the password, spammed prompts until someone approved |
| ATTACH | Bad attachment | File that runs something when opened |
| PASTE-RUN | Fake fix / "paste this" | ClickFix and relatives. User is talked into running the command. Code added Jan 2025, the Nov 2024 one is under it |
| HELPDESK | Call to the help desk | Phone call that gets a password/MFA reset or a remote session |
| DEV-CODE | Device code / app consent | User approves access on the real Microsoft page. Code added Aug 2025, nothing earlier fits it |
| EDGE | Firewall, VPN or exposed remote access | Anything facing the internet, incl. panel PCs, modems and controllers |
| VENDOR | Through a vendor | Vendor's own account or system was hacked and used on the member. If the vendor's mailbox only carried a phish, it goes under the phish |
| WEAK-PW | Weak or reused password | Guessed, sprayed or reused |
| UNKNOWN | Unknown | Could not tell |
| How we count (same as the 2025 deck) |   |   |
| Incidents | Confirmed rows only. Blocked = stopped before they got in. Withdrawn = duplicate, our own exercise or not an incident. |   |
| Year | By date reported. |   |
| Way in | One per incident, the first step that worked. |   |
| Money lost | Gross loss minus recovered, confirmed rows. |   |
| MFA on | Out of confirmed rows where an account was taken, how many had MFA on. |   |
| Members | Members at year end, from the Members tab. Use it when comparing years, we keep growing. (New this year.) |   |
| Our engagements | engagement\_results.csv is one row per technique per engagement. "Worked" = got\_in is 1 or more. We report worked / times tried. "Noticed" is out of the ones that worked: did the member notice the same day. |   |
| Current through 2/28/2026. CJ |   |   |

**Sheet: Members**

| Member | Name | Type | County | Staff (FT+PT) | IT support | Joined |
|---|---|---|---|---|---|---|
| M01 | Pilot Rock Water District | Water District | Placer | 32 | MSP | 2021-09-01 |
| M02 | Winters Road Cemetery District | Cemetery District | Yolo | 6 | MSP | 2021-08-01 |
| M03 | Cortina Creek Irrigation District | Irrigation District | Colusa | 32 | MSP | 2021-10-01 |
| M04 | Feather Bluffs Recreation &amp; Park District | Recreation &amp; Park District | Butte | 76 | In-house + MSP | 2021-10-01 |
| M05 | Pine Saddle Community Services District | Community Services District | Placer | 22 | MSP | 2021-07-01 |
| M06 | East Levee Irrigation District | Irrigation District | Yuba | 43 | MSP | 2021-08-01 |
| M07 | Lower Solano Resource Conservation District | Resource Conservation District | Solano | 7 | None | 2021-09-01 |
| M08 | Live Oak Crossing Recreation &amp; Park District | Recreation &amp; Park District | Sutter | 56 | In-house | 2021-08-01 |
| M09 | Three Rivers Mosquito Abatement District | Mosquito Abatement District | Sutter | 26 | MSP | 2021-10-01 |
| M10 | Cottonwood Reach Water District | Water District | Yolo | 47 | In-house | 2021-07-01 |
| M11 | Stone Ferry Water District | Water District | Sacramento | 63 | MSP | 2021-07-01 |
| M12 | Putah Bend Recreation &amp; Park District | Recreation &amp; Park District | Yolo | 48 | MSP | 2021-09-01 |
| M13 | Santa Ynela Water District | Water District | San Joaquin | 58 | None | 2021-10-01 |
| M14 | Stonyford Road Fire Protection District | Fire Protection District | Colusa | 29 | In-house | 2021-08-01 |
| M15 | Montezuma Hills Fire Protection District | Fire Protection District | Solano | 14 | MSP | 2021-10-01 |
| M16 | Clay Station Cemetery District | Cemetery District | Sacramento | 6 | None | 2021-08-01 |
| M17 | Cutler Flat Water District | Water District | Yuba | 51 | MSP | 2021-10-01 |
| M18 | Union Landing Fire Protection District | Fire Protection District | Yuba | 54 | MSP | 2021-08-01 |
| M19 | Grand Island Landing Fire Protection District | Fire Protection District | Sacramento | 41 | MSP | 2021-10-01 |
| M20 | Rancho Encina Community Services District | Community Services District | Sacramento | 20 | MSP | 2021-10-01 |
| M21 | Lindero Oaks Water District | Water District | Sacramento | 57 | None | 2021-09-01 |
| M22 | Grizzly Bar Water District | Water District | Placer | 27 | MSP | 2021-09-01 |
| M23 | Valley Oak Fire Protection District | Fire Protection District | Sacramento | 68 | MSP | 2021-09-01 |
| M24 | Smartsville Road Community Services District | Community Services District | Yuba | 25 | MSP | 2021-09-01 |
| M25 | Vernal Pool Water District | Water District | Sacramento | 46 | MSP | 2021-09-01 |
| M26 | Quartz Hollow Water District | Water District | El Dorado | 9 | MSP | 2021-08-01 |
| M27 | Lower Mosher Bend Water District | Water District | San Joaquin | 29 | MSP | 2021-08-01 |
| M28 | Dry Diggings Fire Protection District | Fire Protection District | El Dorado | 18 | In-house | 2021-09-01 |
| M29 | South Amador Fire Protection District | Fire Protection District | Amador | 40 | MSP | 2021-09-01 |
| M30 | Elm Street Recreation &amp; Park District | Recreation &amp; Park District | Solano | 34 | MSP | 2021-07-01 |
| M31 | Tule Bend Fire Protection District | Fire Protection District | Sutter | 22 | In-house | 2021-08-01 |
| M32 | Gray Lodge Road Irrigation District | Irrigation District | Butte | 50 | In-house + MSP | 2022-01-01 |
| M33 | Orchard Siding Water District | Water District | Sutter | 29 | None | 2022-07-01 |
| M34 | Meridian West Irrigation District | Irrigation District | Sutter | 30 | MSP | 2022-10-01 |
| M35 | Lake Corrales Community Services District | Community Services District | Amador | 12 | In-house | 2022-07-01 |
| M36 | Sunrise Meadows Recreation &amp; Park District | Recreation &amp; Park District | Sacramento | 30 | MSP | 2022-10-01 |
| M37 | Tule Bend Water District | Water District | Sutter | 45 | In-house | 2022-04-01 |
| M38 | Coyote Gulch Water District | Water District | Amador | 54 | In-house | 2022-07-01 |
| M39 | Nine Mile House Water District | Water District | Placer | 17 | In-house + MSP | 2022-01-01 |
| M40 | River Garden Fire Protection District | Fire Protection District | Yolo | 19 | MSP | 2022-01-01 |
| M41 | Pheasant Slough Water District | Water District | Solano | 68 | MSP | 2022-01-01 |
| M42 | Clements Road Fire Protection District | Fire Protection District | San Joaquin | 19 | None | 2022-04-01 |
| M43 | Honey Run Fire Protection District | Fire Protection District | Butte | 47 | In-house | 2022-01-01 |
| M44 | Almond Grove Recreation &amp; Park District | Recreation &amp; Park District | Sacramento | 75 | MSP | 2022-07-01 |
| M45 | Camp Beale Road Fire Protection District | Fire Protection District | Yuba | 58 | MSP | 2022-10-01 |
| M46 | Harkness Water District | Water District | Butte | 8 | MSP | 2023-01-01 |
| M47 | Lincoln Terrace Recreation &amp; Park District | Recreation &amp; Park District | Placer | 46 | None | 2023-01-01 |
| M48 | Upper Dry Creek Resource Conservation District | Resource Conservation District | Placer | 4 | MSP | 2023-01-01 |
| M49 | Sandhill Water District | Water District | San Joaquin | 56 | MSP | 2023-04-01 |
| M50 | Mokelumne Glen Community Services District | Community Services District | San Joaquin | 13 | MSP | 2023-04-01 |
| M51 | Odd Fellows Hill Cemetery District | Cemetery District | Butte | 3 | MSP | 2023-07-01 |
| M52 | Mule Creek Heights Water District | Water District | Amador | 26 | In-house | 2023-07-01 |
| M53 | Delta Crossing Irrigation District | Irrigation District | San Joaquin | 20 | None | 2024-01-01 |
| M54 | Ryer Slough Irrigation District | Irrigation District | Solano | 27 | MSP | 2024-01-01 |
| M55 | Placer Foothill Fire Protection District | Fire Protection District | Placer | 15 | In-house + MSP | 2024-04-01 |
| M56 | Iron Mine Fire Protection District | Fire Protection District | Placer | 65 | In-house | 2024-07-01 |
| M57 | Walnut Levee Water District | Water District | Sacramento | 26 | In-house + MSP | 2024-07-01 |
| M58 | Hahn Ranch Irrigation District | Irrigation District | Colusa | 23 | None | 2025-01-01 |
| M59 | Gold Strike Community Services District | Community Services District | El Dorado | 34 | In-house + MSP | 2025-01-01 |

… (5 more rows in the original file)

## reading\_notes.md

[Open the file](inputs/reading_notes.md) · text, 9 KB

# Reading notes, team notebook

Export: 3/13/2026. Everything since last year's member meeting, oldest first.
Initials: CJ Caleb, JP Justin, JB Jamal. Dates are when we read it.

---

**2025-03-24 | CrowdStrike Global Threat Report 2025 | CJ**
Covers 2024. Voice phishing up 442% from first half to second half of the year. 79% of what they detected used no malware, just logins and normal tools. Average time from first foothold to moving to another machine: 48 min. Fastest 51 seconds.
> They count intrusions at big companies. Direction matters more to us than the number.

**2025-04-24 | Verizon DBIR 2025 | JP**
12,195 confirmed breaches. Ways in: stolen credentials 22%, exploited vulnerabilities 20% (up by about a third), phishing 16%. Edge devices and VPNs were 22% of the exploited-vulnerability cases, 3% the year before. Only about 54% of those edge flaws got fully fixed, median 32 days. Third party involved in 30%, was 15%. Ransomware in 44% of breaches, and hits small orgs much harder than large ones.
> 32 days to patch a firewall is about what our members do.

**2025-04-25 | M-Trends 2025 (Mandiant) | CJ**
Exploits are still #1 at 33%, stolen credentials now #2 at 16%, email phishing 14%. Median time before anyone notices 11 days, was 10.
> Different mix from ours. They get called to the big, bad ones. Ours are mostly mailboxes.

**2025-04-28 | FBI IC3 annual report for 2024 | JB**
\$16.6 billion in reported losses, up 33%. Business email compromise \$2.77 billion.

**2025-05-14 | Marks & Spencer, Co-op, Harrods (UK) | CJ**
Retailers hit around Easter. M&S online orders down for weeks. Reporting points to callers impersonating staff to the help desk.
> Same play as MGM in 2023. Starting to hear about it at small shops too. Had our first 2025 one this month.

**2025-06-11 | NorCal Local Government Security Roundtable, June call | JB**
14 agencies on. 5 had a help desk call attempt since January, 2 of those worked. Both that worked used an outside IT company. 9 had seen fake CAPTCHA pages. Nobody else had seen a push-bombing case this year; everyone put that down to number matching.

**2025-06-27 | ESET Threat Report H1 2025 | JP**
ClickFix (fake error or CAPTCHA, "paste this to fix it") up 517% from the half-year before. Second most common attack vector they block, after phishing.
> Matches what we see. Filters miss it because there is no attachment and the user runs the command.

**2025-06-30 | FileFix write-up (mr.d0x) | JP**
Same trick, using the File Explorer address bar instead of the Run box.
> So "block Win+R" helps but is not the whole answer.

**2025-07-01 | Varonis on Direct Send abuse in Microsoft 365 | JP**
Mail that looks like it's from your own copier or your own staff, sent with no login at all. 70+ orgs since May. Microsoft has a setting to reject it.

**2025-07-11 | Citrix Bleed 2, CVE-2025-5777 | CJ**
On CISA's known exploited list. Leaks session tokens, so MFA doesn't help.
> Checked. No member runs NetScaler.

**2025-07-22 | SharePoint "ToolShell", CVE-2025-53770 | CJ**
On-prem SharePoint only. Exploited before there was a patch.
> Two members had on-prem. Both offline by 7/21, no sign of access.

**2025-07-30 | CISA/FBI Scattered Spider advisory, July update | CJ**
They call as employees to get passwords reset and MFA moved to a new device. Also pose as IT to the employee. Advice: phishing-resistant MFA and a real identity check at the help desk.

**2025-08-01 | City of St. Paul, MN | JB**
Attack found 7/25. City shut its own network down, governor sent the National Guard cyber team. City didn't pay.

**2025-08-07 | SonicWall / Akira | JP**
SonicWall says the summer wave on Gen 7 firewalls tracks to last year's flaw (CVE-2024-40766) plus local passwords carried over from old boxes and never reset.
> 11 members on SonicWall. Sent all of them the reset steps 8/8. (added 9/2: one got hit in August before they had done it)

**2025-08-15 | Norway dam | JB**
Norwegian police tied the April opening of a dam valve at Bremanger to pro-Russian hackers. Valve open about four hours, no damage. Weak password on an internet-facing panel.
> Good one for the water people. Nothing clever about it.

**2025-08-28 | Salesloft Drift | CJ**
Stolen app tokens from a chat add-on used to pull Salesforce data out of 700+ companies. No password, no MFA prompt.
> None of our members use it. Same idea as the app consent one though.

**2025-09-09 | npm packages (chalk, debug) | JP**
Maintainer phished, bad versions up for a couple of hours. Then a worm a week later.
> Interesting to us, not to a fire chief.

**2025-09-29 | CISA emergency directive 25-03, Cisco ASA | CJ**
Two flaws used together, survives reboot on older boxes. Federal agencies told to check and patch or unplug.
> 3 members on ASA. All patched by 10/3, two units past end of support are being replaced.

**2025-10-01 | MS-ISAC funding | JB**
Federal money for MS-ISAC ended 9/30. Now paid membership.
> Small districts that leaned on the free stuff will ask us about this. Deepa has the dues comparison.

**2025-10-10 | Microsoft, "payroll pirates" | JP**
University staff phished, then direct deposit changed in the HR system. Inbox rules hide the change notices. 11 accounts at three universities, used to send phish to nearly 6,000 addresses at 25 universities.
> Exactly what we got called on six days later. (added 10/17)

**2025-10-10 | SonicWall cloud backups | JP**
First said fewer than 5% of customers, now says everyone who used the cloud backup had firewall configs taken.

**2025-10-17 | Microsoft Digital Defense Report 2025 | CJ**
ClickFix was the top way in for their hunting team's notifications, 47%. Phishing 35%. More than 97% of identity attacks are still plain password guessing. Phishing-resistant MFA stops over 99% of identity attacks.
> 97% of attempts, not of break-ins. In our own log guessing hardly ever works any more.

**2025-10-22 | NorCal Roundtable, October call | JB**
16 agencies on. 11 have had a help desk call attempt this year, 5 worked. Four agencies now do call-back on the number in the HR file and none of the four has been beaten since. QR codes: "still see a few, filters catch most now."

**2025-10-30 | Canadian Cyber Centre alert | JB**
Activists got at internet-facing controls: a water utility's pressure settings, an oil and gas tank gauge, a farm grain dryer. Opportunists looking for attention.

**2025-11-06 | Nevada after-action report | CJ**
State-wide outage began 8/24. Started in May when an employee downloaded a fake version of an admin tool from a lookalike site. 28 days to restore, about 90% of the data recovered, no ransom paid.

**2025-11-14 | News coverage of AI-run intrusions | JB**
State-backed group had an AI tool do most of the hands-on steps against about 30 targets, with a few successes. It also made things up, which slowed them down.
> Members will ask about AI. What we can actually point to: the emails have no typos any more, and the callers have done their homework. No voice clone confirmed in our log.

**2025-12-04 | React2Shell, CVE-2025-55182 | JP**
Web framework flaw, very bad, exploited within days.
> Checked member sites. Two vendors affected, both patched by 12/8.

**2025-12-10 | Joint advisory on pro-Russia hacktivists (CISA, FBI, others) | JB**
Getting into water, food and energy controls through remote screens (VNC) left open to the internet with weak or default passwords. Advice: take it off the internet, change defaults, be able to run by hand.
> Reads like our last three pump-side cases.

**2025-12-19 | Proofpoint on device code phishing | JP**
Sharp rise since September, criminals as well as state groups. Victim types a code on the real Microsoft page, so "check the web address" doesn't help.
> Can be switched off for the tenant if nobody needs it. Usually nobody does. Some meeting-room screens do.

**2026-01-14 | NorCal Roundtable, January call | JB**
17 agencies on. Device code lures at 6. Two agencies saw attackers call the employee and the help desk on the same afternoon.

**2026-02-05 | Our own retests, winter | JP**
Went back to 5 members that had moved finance and HR to security keys. Our fake sign-in page got nothing from anyone with a key. Got in at 2 of the 5 through someone who didn't have one. (Free rechecks, so not in the results file.)

**2026-02-18 | NorCal Roundtable, February call | JB**
Tax season, W-2 requests again, now from real hacked mailboxes. Vendor bank changes: 3 agencies paid a fake one since December, all three had called the number printed in the email.

**2026-03-05 | Member MFA survey | JB**
59 of 64 answered. MFA on all mailboxes: 51. Security keys or passkeys for anyone at all: 9. Written rule for the IT help desk to call back before a reset: 14. Know whether device code sign-in is off: 6. Second approver on vendor bank changes: 38.

## spring\_meeting\_run\_of\_show.eml

[Open the file](inputs/spring_meeting_run_of_show.eml) · email, 2 KB

```
From: Kathleen Holmes <kathleen.holmes@vdsc-coop.org>
To: Staff <staff@vdsc-coop.org>
Date: Mon, 16 Mar 2026 15:18:00 -0700
Subject: Spring member meeting 3/26: final run of show + what people said last year

Hi all,

Final times for Thursday 3/26. Cannery Row Grange Hall, Sacramento, same room as last year.

  9:30   Coffee, sign-in
  10:00  Welcome, budget and dues (Latoya)
  10:40  How They Get In, 2026 (Brian)
  11:10  Break
  11:25  Roundtable by district type (Deepa)
  12:15  Lunch

Brian has 30 minutes: 20 talking, 10 for questions. Last year ran 9 over, so please keep the deck to 12 slides including the title.

Who's coming: 58 so far. 31 GMs and fire chiefs, 16 finance / HR / office managers, 11 IT people or their IT companies.

Room: one 16:9 screen, long room, the back tables are far away. Nothing smaller than 18 point on a slide, please. No sound and don't count on wifi.

Afterward I post a PDF of the slides (no notes) on the member portal. A lot of people print the action slide and take it to their board, so it needs to make sense without Brian standing next to it.

From last year's comment cards on this session:

  - "Best part was the story about the progress payment. More of that."
  - "Good but I lost the thread at the MFA part. What is a token?"
  - "Tell me what to ask my IT company. I don't know if we do any of this."
  - "Too many slides. Couldn't read the numbers from the back."
  - "Is it getting worse or are there just more of us?"
  - "Five things list went straight on our fridge. Did 3 of them."
  - "We're a water district, want to know about the pump side not just email"

Thanks,
Kathleen

Kathleen Holmes
Member Meetings and Training
Valley Districts Security Cooperative
Sacramento, CA
```
