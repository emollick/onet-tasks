# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## attack\_trends\_register\_2025.xlsx

[Open the file](inputs/attack_trends_register_2025.xlsx) · Excel workbook, 10 KB

**Sheet: Register**

| Attack Trends Register 2025 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Tinker Creek Services, LLC. Reviewed May 2025 by M. Vargas. In use 1 July 2025 to 30 June 2026. |   |   |   |   |   |   |   |   |
| ID | What we say | Direction | Confidence | Basis | ATT&amp;CK | What members should do | Status | Last reviewed |
| T-01 | The commonest first step against our members is a message that gets someone to hand over a sign-in. | Steady | Moderate | Desk log May 24 to Apr 25: 3 tickets with harm under Phishing and 5 under MFA fatigue, out of 16. | T1566 | Make reporting easy. Run a phishing exercise twice a year. | Keep | 2025-05-14 |
| T-02 | Most phishing is trying to get malware onto a PC. | Steady | Moderate | Trade press; vendor blogs 2023-24. Desk: 2 tickets with harm. | T1566.001 | Strip risky attachments at the filter. Endpoint tool on every PC. | Keep | 2025-05-15 |
| T-03 | Push fatigue is the main way round MFA, and number match takes care of it. | Rising | High | Desk: 5 tickets with harm under MFA fatigue. Corvane 2025 report. | T1621 | Turn on number match for every user. | New 2025 | 2025-05-14 |
| T-04 | Text message codes are the weak form of MFA. An app on the phone is enough for staff. | Steady | High | General guidance. Corvane 2025 report. | T1111 | Move everyone off SMS to Corvane Verify. | Keep | 2025-05-14 |
| T-05 | About one break-in in four starts with a flaw in an internet-facing device such as a firewall or VPN, and that share is steady. | Steady | High | Harrowgate 2025: 25%. Pell Harbor 2025, financial institutions: 23%. | T1190 | Keep an inventory of what faces the internet. Test it every year. | Keep | 2025-05-15 |
| T-06 | When a firewall or VPN flaw is published we have two to four weeks before it gets used, so a monthly patch window is fine. | Steady | Moderate | Harrowgate 2025: median 16 days. | T1190 | Monthly window, kept to. | Keep | 2025-05-14 |
| T-07 | Ransomware attacks are growing by about a fifth every year. | Rising | High | Ostrander 2025: posts up 19%. Harrowgate 2025: extortion in 34% of cases. | T1486 | Plan for it. Tabletop once a year. | Keep | 2025-05-14 |
| T-08 | Ransomware means encrypted systems, and a good offline backup is the answer. | Steady | High | Harrowgate 2025: 83% of extortion cases involved encryption. Pell Harbor 2025: 86%. | T1486, T1490 | Offline copy, restore test every year. | Keep | 2025-05-15 |
| T-09 | About two victims in five pay the ransom. | Falling | Moderate | Pell Harbor 2025: 50 of 122. | - | Decide in advance who makes the call. | Keep | 2025-05-14 |
| T-10 | Break-ins are being found faster because defenders are getting better at it. | Falling (days) | Moderate | Harrowgate 2025: median 14 days, was 16. | - | Keep logs for 90 days. | Keep | 2025-05-14 |
| T-11 | Payment fraud by changed bank details costs our members more than anything else. | Steady | High | Desk: all \$214,250 of gross loss. Pell Harbor 2025: commonest claim at financial institutions. | T1656, T1534 | Call back on a number already on file. No exceptions. | Keep | 2025-05-15 |
| T-12 | Cloned voices and AI-written phishing are talked about more than they are seen. One to watch. | Rising | Low | No desk tickets. Vendor commentary only. | T1566, T1598 | Nothing new. Callback rule covers it. | New 2025 | 2025-05-14 |
| T-13 | Calling the help desk to get an MFA reset is something that happens to big companies. | Steady | Low | Press coverage of casino and retail cases. Desk: one attempt, refused. | T1566.004 | Nothing for now. | New 2025 | 2025-05-14 |
| T-14 | A break-in at a supplier is rare for us, and would hit several members at once. | Steady | Moderate | Harrowgate 2025: 7% of cases. No desk tickets. Shared suppliers listed in the vendor file. | T1199 | Know which suppliers hold member data. | Keep | 2025-05-15 |
| T-15 | Guessing common passwords against old mail logins is a leading way into our mailboxes. | Falling | Moderate | Desk: 2 tickets with harm. | T1110.003 | Finish the Microsoft 365 moves. Switch off old protocols. | Keep | 2025-05-14 |
| T-16 | Office macros are the main way malware gets delivered. | Falling | Moderate | Desk: 1 ticket with harm, Aug 2024. General reading. | T1204.002, T1059.005 | Block macros from the internet. | Keep | 2025-05-14 |
| T-17 | A rogue Wi-Fi access point near a branch is a realistic way in. | Steady | Low | Our own 2023 branch tests. No desk tickets. | T1557 | Branch wireless check every second year. | Keep | 2025-05-15 |
| T-18 | Misuse of access by staff goes under-reported at credit unions our size. | Unknown | Low | Discussion at the 2024 council meeting. No figures. | T1078 | Quarterly access review. | Keep | 2025-05-14 |

**Sheet: How we use it**

| How the register works |   |
|---|---|
| What it is | One line for each thing we tell members about how attackers work. Members copy from it into their risk assessments, and we use it to decide where the test days go. |
| IDs | A number is never reused. New lines carry on from the last one. |
| Status | Keep, Revise, Retire, New. Merged lines keep the lower number and the other is retired with a note saying where it went. |
| Direction | Rising, Steady, Falling or Unknown, for members of our size, over the last year. |
| Confidence: High | Two or more independent outside sources agree, and our own log does not say otherwise. |
| Confidence: Moderate | One outside source with a stated method, or five or more separate events in our own log. |
| Confidence: Low | Anything less. |
| Basis | Name the source and the figure. |
| Year | May to April for our own log. Outside reports as published. |

**Sheet: Retired lines**

| ID | What we said | Retired | Why |
|---|---|---|---|
| R-03 | Attackers mostly strike on weekends. | May 2024 | Desk log showed no pattern over three years. |
| R-06 | Small credit unions are below attackers' notice. | May 2023 | Plainly not so. |
| R-11 | USB drops are worth a test each year. | May 2025 | Nobody has seen one used in anger. Test days better spent. |
|   | Lines before 2025 carried R numbers. The register was renumbered in May 2025. |   |   |

## corvane\_identity\_threat\_report\_2026.pdf

[Open the file](inputs/corvane_identity_threat_report_2026.pdf) · PDF, 90 KB

```
--- page 1 of 2 ---
Corvane Security  |  Identity Threat Report 2026
1
Identity Threat
Report 2026
CORVANE
March 2026
Session capture attacks up 146%. 82% AI-written phishing. One
answer: stronger sign-in.
Corvane protects sign-in for businesses of every size. In 2025 our platform saw more hostile sign-in
activity than in any year since we launched. This report looks at what changed and what your organization
can do about it today.
1. Session capture is the fastest-growing identity attack
In a session capture attack the criminal ends up holding a signed-in session, and does not need the
password again. Corvane detections of session capture rose from 41,200 in 2024 to 101,350 in 2025, an
increase of 146%. Detections were highest in October and November.
Session capture detections per quarter, all Corvane tenants.
2. Push fatigue is in retreat where number match is on
Push fatigue, sending request after request until somebody taps approve, fell for the first time. Detections
were 38,900 in 2024 and 30,300 in 2025. Tenants that had turned on number match saw 71% fewer than
tenants that had not.

--- page 2 of 2 ---
Corvane Security  |  Identity Threat Report 2026
2
3. AI has changed the inbox
82% AI-written phishing. That is the finding from our survey of people who run IT for a living. Spelling
mistakes are no longer a reliable sign of a fake. Our respondents expect voice and video to follow: 61% are
concerned about a cloned voice being used against their finance team in the next twelve months.
4. Small organizations are not exempt
Tenants with fewer than 250 users now make up most of our customers, and they see hostile sign-ins at
about the same rate per user as large ones. Attackers buy lists. They do not check your asset size first.
5. What we recommend
• Turn on Corvane Verify for every user, with number match required. Number match closes the gap
that fatigue and session capture attacks exploit.
• Add Corvane Sense to score each sign-in by location and device.
• Retire SMS codes as a second factor.
• Train staff to expect well-written phishing.
Customers on the Verify Plus plan can turn all four on from the admin console.
About this report
Detection counts are totals from the Corvane platform for calendar 2024 and 2025. The platform
protected 2,900 tenants on average during 2024 and 6,100 during 2025, following the acquisition of
Northbeck Identity in February 2025. Detection content is updated through the year. Rule DC-7, released 9
September 2025, adds sign-ins completed with a device code from an unfamiliar host to the session
capture family, and contributed 17,900 detections in the year.
The AI figures come from an online survey of 412 IT managers in the United States, fielded by Corvane in
November 2025. The question was: Thinking of the phishing your organization received in the past 12 months,
how much of it do you believe was written with the help of AI? The figure shown is the share who answered
'most' or 'all'.
Corvane, Corvane Verify and Corvane Sense are marks of Corvane Security, Inc.
```

## council\_briefing\_2025.docx

[Open the file](inputs/council_briefing_2025.docx) · Word document, 37 KB

#### How attackers are working: 2025 briefing

For the Member IT Council, 29 May 2025. Michael Vargas, Tinker Creek Services.

This is our yearly note on how attackers get into places like ours. The full register has 18 lines. Most of them are the same as last year. Three are new.

##### For your board page

- Payment fraud cost our members \$214,250 last year. \$117,950 came back.

- Staff are being worn down with approval requests on their phones. Number match stops this and every member now has it.

- One break-in in four starts with a flaw in a firewall or other device that faces the internet.

- Ransomware is still growing, by about a fifth a year.

- Offline backups that have been restored in a test are the best protection we have against it.

##### What is new

Push fatigue. Five members had someone approve a sign-in that was not theirs. The attacker already has the password and sends requests until somebody taps yes. Number match makes the user type a number from the screen, so a blind tap no longer works. The last member went live on 31 January.

Voices and AI. We hear about it at every event. We have not had a case.

Help desk calls. The big casino cases began with a phone call. One caller tried it on Goshen Pass in March and got nowhere.

##### What has not changed

Changed bank details are still where the money goes. In April Goshen Pass did call back, but used the number in the email. Use the number you already have on file.

| Desk log, May to April | 2023-24   | 2024-25   |
|------------------------|-----------|-----------|
| Tickets                | 97        | 118       |
| Tickets with harm      | 14        | 16        |
| Gross loss             | \$166,900 | \$214,250 |
| Recovered              | \$71,200  | \$117,950 |

##### What we are asking you to do

- Keep number match on. Do not make exceptions for directors.

- Finish the move off the old mail server if you have not already shut the door behind you.

- Test one restore before December.

- Put the callback rule in writing.

Questions to the desk, or to me at m.vargas@tinkercreekcuso.com.

## council\_request\_jlittle\_2026-05-07.eml

[Open the file](inputs/council_request_jlittle_2026-05-07.eml) · email, 3 KB

```
From: Jacqueline Little <jlittle@peaksteachersfcu.org>
To: Dwight Fisher <d.fisher@tinkercreekcuso.com>
Cc: Isabella Hudson <i.hudson@tinkercreekcuso.com>
Date: Thu, 07 May 2026 16:22:00 -0400
Subject: Trends briefing for the 28th, what the council would like

Dwight,

Thanks for lunch. Here is what people asked for when I went round the council last week.

1. Eighteen lines is too many. Nobody reads past the first page. Could the live list be twelve at most this year? Last year somebody asked what had become of the lines that dropped off in 2024 and nobody knew, so please show where each of the eighteen went.

2. Five lines for the board page, like last year. One sentence each, and something a retired shop teacher can read out loud. Teresa Alvarado chairs our board and that is her test.

3. Give us a number with each line where there is one. If there isn't one, say so. My examiner asked me in March where the ransomware figure in our risk assessment came from and I had to say "Tinker Creek".

4. Winona at Goshen Pass has a decision to make and I think half the council has the same one. Her note is below. Could the briefing answer her directly, with a yes or no and what you would buy?

Packets go out Friday the 22nd. We have 40 minutes on the agenda.

Jacqueline

Jacqueline Little
Chief Information Officer, Peaks Teachers FCU
Chair, Member IT Council


---------- Forwarded message ---------
From: Winona Gilbert <wgilbert@goshenpasscu.org>
Date: Tue, May 5, 2026 at 9:14 AM
Subject: Firewalls
To: Jacqueline Little <jlittle@peaksteachersfcu.org>

Jacqueline,

Did you see the piece in CU Operations Monthly? It says attackers have given up on staff and the firewall is the way in now. I have $45,000 left in this year's security line and I have to commit it by June 30. Anything I don't commit goes back.

I was going to buy sign-in keys for everybody (the little USB ones). After reading this I'm inclined to put the lot into new firewalls. I can't do both. These are the quotes on my desk:

  1. Replace the firewall pair with the current model, same VPN setup     $41,000
  2. Security keys for staff, two each for 140 people, setup included     $14,600
  3. Turn off the VPN on the firewall and bring the 22 remote people
     in through our Microsoft 365 sign-in                                $12,500
  4. Firewall support company puts fixes on within 48 hours of
     release, any day of the week, 12 months                             $ 6,000
  5. "AI phishing detection" add-on for email, 12 months                 $18,000
  6. Second backup appliance                                             $16,000

Some background, because Bryan Spencer at Catawba Run told me you'd ask. The firewalls are a 2023 model, supported by the maker until December 2028. Fixes go on the second Saturday of the month. The VPN login goes through Corvane Verify with the number, same as everything else. Our IT person says the firewall VPN can't use the keys, but anything that signs in through Microsoft can. We have an offline backup and the March restore test went fine.

What would Tinker Creek do?

Winona
```

## cu\_operations\_monthly\_article.pdf

[Open the file](inputs/cu_operations_monthly_article.pdf) · PDF, 84 KB

```
Credit Union Operations Monthly  |  cuopsmonthly.com  |  Posted 4 May 2026  |  1
SECURITY | 4 MAY 2026
Hackers have moved on from your staff.
Have you?
Three new studies point the same way. The front door is the firewall, ransomware is up by half,
and the phishing that is left is written by machines.
For a decade the advice to credit unions has been the
same. Train your people. Test them with fake phishing.
Give them an app for their phone. It may be time to
spend the money somewhere else.
Harrowgate Response, which investigates breaches for
a living, says that 31% of the cases it closed last year
began with a flaw in an internet-facing box such as a
firewall or VPN. That put exploitation ahead of stolen
passwords for the first time. Phishing has dropped to
17%.
“Attackers have stopped asking your people for the
key,” the firm writes. “They are walking through the
wall.”
The walls are being tested more often too. Ostrander
Labs, which watches the sites where ransomware gangs
name their victims, counted 3,784 North American
organizations in the year to April, a rise of 57%. In
financial services the number doubled.
The third piece is AI. According to Corvane, 82% of
phishing is now written by artificial intelligence, a
figure repeated by the insurer Pell Harbor in its own
study in March and by the Mid-Atlantic exchange in its
members' digest. With three sources in agreement the
point is hard to argue with.
A question of budget
What does this mean for a credit union with one
firewall, one IT manager and a board that wants a
number? We put it to several vendors at the winter
technology show. All of them thought that edge
equipment more than three years old should be at the
top of the list for replacement this year.
“If you have fifty thousand dollars, I'd put it in the rack
and not in the training room,” one regional sales
director told us. “New hardware is the single best thing
you can buy.”
There is some better news. Harrowgate says that
breaches are being spotted faster, in 11 days at the
median. It also found that attackers are taking longer to
make use of newly published flaws, a month on
average. That gives a small team a chance to keep up.
Not everyone is convinced. One credit union CIO, who
asked not to be named, said her own incidents last year
had all begun with somebody signing in. “But we're
small,” she added. “We may just have been lucky with
the firewall.”
Five things to ask this month
• How old is our firewall, and when does support
end?
• Are we still paying for phishing tests nobody fails?
• Could we restore from backup this week?
• Does our email filter look for AI-written text?
• Who reads the firewall logs?
Staff report. Reader letters to the editor are welcome. © 2026
Credit Union Operations Monthly.
```

## harrowgate\_casebook\_2026.pdf

[Open the file](inputs/harrowgate_casebook_2026.pdf) · PDF, 128 KB

```
--- page 1 of 6 ---
Breach
Casebook 2026
What 884 investigations told us about 2025
Harrowgate Response  |  Published 24 February 2026  |  HR-CB-26 rev 1

--- page 2 of 6 ---
Harrowgate Response | Breach Casebook 2026
2
The door has changed
For the third year running we have gone back through every case our responders closed and asked the
same plain questions. How did they get in? How long were they there? What did they want? This edition
covers 884 cases closed in calendar 2025, against 612 in 2024. It is the largest set we have worked with.
The answer to the first question is different this year. Exploitation of internet-facing systems is now the
number one way in, at 31% of cases, up from 25%. Stolen or reused credentials, which led in both earlier
editions, fell to 26%. Phishing slipped to 17%. Firewalls, VPN concentrators and remote support
appliances made up most of the systems exploited.
Attackers have stopped asking your people for the key. They are walking
through the wall.
Five findings
• Exploited internet-facing systems led for the first time: 278 of 884 cases.
• Extortion was present in 44% of cases, up from 34%.
• Encryption is still the rule. Four in five extortion cases involved it (79%, against 83% in 2024).
• Median time from intrusion to discovery fell again, from 14 days to 11. Defenders are getting quicker.
• The gap between a flaw being published and its first use in our cases widened from 16 days to 31.

--- page 3 of 6 ---
Harrowgate Response | Breach Casebook 2026
3
How they got in
Figure 1. Initial access, share of all cases. 2024 n=612, 2025 n=884. One vector per case, the earliest our responders could
evidence.
Edge equipment has an awkward place in most organizations. It sits outside the endpoint tooling, its logs
are short, and it is patched in a window that somebody has to ask permission for. In 2025 our responders
spent more time on firewall and VPN hosts than on any other class of system.
Case HR25-series: a 400-person authority whose firewall had been end-of-support for two years. Three
separate groups had used it. The last of them sent the note.
Credentials have not gone away. Roughly a quarter of cases began with a valid login that belonged to
somebody else, and in many of those we could not say where the password had been lost. We class a case
as phishing only where we hold the message or the page. Cases we class as voice / help desk are those in
which a person was talked into a reset, a re-enrolment or a remote session. These rose from 3% to 4%.
What to do about it
Know what you have facing the internet. Replace what is out of support. Budget for edge equipment the
way you budget for servers, with a life and an end date. Harrowgate offers an Edge Readiness Review for
clients on retainer.

--- page 4 of 6 ---
Harrowgate Response | Breach Casebook 2026
4
Extortion
Extortion cases rose from 210 to 392. We record three patterns: encryption alone, encryption with theft
of data, and theft alone with no encryption. There has been a good deal of talk about crews giving up on
encryption. Our cases do not show a wholesale move. Theft-only was 21% of extortion cases in 2025 and
17% in 2024.
Pattern
2024
2025
Encryption
54 (26%)
89 (23%)
Encryption and theft
120 (57%)
221 (56%)
Theft only
36 (17%)
82 (21%)
All extortion
210
392
Backups continue to decide how bad the week is. Where the copies were offline and had been restored in
practice within the year, the business was running again in a median of six days. Where they were not, it
was nineteen. We do not publish what clients paid.
Time
The median case was discovered 11 days after the intruder's first activity. In 2024 it was 14. Two editions
ago it was 16. We read this as steady progress by defenders, helped by managed detection. Discovery is
recorded as internal (the victim's own people or tools), by an external party (law enforcement, a bank, a
supplier) or by the attacker's demand.
Figure 2. Median days from first activity to discovery, all cases where both dates are known.

--- page 5 of 6 ---
Harrowgate Response | Breach Casebook 2026
5
From notice to use
Where an exploited flaw can be dated we record the day it was made public and the day we first see it
used against the client. In 2025 the median gap was 31 days. In 2024 it was 16. The figure is for cases
where use followed publication; 36 cases in 2025 and 22 in 2024 where use came first are left out
because there is no gap to measure.
We take some encouragement from this. A well-run monthly patch window, kept to, would have been in
time for half of the cases in this year's set.
By sector
Sector
Cases 2024
Cases 2025
Financial services
118
121
Healthcare
126
130
Manufacturing
142
148
Professional services
114
117
Public sector and education
52
306
Retail and hospitality
60
62
Total
612
884
Sector tables for each measure are no longer printed in the Casebook. Readers who want to cut the
figures for their own sector can use the case annex, which lists every case in both years on the same
definitions.

--- page 6 of 6 ---
Harrowgate Response | Breach Casebook 2026
6
About the data
The Casebook is built from cases closed in the calendar year. A case is an investigation with evidence of
unauthorized access. Advisory work, tabletop exercises and false alarms are not counted. Cases are coded
by the lead responder and checked by a second reader; disagreements (about 4% this year) go to the
practice lead.
Annex. The file that accompanies this report holds one line per case for 2024 and 2025. Both years are
coded to the 2026 definitions. Client names are removed. Dates of first use are the responder's best
evidence. Blank dwell means that one of the two dates could not be fixed.
Engagement channel. D, direct call-out. R, retained client. I, referred by an insurer's panel. P, Lakes Public
Entity Pool, for which Harrowgate became sole responder on 1 January 2025; the pool's 1,900 member
townships, school districts and authorities bring us all confirmed intrusions under their coverage terms.
Sizes. Bands are by headcount at the date of engagement.
Vectors. Exploited internet-facing system means a software flaw was used. A valid login to a VPN is
counted under credentials. Third party means that the first unauthorized access was at a supplier. Not
determined is used where logs had expired.
Earlier editions. The 2025 edition (published March 2025) reported on 2024 cases. Its headline figures are
unchanged here: exploited systems 25%, credentials 29%, phishing 19%, median discovery 14 days.
Annex fields
Field
Meaning
case_ref, case_year, opened
Our reference, year closed, date of engagement
channel
D, R, I or P as above
sector, employees
Primary activity and size band
initial_access
Earliest evidenced vector
extortion
None, Encryption, Encryption and theft, Theft only
discovered_by
Internal, External party, Attacker's demand
dwell_days
First activity to discovery
flaw_public, first_use
Exploited systems only, where both can be dated
© 2026 Harrowgate Response LLC. Extracts may be quoted with attribution. Enquiries: casebook@harrowgateresponse.com
```

## harrowgate\_casebook\_2026\_annex.csv

[Open the file](inputs/harrowgate_casebook_2026_annex.csv) · CSV table, 162 KB

| case\_ref | case\_year | opened | channel | sector | employees | initial\_access | extortion | discovered\_by | dwell\_days | flaw\_public | first\_use |
|---|---|---|---|---|---|---|---|---|---|---|---|
| HR24-1000 | 2024 | 2024-01-02 | I | Manufacturing | 250-999 | Exploited internet-facing system | None | External party | 234 | 2023-06-29 | 2023-05-12 |
| HR24-1004 | 2024 | 2024-01-02 | I | Retail and hospitality | 250-999 | Stolen or reused credentials | None | Internal | 186 |   |   |
| HR24-1008 | 2024 | 2024-01-03 | D | Professional services | 250-999 | Phishing | None | Internal | 29 |   |   |
| HR24-1011 | 2024 | 2024-01-03 | D | Manufacturing | 1000-4999 | Stolen or reused credentials | None | Internal | 5 |   |   |
| HR24-1012 | 2024 | 2024-01-04 | R | Professional services | 1000-4999 | Exploited internet-facing system | None | External party | 52 |   |   |
| HR24-1016 | 2024 | 2024-01-04 | R | Professional services | 250-999 | Not determined | Encryption and theft | Attacker's demand | 7 |   |   |
| HR24-1018 | 2024 | 2024-01-04 | I | Retail and hospitality | 1-49 | Stolen or reused credentials | Encryption | Attacker's demand | 5 |   |   |
| HR24-1023 | 2024 | 2024-01-05 | D | Retail and hospitality | 250-999 | Phishing | None | External party | 12 |   |   |
| HR24-1024 | 2024 | 2024-01-05 | I | Healthcare | 50-249 | Stolen or reused credentials | None | Internal | 18 |   |   |
| HR24-1029 | 2024 | 2024-01-05 | R | Manufacturing | 50-249 | Stolen or reused credentials | None | Internal |   |   |   |
| HR24-1032 | 2024 | 2024-01-06 | R | Financial services | 50-249 | Third party | None | Internal | 5 |   |   |
| HR24-1033 | 2024 | 2024-01-06 | I | Retail and hospitality | 1000-4999 | Stolen or reused credentials | Encryption | Attacker's demand | 4 |   |   |
| HR24-1037 | 2024 | 2024-01-07 | R | Manufacturing | 1000-4999 | Other | None | External party | 59 |   |   |
| HR24-1039 | 2024 | 2024-01-07 | I | Professional services | 1-49 | Exploited internet-facing system | Encryption | Attacker's demand | 3 | 2023-10-24 | 2024-01-03 |
| HR24-1044 | 2024 | 2024-01-08 | D | Professional services | 50-249 | Exploited internet-facing system | Encryption and theft | Attacker's demand | 4 |   |   |
| HR24-1045 | 2024 | 2024-01-10 | I | Professional services | 250-999 | Stolen or reused credentials | None | Internal | 134 |   |   |
| HR24-1048 | 2024 | 2024-01-11 | I | Manufacturing | 50-249 | Stolen or reused credentials | Encryption and theft | Attacker's demand |   |   |   |
| HR24-1053 | 2024 | 2024-01-11 | D | Public sector and education | 1000-4999 | Stolen or reused credentials | None | External party | 285 |   |   |
| HR24-1054 | 2024 | 2024-01-11 | I | Retail and hospitality | 1-49 | Not determined | None | Internal | 2 |   |   |
| HR24-1057 | 2024 | 2024-01-13 | D | Financial services | 5000+ | Exploited internet-facing system | None | Internal | 2 | 2024-01-09 | 2024-01-11 |
| HR24-1062 | 2024 | 2024-01-13 | I | Retail and hospitality | 1-49 | Exploited internet-facing system | None | External party | 54 | 2023-11-18 | 2023-11-20 |
| HR24-1064 | 2024 | 2024-01-14 | R | Retail and hospitality | 250-999 | Exploited internet-facing system | None | External party | 80 |   |   |
| HR24-1067 | 2024 | 2024-01-14 | D | Professional services | 1000-4999 | Exploited internet-facing system | None | Internal | 17 | 2023-12-22 | 2023-12-26 |
| HR24-1071 | 2024 | 2024-01-14 | I | Financial services | 1-49 | Phishing | Encryption and theft | Attacker's demand | 4 |   |   |
| HR24-1074 | 2024 | 2024-01-14 | D | Professional services | 50-249 | Not determined | None | External party | 26 |   |   |
| HR24-1075 | 2024 | 2024-01-15 | I | Financial services | 1000-4999 | Phishing | Encryption and theft | Attacker's demand | 12 |   |   |
| HR24-1078 | 2024 | 2024-01-15 | R | Healthcare | 50-249 | Stolen or reused credentials | Encryption and theft | Attacker's demand | 3 |   |   |
| HR24-1081 | 2024 | 2024-01-16 | I | Healthcare | 5000+ | Stolen or reused credentials | Theft only | Attacker's demand | 22 |   |   |
| HR24-1084 | 2024 | 2024-01-16 | R | Financial services | 1000-4999 | Third party | Encryption and theft | Attacker's demand | 10 |   |   |
| HR24-1089 | 2024 | 2024-01-16 | D | Healthcare | 250-999 | Exploited internet-facing system | None | External party |   | 2023-09-20 | 2023-10-12 |
| HR24-1091 | 2024 | 2024-01-17 | I | Public sector and education | 5000+ | Phishing | Encryption and theft | Attacker's demand | 3 |   |   |
| HR24-1095 | 2024 | 2024-01-17 | D | Financial services | 50-249 | Stolen or reused credentials | None | External party | 22 |   |   |
| HR24-1098 | 2024 | 2024-01-17 | D | Financial services | 250-999 | Exploited internet-facing system | None | External party | 63 |   |   |
| HR24-1100 | 2024 | 2024-01-17 | D | Financial services | 1000-4999 | Not determined | None | Internal | 15 |   |   |
| HR24-1102 | 2024 | 2024-01-18 | D | Manufacturing | 50-249 | Stolen or reused credentials | Encryption and theft | Internal | 12 |   |   |
| HR24-1106 | 2024 | 2024-01-21 | D | Manufacturing | 50-249 | Third party | None | External party | 4 |   |   |
| HR24-1110 | 2024 | 2024-01-21 | I | Manufacturing | 250-999 | Stolen or reused credentials | None | Internal | 124 |   |   |
| HR24-1113 | 2024 | 2024-01-21 | I | Healthcare | 1-49 | Stolen or reused credentials | None | Internal | 27 |   |   |
| HR24-1115 | 2024 | 2024-01-22 | I | Financial services | 5000+ | Exploited internet-facing system | None | Internal | 9 | 2023-12-26 | 2024-01-10 |
| HR24-1119 | 2024 | 2024-01-22 | D | Financial services | 1-49 | Phishing | Encryption and theft | Attacker's demand | 4 |   |   |
| HR24-1122 | 2024 | 2024-01-23 | I | Retail and hospitality | 50-249 | Third party | Encryption and theft | Attacker's demand | 1 |   |   |
| HR24-1124 | 2024 | 2024-01-25 | R | Manufacturing | 1000-4999 | Exploited internet-facing system | Encryption | Attacker's demand | 6 | 2024-01-12 | 2024-01-17 |
| HR24-1128 | 2024 | 2024-01-26 | I | Public sector and education | 250-999 | Stolen or reused credentials | None | External party | 11 |   |   |
| HR24-1129 | 2024 | 2024-01-26 | D | Healthcare | 5000+ | Not determined | None | Internal | 49 |   |   |
| HR24-1132 | 2024 | 2024-01-26 | I | Healthcare | 50-249 | Stolen or reused credentials | Theft only | Attacker's demand | 5 |   |   |
| HR24-1137 | 2024 | 2024-01-26 | I | Financial services | 1-49 | Stolen or reused credentials | Encryption and theft | Attacker's demand | 4 |   |   |
| HR24-1140 | 2024 | 2024-01-26 | D | Financial services | 250-999 | Not determined | Theft only | Attacker's demand | 9 |   |   |
| HR24-1141 | 2024 | 2024-01-27 | I | Manufacturing | 250-999 | Exploited internet-facing system | None | External party | 33 | 2023-11-21 | 2023-12-23 |
| HR24-1144 | 2024 | 2024-01-28 | D | Professional services | 1000-4999 | Phishing | None | Internal | 46 |   |   |
| HR24-1147 | 2024 | 2024-01-28 | D | Professional services | 250-999 | Stolen or reused credentials | Encryption and theft | Internal | 79 |   |   |
| HR24-1152 | 2024 | 2024-01-30 | I | Manufacturing | 250-999 | Voice / help desk | Encryption | Attacker's demand | 8 |   |   |
| HR24-1153 | 2024 | 2024-01-30 | D | Professional services | 250-999 | Exploited internet-facing system | Encryption and theft | Attacker's demand | 32 | 2023-09-10 | 2023-12-26 |
| HR24-1157 | 2024 | 2024-01-30 | R | Financial services | 250-999 | Phishing | None | External party | 32 |   |   |
| HR24-1160 | 2024 | 2024-01-31 | D | Financial services | 50-249 | Third party | Encryption and theft | Attacker's demand | 9 |   |   |
| HR24-1163 | 2024 | 2024-01-31 | R | Professional services | 1000-4999 | Third party | None | External party | 6 |   |   |
| HR24-1166 | 2024 | 2024-01-31 | D | Manufacturing | 50-249 | Exploited internet-facing system | None | External party | 74 | 2023-12-09 | 2023-11-18 |
| HR24-1168 | 2024 | 2024-02-01 | D | Financial services | 50-249 | Phishing | None | External party | 2 |   |   |
| HR24-1173 | 2024 | 2024-02-01 | D | Manufacturing | 50-249 | Stolen or reused credentials | None | External party | 66 |   |   |
| HR24-1176 | 2024 | 2024-02-02 | D | Manufacturing | 50-249 | Stolen or reused credentials | None | Internal | 1 |   |   |

… (1,437 more rows in the original file)

## incident\_desk\_log\_2024-05\_to\_2026-04.xlsx

[Open the file](inputs/incident_desk_log_2024-05_to_2026-04.xlsx) · Excel workbook, 38 KB

**Sheet: Log**

| Ref | Opened | Member | Reported by | Desk category | What happened | Outcome | Gross loss \$ | Recovered \$ | Handled by | Closed |
|---|---|---|---|---|---|---|---|---|---|---|
| TC-24-212 | 2024-05-02 | JRV | Staff | Phishing | User forwarded one re: 'updated vendor terms'. Filter had already junked it. | No impact |   |   | KL | 2024-05-03 |
| TC-24-213 | 2024-05-02 | SMR | Staff | False alarm / other | Alert on admin login at 2 am, was the patch job. | No impact |   |   | KL | 2024-05-02 |
| TC-24-214 | 2024-05-06 | PKS | Staff | Phishing | A jury duty notice email. Reported from phone. | Blocked |   |   | KL | 2024-05-06 |
| TC-24-215 | 2024-05-15 | BFK | Member IT | False alarm / other | Statement printer down, not ours. | No impact |   |   | KL | 2024-05-15 |
| TC-24-216 | 2024-05-15 | NRR | Staff | Malware - attachment | Filter caught a .iso. | No impact |   |   | KL | 2024-05-15 |
| TC-24-217 | 2024-05-17 | PKS | Member IT | Suspicious call | Robocall about Google listing. | No impact |   |   | KL | 2024-05-19 |
| TC-24-218 | 2024-05-21 | SLM | Staff | Password / access issue | Caps lock. | No impact |   |   | MV | 2024-05-21 |
| TC-24-219 | 2024-05-21 | SMR | Member IT | Account takeover - other | Mail account used for the branch scanners was sending spam overnight. Old hosted mail server, plain IMAP login, no second factor on it. Server log shows a long run of guesses across a dozen accounts, one or two per account, then one worked. Password changed. They leave that server for M365 in the … | Account compromised |   |   | MV | 2024-06-09 |
| TC-24-220 | 2024-05-24 | BFK | Staff | Phishing | Email about resume for a job we haven't posted. Clicked but closed the page before typing anything. | Blocked |   |   | MV | 2024-05-26 |
| TC-24-221 | 2024-05-27 | GOS | Staff | Phishing | Email about 'updated vendor terms'. Opened, did not click. | No impact |   |   | MV | 2024-05-28 |
| TC-24-222 | 2024-06-03 | BFK | Member IT | Password / access issue | Forgot password twice in a week, sign-up for manager shown. | No impact |   |   | MV | 2024-06-03 |
| TC-24-223 | 2024-06-03 | SLM | Staff | Phishing | User forwarded one re: a jury duty notice. Opened, did not click. | No impact |   |   | KL | 2024-06-03 |
| TC-24-224 | 2024-06-04 | SLM | Staff | Phishing | Survey with a \$50 reward email. Link was dead when checked. | No impact |   |   | KL | 2024-06-05 |
| TC-24-225 | 2024-06-05 | SLM | Staff | Password / access issue | Shared login for the drive-through PC stopped working, replaced with named accounts. | No impact |   |   | KL | 2024-06-06 |
| TC-24-226 | 2024-06-11 | SLM | Staff | MFA fatigue | Loan officer's phone went off 'thirty or forty times' between 11:15 and midnight with Corvane Verify asking to approve a sign-in. Finally hit Approve so it would stop. No email, no link, wasn't at a computer. Password was the same one as her gym account. | Account compromised |   |   | MV | 2024-07-03 |
| TC-24-227 | 2024-06-15 | CAT | Member IT | Password / access issue | New phone, authenticator moved in person at main office. | No impact |   |   | KL | 2024-06-16 |
| TC-24-228 | 2024-06-17 | JRV | Staff | Password / access issue | Temp needs access to imaging system, form signed by manager. | No impact |   |   | MV | 2024-06-18 |
| TC-24-229 | 2024-06-21 | CAT | Staff | Password / access issue | Locked out, typed old password on tablet all weekend. | No impact |   |   | KL | 2024-06-21 |
| TC-24-230 | 2024-06-27 | NRR | Staff | Phishing | Package delivery fee email. Filter had already junked it. | Blocked |   |   | KL | 2024-06-27 |
| TC-24-231 | 2024-07-08 | GOS | Staff | Phishing | User forwarded one re: voicemail waiting. Reported from phone. | Blocked |   |   | KL | 2024-07-08 |
| TC-24-232 | 2024-07-08 | GOS | Staff | Lost / stolen device | Laptop left in rental car, encrypted, recovered. | No impact |   |   | KL | 2024-07-09 |
| TC-24-233 | 2024-07-10 | JRV | Staff | Phishing | Email about benefits enrolment. Link was dead when checked. | Blocked |   |   | KL | 2024-07-11 |
| TC-24-234 | 2024-07-15 | NRR | Staff | Phishing | User forwarded one re: overdue toll. Opened, did not click. | Blocked |   |   | KL | 2024-07-16 |
| TC-24-235 | 2024-07-15 | SLM | Member IT | Suspicious call | Text to three tellers from 'the CEO' needing a favour. Ignored. | No impact |   |   | KL | 2024-07-17 |
| TC-24-236 | 2024-07-18 | PKS | Staff | Phishing | HR clerk opened a 'shared handbook' link from a school district contact. Signed in, approved on the phone, page went to a blank PDF. Next morning sent items had 160 copies of the same link. Sign-in log has her normal sign-in and, two minutes after, the same session in use from a hosting company in … | Account compromised |   |   | KL | 2024-08-01 |
| TC-24-237 | 2024-07-30 | JRV | Staff | MFA fatigue | Nine approval requests in a row on Verify while at lunch. Denied all. Password reset. | Blocked |   |   | KL | 2024-08-13 |
| TC-24-238 | 2024-08-05 | PKS | Staff | Malware - download | Pop-up with a siren and phone number. Closed with Task Manager. | No impact |   |   | MV | 2024-08-06 |
| TC-24-239 | 2024-08-06 | CAT | Staff | Malware - attachment | Opened invoice .xlsm from a landscaping vendor and clicked Enable Content on her home-office PC (the old build, pre-rebuild). Endpoint tool killed the second stage but not before it wrote a scheduled task. Wiped. | Device compromised |   |   | MV | 2024-08-12 |
| TC-24-240 | 2024-08-07 | SLM | Staff | Phishing | User forwarded one re: QR code for parking permit. Three people got the same one. | No impact |   |   | MV | 2024-08-09 |
| TC-24-241 | 2024-08-09 | SLM | Member IT | Lost / stolen device | Badge and phone taken from car. Both killed. | No impact |   |   | KL | 2024-08-10 |
| TC-24-242 | 2024-08-14 | PKS | Staff | Phishing | Email about overdue toll. Deleted by user, then reported. | No impact |   |   | KL | 2024-08-14 |
| TC-24-243 | 2024-08-19 | BFK | Member IT | Malware - download | Browser extension with ads, removed. | No impact |   |   | KL | 2024-08-20 |
| TC-24-244 | 2024-08-19 | CAT | Staff | Phishing | Crypto wallet alert email. Pulled from all mailboxes. | No impact |   |   | KL | 2024-08-20 |
| TC-24-245 | 2024-08-22 | GOS | Staff | Suspicious call | Members reporting calls showing our main number. Phone company told. | No impact |   |   | KL | 2024-08-24 |
| TC-24-246 | 2024-08-22 | NRR | Staff | MFA fatigue | Branch manager got prompt after prompt on Corvane Verify during a board dinner, about 20, then a text from 'IT' saying to accept one to clear the fault. Accepted. Nobody in IT sent it. No link clicked. | Account compromised |   |   | KL | 2024-09-06 |
| TC-24-247 | 2024-08-28 | SLM | Staff | Malware - attachment | Attachment stripped by filter, .html file. | No impact |   |   | MV | 2024-08-28 |
| TC-24-248 | 2024-08-28 | SMR | Staff | Phishing | Tax form email. Pulled from all mailboxes. | No impact |   |   | KL | 2024-08-28 |
| TC-24-249 | 2024-08-29 | JRV | Staff | Suspicious call | Caller says he's Microsoft and the computer has a virus. Hung up. | No impact |   |   | KL | 2024-08-29 |
| TC-24-250 | 2024-08-30 | PKS | Staff | Phishing | User forwarded one re: shared OneDrive folder. Link was dead when checked. | No impact |   |   | KL | 2024-08-30 |
| TC-24-251 | 2024-08-30 | SLM | Staff | Phishing | Email about mailbox storage full. Opened, did not click. | No impact |   |   | KL | 2024-08-31 |
| TC-24-252 | 2024-09-03 | BFK | Staff | False alarm / other | Website slow, was the hosting company. | No impact |   |   | KL | 2024-09-04 |
| TC-24-253 | 2024-09-05 | PKS | Staff | Suspicious call | Caller fishing for who handles wires. Got nothing. | No impact |   |   | KL | 2024-09-07 |
| TC-24-254 | 2024-09-10 | GOS | Staff | False alarm / other | Alert from our own scan. Forgot to tell the desk. | No impact |   |   | KL | 2024-09-11 |
| TC-24-255 | 2024-09-11 | CAT | Member IT | Malware - attachment | Old .doc from a member, macros off, nothing in it. | No impact |   |   | KL | 2024-09-12 |
| TC-24-256 | 2024-09-12 | FRL | Member IT | Account takeover - other | Shared 'loans@' box on the old hosted mail server logged in from Brazil. No second factor possible on that server. Password was Summer2024. Forwarding rule removed. Cutover to M365 set for Nov. | Account compromised |   |   | KL | 2024-10-06 |
| TC-24-257 | 2024-09-13 | BFK | Member IT | Password / access issue | Verify app stuck after phone update, reinstalled in branch. | No impact |   |   | KL | 2024-09-13 |
| TC-24-258 | 2024-09-14 | PKS | Staff | Phishing | User forwarded one re: tax form. Asked if real. It isn't. | Blocked |   |   | KL | 2024-09-16 |
| TC-24-259 | 2024-09-16 | JRV | Staff | False alarm / other | Certificate warning on the intranet, renewed. | No impact |   |   | MV | 2024-09-17 |
| TC-24-260 | 2024-09-23 | CAT | Staff | Password / access issue | Contractor account expired a day early, extended after manager confirmed in person. | No impact |   |   | KL | 2024-09-23 |
| TC-24-261 | 2024-09-23 | GOS | Staff | Password / access issue | Locked out after vacation. Reset at the branch with ID. | No impact |   |   | MV | 2024-09-23 |
| TC-24-262 | 2024-09-24 | PKS | Member IT | Lost / stolen device | Work phone left at ball field, wiped, found next day. | No impact |   |   | KL | 2024-09-24 |
| TC-24-263 | 2024-09-25 | PKS | Staff | Payment / wire | Paid a roofing progress invoice to new bank details that came by email. Address was one letter off the contractor's real one. No sign of anyone in our mail. Bank recall got part of it. | Money lost | 68400 | 41000 | KL | 2024-09-29 |
| TC-24-264 | 2024-09-26 | NRR | Staff | Phishing | Email about mailbox storage full. Opened, did not click. | No impact |   |   | MV | 2024-09-27 |
| TC-24-265 | 2024-10-03 | CAT | Staff | MFA fatigue | Teller supervisor: phone kept buzzing with approval requests from 5 am, approved by accident while turning off alarm. Count in the admin console: 47 requests in 38 minutes. Not at a PC, no email beforehand. | Account compromised |   |   | KL | 2024-10-05 |
| TC-24-266 | 2024-10-07 | JRV | Staff | Lost / stolen device | Tablet missing from lobby. Wiped. | No impact |   |   | KL | 2024-10-07 |
| TC-24-267 | 2024-10-15 | NRR | Alert | Network / firewall | Outside scan of the mail relay, firewall dropped it. Alert tuned. | Blocked |   |   | KL | 2024-11-06 |
| TC-24-268 | 2024-10-22 | PKS | Staff | Password / access issue | Account still active for someone who left in the spring. Disabled. | No impact |   |   | KL | 2024-10-23 |
| TC-24-269 | 2024-11-04 | PKS | Staff | Phishing | Email about overdue toll. Three people got the same one. | No impact |   |   | KL | 2024-11-04 |
| TC-24-270 | 2024-11-06 | GOS | Staff | Phishing | Card services lead followed a 'voicemail' email, signed in, approved once on phone, got an error page. Forwarding rule to an outside Gmail appeared 11 minutes later, created from an address at a VPS provider. Only one prompt all day. | Account compromised |   |   | MV | 2024-11-10 |

… (290 more rows in the original file)

**Sheet: Year totals**

| Desk category | Tickets May 24 - Apr 25 | Tickets May 25 - Apr 26 | With harm May 24 - Apr 25 | With harm May 25 - Apr 26 |
|---|---|---|---|---|
| Phishing | 44 | 128 | 3 | 2 |
| MFA fatigue | 7 | 11 | 5 | 10 |
| Account takeover - other | 2 | 1 | 2 | 1 |
| Malware - attachment | 8 | 4 | 2 | 0 |
| Malware - download | 6 | 10 | 0 | 4 |
| Password / access issue | 20 | 28 | 0 | 2 |
| Suspicious call | 11 | 18 | 0 | 1 |
| Payment / wire | 3 | 4 | 3 | 4 |
| Third party | 0 | 6 | 0 | 6 |
| Network / firewall | 2 | 3 | 1 | 1 |
| Lost / stolen device | 4 | 5 | 0 | 0 |
| False alarm / other | 11 | 13 | 0 | 0 |
| Total | 118 | 231 | 16 | 31 |
| 'With harm' is any outcome other than Blocked or No impact. KL 5 May 2026 |   |   |   |   |

**Sheet: Members**

| Code | Credit union | Staff (Jan 2026) | Desk service since |
|---|---|---|---|
| BFK | Back Fork Community CU | 61 | 2017-01-01 |
| CAT | Catawba Run FCU | 118 | 2016-06-01 |
| FRL | Franklin Line Employees CU | 44 | 2016-06-01 |
| GOS | Goshen Pass CU | 140 | 2016-06-01 |
| HBN | Hobbins Knob CU | 57 | 2025-09-01 |
| JRV | James Headwaters CU | 73 | 2018-04-01 |
| NRR | New River Railmen's CU | 96 | 2016-06-01 |
| PKS | Peaks Teachers FCU | 212 | 2016-06-01 |
| SLM | Salem Foundry CU | 88 | 2019-01-01 |
| SMR | Smith River Textile CU | 52 | 2021-07-01 |
| WYT | Wythe Furnace FCU | 39 | 2026-01-01 |

**Sheet: Desk notes**

- Desk notes - Kathryn Lucas, last touched 5 May 2026
- One ticket per credit union per report. If they call back about the same thing I add to the ticket unless it turns into something else, then it gets its own.
- Category is whatever the person said it was when they called. I don't go back and change it.
- Number match on Corvane Verify: switched on member by member from November 2024, last one done 31 January 2025. New members when they join, or soon after.
- Report Phish button went into everyone's Outlook on 1 October 2025. Anything sent with it opens a ticket by itself.
- All members finished moving mail to Microsoft 365 by the end of November 2024. Old hosted server switched off 6 December.
- Loss is what left the building. Recovered is what came back by the time the ticket closed.
- MV = Michael Vargas, left January 2026. IH covers Fridays.

## mafce\_members\_digest\_2026-04.eml

[Open the file](inputs/mafce_members_digest_2026-04.eml) · email, 3 KB

```
From: MAFCE Member Digest <digest@mafce.org>
To: Incident Desk <desk@tinkercreekcuso.com>
Date: Thu, 16 Apr 2026 08:00:00 -0400
Subject: MAFCE Member Digest, April 2026: spring survey results

MID-ATLANTIC FINANCIAL CYBER EXCHANGE
Member Digest, April 2026
Handling: members and their service providers

IN THIS ISSUE
  1. Spring survey results
  2. AI in the inbox
  3. Passerine Transfer, six months on
  4. Payment fraud notes
  5. Dates


1. SPRING SURVEY RESULTS

Thank you to the 64 institutions that replied, all with assets under $1 billion. Last spring we had 58. We asked whether each of these had happened to you in the past twelve months.

                                               2025 (58)   2026 (64)
  Caller tried to get a password or MFA
  reset from your help desk                         5          17
  ...and succeeded at least once                    1           6
  Payment sent to changed bank details             14          16
  Ransomware, systems encrypted                     3           2
  Supplier told you your data was taken             6          21
  Firewall or VPN broken into                       4           4
  Staff member's mailbox used by an outsider       19          27

The survey goes to the security contact at each member. Replies are self-reported and we do not check them. Nine of this year's 64 replies came from credit unions served by Tinker Creek Services, and eight of last year's.

Comments on help desk callers were much alike. The caller is polite, knows an employee's manager and start date, and has lost a phone. Several of you now call the employee back on the number in the HR file before touching anything.


2. AI IN THE INBOX

Researchers now say that more than 80 percent of phishing is AI-written (Corvane, March). Members at the winter meeting agreed that the spelling has improved. If you have a sample you believe was machine-written, send it in. We have had none so far.


3. PASSERINE TRANSFER, SIX MONTHS ON

The exchange tracked 21 member institutions whose files were taken in October. None of them ran Passerine Transfer. The files were held by three suppliers: a statement printer in Virginia, a benefits administrator in Maryland and a collections law firm in Pennsylvania. No member reported any encryption. Two members received a letter from the group asking for payment. Neither paid.


4. PAYMENT FRAUD NOTES

  - Title company mailboxes are being used to change closing instructions. The email is real. Only the account number is false.
  - Members who reached the receiving bank the same day got most of their money back.


5. DATES

  June 11    Member call, 10 am
  Sept 17    Fall meeting, Harrisonburg


To change who receives this digest, reply with the word CHANGE.
```

## ostrander\_leaksite\_review\_2026.pdf

[Open the file](inputs/ostrander_leaksite_review_2026.pdf) · PDF, 81 KB

```
--- page 1 of 2 ---
Ostrander Labs  |  Leak Site Review, US and Canada  |  1 May 2026
1
Ostrander Labs
Ransomware in North America is up 57%
Leak Site Review, 1 May 2025 to 30 April 2026. United States and Canada.
Ransomware crews named 3,784 organizations in the United States and Canada on their leak sites in
the twelve months to the end of April, up from 2,410 in the twelve months before. That is a rise of 57%,
three times last year's 19%, and the highest figure since we began watching in 2019.
October 2025 was the busiest month we have recorded, with 956 posts. Every month of the year was
above the same month a year earlier.
Figure 1. Posts per month, US and Canada, all groups.
Who is posting
Group
May 24 to Apr 25
May 25 to Apr 26
Vantablade
24
830
Blacktern
347
416
Morrow Lock
383
411
Quietus
158
366
NineIron
288
321
Saltire
241
304
Redcap Union
195
227
Grayfen
164
181
Ostler
146
168
Sable Court
138
164

--- page 2 of 2 ---
Ostrander Labs  |  Leak Site Review, US and Canada  |  1 May 2026
2
Vantablade was a minor name until October, when it used an unpublished flaw in the Passerine
Transfer file-exchange server and began listing the companies that ran it, along with a good many of
their customers. It claims to hold files from all of them. Posting tailed off in the second week of
November and the group has been quiet since the new year.
Quietus was busy in January and February, when it announced a 'partnership' and filled its site in the
space of six weeks. Blacktern and Morrow Lock remain the steady high-volume operations and
between them account for more than 800 posts.
Two smaller crews, Hollin and Dray, announced shutdowns in the spring of 2025 and have not been
seen under those names since. Their posts are in the unattributed line.
Which industries
Sector
May 24 to Apr 25
May 25 to Apr 26
Change
Manufacturing
517
689
+33%
Healthcare
334
527
+58%
Professional services
319
516
+62%
Construction
254
379
+49%
Public sector
217
351
+62%
Retail and hospitality
216
313
+45%
Financial services
145
298
+106%
Technology
145
275
+90%
Business services
133
235
+77%
Transport
130
201
+55%
Financial services doubled. Credit unions, savings banks, insurance agencies and title companies all
appear, most of them small.
What we expect
On the present line the 2026-27 total will pass 5,000. Organizations should plan on the basis that
ransomware activity is growing at more than half as much again each year.
How we count
We collect from 41 leak sites and 6 messaging channels every four hours. Each new entry on a site is
one post. We record the name and web address as the group gives them, look up the sector, and
publish the post with the date we first saw it. We do not contact victims and we cannot confirm every
claim. A small number of posts cannot be tied to a group.
The post list for the two years is available to subscribers as a CSV (ostrander_posts_us_ca.csv). Times
are UTC. claimed_gb is the group's own figure. sample_posted is Y where files were shown.
Ostrander Labs is a subscription monitoring service. Subscriber licence held by Tinker Creek Services, LLC, no. OL-20418.
```

## ostrander\_posts\_us\_ca.csv

[Open the file](inputs/ostrander_posts_us_ca.csv) · CSV table, 652 KB

| post\_id | first\_seen\_utc | group | victim\_name | victim\_domain | country | state\_prov | sector | claimed\_gb | sample\_posted |
|---|---|---|---|---|---|---|---|---|---|
| OP-48210 | 2024-05-01 04:50 | Morrow Lock | Praellard Furniture | praellardfurniture.com | US | PA | Retail and hospitality | 2.4 | N |
| OP-48211 | 2024-05-01 07:03 | Ostler | Quanwuld Architects Ltd | quanwuldarchitects.com | CA | ON | Professional services | 51.4 | Y |
| OP-48212 | 2024-05-01 09:37 | Redcap Union | Traskstead Cabinetry | trasksteadcabinetry.com | US | AZ | Manufacturing |   | Y |
| OP-48213 | 2024-05-01 10:05 | Morrow Lock | Bryllwick Plastics Co. | bryllwickplastics.org | CA | BC | Manufacturing |   | Y |
| OP-48214 | 2024-05-01 12:48 | NineIron | Theizzley &amp; Partners CPAs Ltd | theizzley.com | US | TN | Professional services |   | N |
| OP-48215 | 2024-05-01 13:05 | Saltire | Flaegell Dental Associates Ltd | flaegelldental.org | US | TN | Healthcare | 77.5 | N |
| OP-48216 | 2024-05-01 14:46 | Blacktern | Pulbstead Title &amp; Escrow | pulbsteadtitle.com | CA | AB | Financial services |   | Y |
| OP-48217 | 2024-05-01 16:58 | Morrow Lock | Mulvford Township | mulvfordtownship.com | US | CO | Public sector | 35.5 | Y |
| OP-48218 | 2024-05-01 21:05 | Blacktern | Cuskett Water Authority | cuskettwater.com | US | NC | Public sector |   | Y |
| OP-48219 | 2024-05-01 22:54 | Grayfen | Tragwick Plastics Inc. | tragwickplastics.ca | CA | QC | Manufacturing | 259.5 | Y |
| OP-48220 | 2024-05-01 23:13 | Morrow Lock | Grirrison Engineering | grirrisonengineering.com | US | PA | Professional services | 45.4 | Y |
| OP-48221 | 2024-05-01 23:48 | Blacktern | Strogwick Electric | strogwickelectric.com | US | PA | Construction | 84.7 | Y |
| OP-48222 | 2024-05-02 07:05 | Saltire | Werdmoor Systems Ltd | werdmoorsystems.com | US | VA | Technology |   | N |
| OP-48223 | 2024-05-02 16:38 | Redcap Union | Skunwley Industries Co. | skunwleyindustries.com | US | TX | Manufacturing | 88.6 | Y |
| OP-48224 | 2024-05-02 20:12 | Kestrel9 | Prellby Industries | prellbyindustries.com | US | IN | Manufacturing |   | N |
| OP-48225 | 2024-05-02 23:03 | NineIron | Wyndano Marine Inc. | wyndanomarine.com | US | LA | Transport |   | Y |
| OP-48226 | 2024-05-03 00:00 | Blacktern | Kurvane Pediatrics LLC | kurvanepediatrics.com | CA | QC | Healthcare | 249.6 | Y |
| OP-48227 | 2024-05-03 03:07 | Kestrel9 | Grirrby Cabinetry | grirrbycabinetry.com | CA | MB | Manufacturing |   | N |
| OP-48228 | 2024-05-03 04:41 | Morrow Lock | Sentham &amp; Partners CPAs Ltd | sentham.com | US | MO | Professional services |   | N |
| OP-48229 | 2024-05-03 09:48 | Blacktern | Praethby Marine LLC | praethbymarine.com | US | NC | Transport | 222.3 | N |
| OP-48230 | 2024-05-03 10:19 | Blacktern | Naxick Facility Services Ltd | naxickfacility.org | US | WI | Business services | 95.6 | N |
| OP-48231 | 2024-05-03 11:31 | Redcap Union | Rezzuld Networks LLC | rezzuldnetworks.com | US | WI | Technology | 161.0 | Y |
| OP-48232 | 2024-05-03 12:14 | Blacktern | Skoguld Cabinetry Inc. | skoguldcabinetry.com | US | AZ | Manufacturing |   | Y |
| OP-48233 | 2024-05-03 14:50 | Blacktern | Wilbell Packaging | wilbellpackaging.net | US | VA | Manufacturing |   | Y |
| OP-48234 | 2024-05-03 22:02 | Kestrel9 | Muntwick Industries | muntwickindustries.com | US | VA | Manufacturing |   | Y |
| OP-48235 | 2024-05-04 02:47 | Redcap Union | Thoppmere Payroll Inc. | thoppmerepayroll.org | US | MO | Business services |   | N |
| OP-48236 | 2024-05-04 06:09 | Sable Court | Laeppmere Mailing Services Ltd | laeppmeremailing.com | US | LA | Business services | 158.0 | N |
| OP-48237 | 2024-05-04 09:30 | Sable Court | Quithane Water Authority | quithanewater.com | US | MA | Public sector | 38.4 | Y |
| OP-48238 | 2024-05-04 13:44 | Saltire | Grammard Staffing LLC | grammardstaffing.com | US | MN | Professional services |   | N |
| OP-48239 | 2024-05-04 15:16 | Saltire | Rizzano Pediatrics Co. | rizzanopediatrics.ca | CA | NS | Healthcare | 43.8 | Y |
| OP-48240 | 2024-05-04 17:44 | Quietus | Dockwick Mortgage LLC | dockwickmortgage.com | US | WA | Financial services | 46.9 | N |
| OP-48241 | 2024-05-04 19:31 | NineIron | Castham Water Authority | casthamwater.com | US | OH | Public sector | 485.2 | N |
| OP-48242 | 2024-05-04 20:41 | Grayfen | Cozzworth County Schools | cozzworthcounty.com | US | PA | Public sector | 134.4 | N |
| OP-48243 | 2024-05-05 03:05 | Blacktern | Celbwick Auto Group Ltd | celbwickauto.com | US | KY | Retail and hospitality | 51.4 | Y |
| OP-48244 | 2024-05-05 05:04 | Redcap Union | Prenwley Data | prenwleydata.net | CA | QC | Technology | 3.9 | Y |
| OP-48245 | 2024-05-05 06:12 | (unattributed) | Braeckley County Schools | braeckleycounty.com | US | TN | Public sector | 7.4 | Y |
| OP-48246 | 2024-05-05 06:36 | Grayfen | Cregison Packaging Ltd | cregisonpackaging.com | US | SC | Manufacturing |   | Y |
| OP-48247 | 2024-05-05 11:04 | Saltire | Skuntane Title &amp; Escrow Inc. | skuntanetitle.com | US | OH | Financial services | 27.7 | Y |
| OP-48248 | 2024-05-05 15:08 | Redcap Union | Dreillham Fabrication | dreillhamfabrication.com | US | NJ | Manufacturing |   | N |
| OP-48249 | 2024-05-05 15:45 | Blacktern | Marrez Precision Machining Inc. | marrezprecision.com | US | NJ | Manufacturing |   | Y |
| OP-48250 | 2024-05-05 21:41 | Morrow Lock | Leizzmoor Freight Inc. | leizzmoorfreight.com | US | SC | Transport |   | Y |
| OP-48251 | 2024-05-06 00:04 | Blacktern | Treigell County Schools | treigellcounty.com | US | WI | Public sector |   | Y |
| OP-48252 | 2024-05-06 02:05 | Morrow Lock | Shuthov Family Medicine Inc. | shuthovfamily.com | US | CO | Healthcare | 25.6 | Y |
| OP-48253 | 2024-05-06 03:40 | Redcap Union | Loskuld Dental Associates Inc. | loskulddental.org | US | FL | Healthcare |   | Y |
| OP-48254 | 2024-05-06 07:46 | NineIron | Dyppworth Dental Associates Ltd | dyppworthdental.com | US | LA | Healthcare | 19.8 | N |
| OP-48255 | 2024-05-06 08:48 | Saltire | Cuskez Logistics | cuskezlogistics.com | US | KY | Transport |   | N |
| OP-48256 | 2024-05-06 10:51 | Morrow Lock | Lommstead Home Health | lommsteadhome.com | US | CA | Healthcare | 37.2 | N |
| OP-48257 | 2024-05-06 11:07 | Quietus | Crountham Restaurant Group | crounthamrestaurant.com | US | NJ | Retail and hospitality |   | Y |
| OP-48258 | 2024-05-06 12:08 | NineIron | Quommison Architects Inc. | quommisonarchitects.com | US | NC | Professional services |   | N |
| OP-48259 | 2024-05-07 09:16 | Saltire | Quentworth Precision Machining | quentworthprecision.com | US | FL | Manufacturing |   | Y |
| OP-48260 | 2024-05-07 09:28 | Grayfen | Rougstead Orthopedics Inc. | rougsteadorthopedics.org | US | WA | Healthcare |   | Y |
| OP-48261 | 2024-05-07 12:11 | Blacktern | Vounwworth Public Library District | vounwworthpublic.com | US | GA | Public sector | 19.1 | N |
| OP-48262 | 2024-05-07 19:48 | (unattributed) | Bullane Facility Services LLC | bullanefacility.com | US | MI | Business services | 125.2 | N |
| OP-48263 | 2024-05-07 21:00 | Saltire | Grestez Orthopedics Ltd | grestezorthopedics.com | US | NY | Healthcare | 20.8 | Y |
| OP-48264 | 2024-05-07 23:15 | Pale Harbor | Prouckstead Water Authority | proucksteadwater.com | US | TN | Public sector | 21.7 | Y |
| OP-48265 | 2024-05-07 23:55 | Pale Harbor | Laeppuld Roofing LLC | laeppuldroofing.com | US | GA | Construction | 21.2 | Y |
| OP-48266 | 2024-05-08 09:58 | Quietus | Noskcombe Credit Union | noskcombecredit.com | US | AL | Financial services |   | Y |
| OP-48267 | 2024-05-08 12:42 | Kestrel9 | Cyrrard Paving | cyrrardpaving.com | US | AL | Construction |   | Y |
| OP-48268 | 2024-05-08 17:06 | Kestrel9 | Hirdell Paving Ltd | hirdellpaving.ca | CA | BC | Construction | 262.0 | N |

… (6,135 more rows in the original file)

## pell\_harbor\_cyber\_claims\_study\_2026.pdf

[Open the file](inputs/pell_harbor_cyber_claims_study_2026.pdf) · PDF, 66 KB

```
--- page 1 of 2 ---
Pell Harbor Mutual Insurance Company  |  Cyber Claims Study 2026
1
Cyber Claims Study 2026
Claims reported in calendar 2025, with 2024 for comparison. Published 30 March 2026.
Summary
Pell Harbor writes cyber cover for small and mid-sized organizations in 38 states, including 1,540 banks and
credit unions. This is our sixth annual study. It uses every claim reported under a primary cyber policy in the
year, 1,311 in all.
Ransomware and extortion claims rose 27%, from 122 to 155. The average cost of one, where a loss was paid,
was $214,000. Fewer policyholders are paying the criminals. Among financial institutions the commonest claim
was again a payment sent to the wrong place.
Extortion claims
All policyholders
2024
2025
Policies in force (average)
14,200
19,600
Extortion claims
122
155
Ransom paid
50
42
Data taken, nothing encrypted
17
45
Average cost per claim
$221,000
$214,000
Median days of interruption
9
6
The decision not to pay was most often made because the data could be restored, or because counsel advised
that payment bought nothing but a promise. In the 45 claims where nothing had been encrypted, eight
policyholders paid. In three of those the files appeared online in any case.
Claims arising from the Passerine Transfer incident are included. There were 14. Most of the policyholders
affected did not run the product. Their files were with a printer, a benefits administrator or a law firm that did.
Financial institutions
Rates are claims per 1,000 policies in force. There were 1,120 financial institution policies in 2024 and 1,540 in
2025.
Claim type
2024 rate
2025 rate
Average cost 2025
Funds transfer fraud
9.8
10.4
$124,000
Mailbox compromise, no funds lost
7.1
9.7
$31,000
Ransomware and extortion
6.3
5.8
$176,000
Supplier incident
3.6
7.8
$58,000
Other
5.4
5.2
$22,000
In funds transfer fraud, time matters more than anything else. Where the sending bank was told within 24 hours,
61% of the money came back. After 72 hours the figure was 11%.

--- page 2 of 2 ---
Pell Harbor Mutual Insurance Company  |  Cyber Claims Study 2026
2
We ask our claims handlers to record the way in where a claim involves access to the policyholder's own
systems. For financial institutions in 2025 a flaw in an internet-facing device accounted for 22% of these,
against 23% the year before. A sign-in by somebody using a genuine user's account accounted for 54%, against
47%.
Financial institutions with a VPN sign-in page open to the internet had 2.6 times as many intrusion claims as
those without. They are also larger on average, and we have not adjusted for that.
Looking ahead: artificial intelligence
AI now plays a part in most phishing. Corvane (2026) puts the figure at 82%. We have seen our first
claims in which an employee reported a cloned voice: four in 2025, none confirmed by a recording.
Underwriters will be asking about callback procedures at renewal.
Help desk claims
Eleven claims across the book began with a telephone call to a help desk, up from three. Seven of the eleven
were at organizations of fewer than 300 people. In each, the caller asked for a password reset or for a second
factor to be moved to another phone, and in nine the help desk had no written rule for who could ask.
Notes
Figures are for claims as reported, at 31 January 2026. Development on late-reported claims has been small in
past years (under 3%). Pell Harbor runs its own claims and response staff and does not refer to outside
responders. A claim is counted once, under its largest head of loss. Frequency by state is available to brokers on
request. This study is for general information and is not underwriting advice.
```
