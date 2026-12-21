# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## attack\_trends\_register\_2026.xlsx

[Open the file](output/attack_trends_register_2026.xlsx) · Excel workbook, 490 KB

**Sheet: Register**

| Attack Trends Register 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Tinker Creek Services, LLC. Reviewed May 2026 by Y. Rahman. In use 1 July 2026 to 30 June 2027. |   |   |   |   |   |   |   |   |
| ID | What we say | Direction | Confidence | Basis | ATT&amp;CK | What members should do | Status | Last reviewed |
| T-01 | Most break-ins at places our size start with somebody's sign-in, most often handed over to a message that looks real. | Rising | High | Pell Harbor 2026, financial institutions: 54% of break-in claims used a genuine user's account, was 47%. Harrowgate 2026 annex, financial services: phishing, stolen passwords and help desk calls were 67 of 121 cases (55%), was 60 of 118 (51%). Desk: 12 of 24 separate incidents with harm began with … | T1566, T1078.004 | Make reporting easy and quick. Treat a reported sign-in as an incident the same day. Use phishing exercises to practice reporting, not to catch people out. | Revise | 2026-05-20 |
| T-03 | The main way round MFA is now to let the person sign in and then take over the signed-in session. Number match does not stop it, and neither do text codes or an app on the phone. | Rising | Moderate | Desk: 12 incidents at 10 of 11 members, was 4. The number was matched correctly in all 12. Repeated approval requests, last year's version of this line, fell from 4 incidents to 1, at a member where number match was not on yet. Corvane's +146% is not used: per customer it is +17%, and -4% without a … | T1557, T1539, T1550.004 | Security keys or passkeys, starting with people who move money and people with admin rights. Turn off the phone method for anyone who has a key. Keep number match on for everyone else. After a takeover, end all sessions and check mailbox rules the same day. | Revise | 2026-05-20 |
| T-05 | About one break-in in four starts with a flaw in an internet-facing device such as a firewall or VPN, and that share is steady. | Steady | High | Harrowgate 2026 annex, without the public entity pool added in 2025: 158 of 634 (25%), was 154 of 612 (25%). Financial services only: 23%, was 24%. Pell Harbor 2026, financial institutions: 22%, was 23%. Desk: 1 incident in each year. The published 31% is not used. | T1190 | Keep an inventory of what faces the internet and test it every year. Close the VPN login page where staff can come in another way. Replace a firewall when the maker stops supporting it, not because of its age. | Keep | 2026-05-20 |
| T-06 | A new firewall or VPN flaw gets used within days, and sometimes before it is published. A monthly patch window is too slow. | Falling (days) | Moderate | Harrowgate 2026 annex, without the pool: median 9 days from notice to use, was 16. In 36 of 120 dated cases (30%) use came first, was 19%. A second-Saturday window would have been in time in 40 of 120 cases, a 48-hour fix in 68. Desk: one member was broken into 4 days after the notice, with the fix … | T1190 | Put fixes for internet-facing devices on within 48 hours, any day. After each urgent fix, check for new admin accounts and odd sessions. Keep the logs for 90 days. | Revise | 2026-05-20 |
| T-07 | Ransomware and extortion is a steady risk for places our size. It is not growing by a fifth every year. | Steady | High | Pell Harbor 2026, financial institutions: 5.8 claims per 1,000 policies, was 6.3. Harrowgate 2026 annex, without the pool: 222 of 634 cases (35%), was 210 of 612 (34%). MAFCE survey: 2 of 64 had systems encrypted, was 3 of 58. Desk: none in either year. Ostrander's +57% is not used: with the … | T1486, T1657 | Plan for it. Tabletop once a year, and include a version where files are stolen and nothing is locked. | Revise | 2026-05-20 |
| T-08 | In about one extortion case in three, nothing is locked and the files are simply stolen. A tested offline backup gets you running again but cannot bring stolen files back. About one victim in four pays. | Rising | High | Theft only, share of extortion cases. Harrowgate 2026 annex, without the pool: 78 of 222 (35%), was 36 of 210 (17%). Financial services: 19 of 42, was 8 of 40. Pell Harbor 2026: 45 of 155 (29%), was 17 of 122 (14%). Paid: Pell Harbor only, 42 of 155 (27%), was 50 of 122 (41%). In the 45 theft-only … | T1657, T1486, T1490 | Keep the offline copy and the yearly restore test. Hold less member data and know where it is. Decide in advance who makes the call on paying. | Revise | 2026-05-20 |
| T-11 | Payment fraud by changed bank details still costs our members more than anything else, and some of it now starts in our own mailboxes. | Steady | High | Desk: 4 payments, \$312,050 gross, of \$319,530 lost in the year. Two of the four (\$202,850) followed a staff mailbox takeover; last year none did. All losses: \$160,050 recovered (50%), was 55%. Pell Harbor 2026, financial institutions: the commonest claim at 10.4 per 1,000 policies, was 9.8. MAFCE: … | T1534, T1656, T1657, T1564.008 | Call back on a number already on file. No exceptions, including requests from inside. Call the sending bank the same day: Pell Harbor saw 61% come back inside 24 hours and 11% after 72. | Revise | 2026-05-20 |
| T-12 | A cloned voice has now been reported at one member, unproven. Nobody has measured how much phishing is written by AI. | Rising | Low | Desk: 1 call, no loss, no recording, stopped by a callback. Pell Harbor 2026: 4 claims, its first, none confirmed by a recording. Corvane's 82% is the share of 412 IT managers who believe most or all of their phishing is AI-written. Pell Harbor, MAFCE and the CU Operations Monthly article all … | T1566.004, T1588.007 | Nothing to buy. The callback rule in T-11 covers it. | Revise | 2026-05-20 |
| T-13 | Callers pretending to be staff get help desks to reset a password or move MFA to a new phone. It happens at credit unions our size, and it works. | Rising | High | Desk: 7 tickets, 3 got in, was 1 ticket, refused. MAFCE: 17 of 64 tried (27%) and 6 succeeded, was 5 and 1 of 58. Pell Harbor 2026: 11 claims, was 3; 7 of the 11 had fewer than 300 people and 9 had no written rule. Harrowgate 2026 annex, financial services: 12 of 121 cases (10%), was 5 of 118 (4%). | T1566.004, T1656, T1098.005, T1556.006 | Write one rule: no reset and no new phone until you call the person back on the number in the HR file, or see them in person. Applies to weekends, executives and our own desk. Test it. | Revise | 2026-05-20 |
| T-14 | Our data can be stolen from a supplier without anyone touching our own systems, and one supplier can hit several members at once. | Rising | High | Desk: one break-in at a statement printer exposed statement files at 6 members, was none. MAFCE: 21 of 64 were told by a supplier (33%), was 6 of 58 (10%). Pell Harbor 2026, financial institutions: 7.8 supplier claims per 1,000 policies, was 3.6. Harrowgate, without the pool: 8% of cases, was 7%. … | T1199 | List which suppliers hold member data and how much. Ask them to delete what they no longer need. Have the member notice and the lawyer's number ready. | Revise | 2026-05-20 |
| T-19 | Attackers send a short code and ask staff to type it in at Microsoft's real sign-in page, which signs the attacker in. Nothing on the screen is fake, and neither number match nor a security key stops it. | Rising | Moderate | Desk: 3 of the 12 incidents in T-03 (October, February, March), was none. Corvane 2026: 17,900 detections of this kind after it began counting on 9 September 2025, so there is no outside trend yet. | T1528, T1566.002 | Block device code sign-in in Microsoft 365. Check the sign-in log first for meeting-room equipment that uses it. Tell staff never to type in a code that somebody sent them. | New 2026 | 2026-05-20 |
| T-20 | Web pages posing as a robot check or a browser update tell people to paste a command into Windows. This has replaced attachments as the way malware gets onto our PCs. | Rising | Low | Desk: 4 PCs at 4 members, was none. Attachments: none with harm, was 2. No outside source in this year's set counts it. | T1204.004, T1059.001 | Turn off the Windows Run box for staff who do not need it. Endpoint tool on every PC. One line for staff: no real website asks you to press Windows and R. | New 2026 | 2026-05-20 |
| Desk figures are May to April and compare 2025-26 with 2024-25. 'Was' means the year before. An incident is one event, however many tickets it raised. Outside reports cover calendar 2025 unless the Sources tab says otherwise. |   |   |   |   |   |   |   |   |

**Sheet: Where the 18 went**

| Where each of the 2025 lines went |   |   |   |   |
|---|---|---|---|---|
| All eighteen 2025 lines. Ten stay under the same number, two are merged, six are retired. Two new lines bring the list to twelve. |   |   |   |   |
| 2025 ID | What we said in 2025 | What happened | Live in 2026 as | Why |
| T-01 | The commonest first step against our members is a message that gets someone to hand over a sign-in. | Revised | T-01 | Still true and now stronger. Last year's basis counted tickets by the label the caller gave. One of the five 'MFA fatigue' tickets was a message and a captured session. |
| T-02 | Most phishing is trying to get malware onto a PC. | Retired | - | Not so. None of this year's 12 message-led incidents put malware on a PC; all of them took a sign-in (T-01). Malware now comes from web pages (T-20). |
| T-03 | Push fatigue is the main way round MFA, and number match takes care of it. | Revised | T-03 | Was about repeated approval requests. Number match did stop those. It does not stop a captured session, which is now the main way round MFA. T-04 is folded in here. |
| T-04 | Text message codes are the weak form of MFA. An app on the phone is enough for staff. | Merged into T-03 | T-03 | The first half holds and is now in T-03. The second half is wrong: staff used the app correctly in all 12 session takeovers. |
| T-05 | About one break-in in four starts with a flaw in an internet-facing device such as a firewall or VPN, and that share is steady. | Kept | T-05 | Words unchanged. The 31% in this year's Harrowgate report comes from a public entity pool added in 2025. Without it the share is 25% both years. |
| T-06 | When a firewall or VPN flaw is published we have two to four weeks before it gets used, so a monthly patch window is fine. | Revised | T-06 | Wrong for this year. Like for like, notice to use fell from 16 days to 9, and 30% of cases were used before notice. The advice changes from a monthly window to 48 hours. |
| T-07 | Ransomware attacks are growing by about a fifth every year. | Revised | T-07 | The growth figure counted posts on criminals' websites. Claims and casework for places our size are level. |
| T-08 | Ransomware means encrypted systems, and a good offline backup is the answer. | Revised | T-08 | Encryption is no longer close to universal. Theft alone is about a third of cases. T-09 is folded in here. |
| T-09 | About two victims in five pay the ransom. | Merged into T-08 | T-08 | Now about one in four: 42 of 155 (27%), was 50 of 122. Pell Harbor is the only source. |
| T-10 | Break-ins are being found faster because defenders are getting better at it. | Retired | - | Not so. Harrowgate's fall from 14 days to 11 comes from a pool of townships and schools added in 2025, where most cases were announced by the attacker's own demand. Without the pool it is 15 days, was 14. The advice to keep 90 days of logs moves to T-06. |
| T-11 | Payment fraud by changed bank details costs our members more than anything else. | Revised | T-11 | Still the biggest loss. New this year: two of the four payments followed a takeover of one of our own mailboxes. |
| T-12 | Cloned voices and AI-written phishing are talked about more than they are seen. One to watch. | Revised | T-12 | First reported cloned voice. The AI phishing figure going round is an opinion poll. |
| T-13 | Calling the help desk to get an MFA reset is something that happens to big companies. | Revised | T-13 | Last year we said this happens to big companies. It happened here three times. |
| T-14 | A break-in at a supplier is rare for us, and would hit several members at once. | Revised | T-14 | Last year we called it rare. One supplier exposed six members in October. |
| T-15 | Guessing common passwords against old mail logins is a leading way into our mailboxes. | Retired | - | Dealt with. The old mail server went off on 6 December 2024 and there has been no case since. The 2 cases it rested on were both on that server. |
| T-16 | Office macros are the main way malware gets delivered. | Retired | - | No case since August 2024. Keep macros blocked. See T-20 for what replaced them. |
| T-17 | A rogue Wi-Fi access point near a branch is a realistic way in. | Retired | - | No ticket in two years and no outside source reports one. The test time is better spent on T-13 and T-03. |
| T-18 | Misuse of access by staff goes under-reported at credit unions our size. | Retired | - | There has never been a figure behind it and this year's sources have none. That means no evidence either way. Keep the quarterly access review: the desk found leavers' accounts still live in both years. |
| New ID | What we say | Status | Live in 2026 as | Why it has its own line |
| T-19 | Attackers send a short code and ask staff to type it in at Microsoft's real sign-in page, which signs the attacker in. Nothing on the screen is fake, and neither number match nor a security key stops it. | New | T-19 | It needs its own fix. A security key stops a fake page but not this, because every page is Microsoft's own. |
| T-20 | Web pages posing as a robot check or a browser update tell people to paste a command into Windows. This has replaced attachments as the way malware gets onto our PCs. | New | T-20 | Four PCs in eight months, none before, and the defenses in T-02 and T-16 do not touch it. |
| Lines dropped before 2025 carried R numbers and are on the Retired lines tab. Only one is on file as dropped in 2024: R-03, attackers mostly strike on weekends. |   |   |   |   |

**Sheet: How we use it**

| How the register works |   |
|---|---|
| What it is | One line for each thing we tell members about how attackers work. Members copy from it into their risk assessments, and we use it to decide where the test days go. |
| IDs | A number is never reused. New lines carry on from the last one. |
| Status | Keep, Revise, Retire, New. Merged lines keep the lower number and the other is retired with a note saying where it went. |
| Direction | Rising, Steady, Falling or Unknown, for members of our size, over the last year. Where the figure is a number of days, the word is followed by (days). |
| Confidence: High | Two or more independent outside sources agree, and our own log does not say otherwise. |
| Confidence: Moderate | One outside source with a stated method, or five or more separate events in our own log. |
| Confidence: Low | Anything less. |
| Basis | Name the source and the figure. |
| Year | May to April for our own log. Outside reports as published. |
| Added in 2026: separate events | Tickets about one event count once. Six letters about one supplier are one event. A payment made from a mailbox that was already taken over belongs to the takeover. |
| Added in 2026: like for like | Where a source changed who or what it counts between two years, we compare only the part that is in both years, and say so in Basis. |
| Added in 2026: independent | A source that quotes another source is not a second source. |
| Which tabs to share | Green tabs are for members. Gold tabs are our workings and name members by code, so they stay inside Tinker Creek. Grey tabs are data from reports we pay for. Check the license before passing those on. |

**Sheet: Retired lines**

| Retired lines |   |   |   |
|---|---|---|---|
| ID | What we said | Retired | Why |
| R-03 | Attackers mostly strike on weekends. | May 2024 | Desk log showed no pattern over three years. |
| R-06 | Small credit unions are below attackers' notice. | May 2023 | Plainly not so. |
| R-11 | USB drops are worth a test each year. | May 2025 | Nobody has seen one used in anger. Test days better spent. |
| T-02 | Most phishing is trying to get malware onto a PC. | May 2026 | Not so. None of this year's 12 message-led incidents put malware on a PC; all of them took a sign-in (T-01). Malware now comes from web pages (T-20). |
| T-04 | Text message codes are the weak form of MFA. An app on the phone is enough for staff. | May 2026 | Merged into T-03. The first half holds and is now in T-03. The second half is wrong: staff used the app correctly in all 12 session takeovers. |
| T-09 | About two victims in five pay the ransom. | May 2026 | Merged into T-08. Now about one in four: 42 of 155 (27%), was 50 of 122. Pell Harbor is the only source. |
| T-10 | Break-ins are being found faster because defenders are getting better at it. | May 2026 | Not so. Harrowgate's fall from 14 days to 11 comes from a pool of townships and schools added in 2025, where most cases were announced by the attacker's own demand. Without the pool it is 15 days, was 14. The advice to keep 90 days of logs moves to T-06. |
| T-15 | Guessing common passwords against old mail logins is a leading way into our mailboxes. | May 2026 | Dealt with. The old mail server went off on 6 December 2024 and there has been no case since. The 2 cases it rested on were both on that server. |
| T-16 | Office macros are the main way malware gets delivered. | May 2026 | No case since August 2024. Keep macros blocked. See T-20 for what replaced them. |
| T-17 | A rogue Wi-Fi access point near a branch is a realistic way in. | May 2026 | No ticket in two years and no outside source reports one. The test time is better spent on T-13 and T-03. |
| T-18 | Misuse of access by staff goes under-reported at credit unions our size. | May 2026 | There has never been a figure behind it and this year's sources have none. That means no evidence either way. Keep the quarterly access review: the desk found leavers' accounts still live in both years. |
|   | Lines before 2025 carried R numbers. The register was renumbered in May 2025. |   |   |

**Sheet: Close calls**

| Close calls and assumptions |   |   |   |
|---|---|---|---|
| Places where somebody careful could have gone the other way. |   |   |   |
| # | What | Why it is close | What I did, and what would change it |
| 1 | T-07 ransomware: Steady | The cleaned leak-site list is still up 14%, and financial services in it is up 23% (141 to 173). Against that, insurance claims per policy fell, Harrowgate's share is level, and credit unions named went from 31 to 30. | Steady. The list counts what criminals claim and nobody checks it. Insurance claims per policy are the better measure for places our size. A second year of rising claims per policy would change it. |
| 2 | T-14 suppliers: Rising | Nearly all of the rise is one event, the Passerine Transfer theft in October. MAFCE counted 21 member institutions hit in that event, and 21 is also its whole survey figure for this line. | Rising, because members were exposed this year and not last. One event is not a trend. If nothing similar happens by next May, set it to Steady. |
| 3 | T-03 session takeover: Rising | The rise is in our own log (4 to 12), helped by MAFCE (mailbox used by an outsider: 33% to 42%). Corvane's count per customer is close to level (14.2 to 16.6, or 13.7 without its new rule). Part of our rise could be better spotting. | Rising, Moderate. The nine members we had all along went from 4 to 11, so two new members do not explain it. |
| 4 | T-19 device codes: Moderate | Only 3 desk events, and the one outside source is Corvane, which sells sign-in products and only started counting in September. | Moderate under our rule (one outside source with a stated method). Anyone reading it as Low would not be wrong. The fix is cheap either way. |
| 5 | T-20 paste and run: Low | Four events. One more would make it Moderate. | Kept to the rule. Low describes the evidence. It still deserves attention. |
| 6 | T-01 number of incidents | 12 of 24 depends on counting linked tickets once. By ticket it is 12 of 31. | Counted by event. Both counts are on the Desk summary tab. |
| 7 | Desk readings before number match | TC-24-236 and TC-24-270 have no number in them because number match was not on yet. I read both as captured sessions: a link, one prompt, then use from a hosting company within minutes. | If both were read as fatigue, last year would be 2 captured sessions and the rise would be steeper. |
| 8 | What counts as a help desk attempt | Included TC-25-110 (wanted a password read out) and TC-26-090 (wanted MFA moved to text messages). TC-26-009 says it was the third call that week but is one ticket, so it counts once. | Seven is a floor. Calls fishing for who handles wires are left out. |
| 9 | Who did the resets | TC-25-053 says 'our weekend cover' moved the controller's phone, and TC-25-162 does not say who did it. The log does not make clear whether that was the member's help desk or ours. | Needs a check with Kathryn before the council meets. The new rule is written to bind our own desk too. |
| 10 | T-13: overlap with MAFCE | Nine of MAFCE's 64 replies, and eight of last year's 58, came from our own members, so the survey is not fully separate from our log. | Took out every member of ours that could be in it. The rise holds: 11 of 55 tried, was 4 of 50 (Other sources tab). |
| 11 | T-06: size of the sample | Nine days rests on 84 cases. Financial services alone is 15 cases (8 days). One source only. | Moderate. The two firewall break-ins in our own log fit it. |
| 12 | T-08: Passerine in the insurer's figures | 14 of Pell Harbor's extortion claims come from that one event. If all 14 were theft only, the rest are 31 of 141 (22%). | Still up from 14%. Harrowgate shows the same rise with supplier cases left out. |
| 13 | Leak-site clean-up | Every Vantablade post from 6 October to 8 November is treated as Passerine (812 posts, 812 victims). Ostrander does not mark them. A Quietus post in January or February counts as a re-listing when the same web address was in that batch (216 posts). | The group made 24 posts in the whole of the year before, so the error is a handful at most. |
| 14 | T-18 staff misuse: retired | No evidence for it, and none against it. | Retired because the line has never had a figure. The quarterly access review stays. The first real case would bring it back under a new number. |
| 15 | The 2025 wording of T-03 | Last year's basis said 5 fatigue tickets. TC-25-017 was one of them and reads as a captured session: one prompt, number typed in, mailbox rule seven minutes later. | 2024-25 is restated here as 4 fatigue and 4 captured sessions. Ticket and loss totals for 2024-25 do not change. |
| 16 | Goshen Pass: what the answer rests on | Takes the quotes and the IT person's statements as given: the VPN cannot use keys, Microsoft sign-ins can, and everything the 22 remote people need can come through Microsoft 365. | If one system can only be reached over the VPN, item 3 needs a new quote. Items 2 and 4 still stand. |
| 17 | ATT&amp;CK numbers | There was no way to check the numbers against the live ATT&amp;CK site while doing this. T1204.004, for paste and run, is a recent addition. | Quick look-up before anyone loads them into a tool. |

**Sheet: Test days**

| Where the test days should go from July 2026 |   |   |   |
|---|---|---|---|
| A proposed order for Dwight to agree. No day counts, because the number of days available is not in the papers I had. |   |   |   |
| Order | Test | Lines | Why, and what a pass looks like |
| 1 | Call the help desk and ask for a reset or a new phone. Include a weekend. | T-13 | 3 of 7 real attempts worked. Pass: the caller gets nothing until somebody calls back on the HR number. Include the Tinker Creek desk. |
| 2 | Send staff to a look-alike sign-in page that passes the session on, and send a device code. | T-03, T-19 | 12 takeovers. Pass: keys refuse the page, device codes are blocked, and the desk hears about it within the hour. |
| 3 | Takeover drill: one test mailbox, one planted mailbox rule. | T-11, T-03 | \$202,850 followed two takeovers. In one the sign-in was reset after a day, but the mailbox rule was found after the money had gone. Pass: sessions ended and rules checked the same day. |
| 4 | Changed bank details request, from outside and from an inside mailbox. | T-11 | The callback was skipped in February, and last year one was made to the number in the email. Pass: callback to the number on file, whoever is asking. |
| 5 | Internet-facing devices: what is exposed, how long the last urgent fix took, and whether anyone is already in. | T-05, T-06 | 1 in 4 break-ins. Pass: fix on within 48 hours and a check for new admin accounts afterwards. |
| 6 | Robot-check page that asks for Windows and R. | T-20 | 4 PCs. Pass: the command does not run, or the alert is acted on in minutes. |
| Stop | Branch wireless check (was every second year). | T-17 | Retired. Nothing in two years of tickets. |

**Sheet: Sources**

| What each source is, and how far to lean on it |   |   |   |
|---|---|---|---|
| Source | What it is | What I used it for | What to watch for |
| Desk log, Kathryn Lucas, May 2024 to April 2026 | 349 tickets. 9 members, then 11. | Own events and losses. Re-read ticket by ticket (Harm tickets tab). | Desk category is what the caller said. Report Phish button since 1 Oct 2025 opens a ticket by itself: 86 tickets, none with harm. Ticket volume is not a measure of attacks. |
| Harrowgate Breach Casebook 2026 and annex | Response firm. 884 cases closed in 2025, 612 in 2024. | All figures recut from the annex without channel P, and for financial services. | Became sole responder for the Lakes Public Entity Pool on 1 Jan 2025: 250 cases in 2025, none in 2024. The pool moves every headline. Sells edge reviews. Independent of Pell Harbor. |
| Pell Harbor Cyber Claims Study 2026 | Insurer. 1,311 claims in 2025. Separate table for 1,540 financial institutions. | Best outside match for our members. Rates per 1,000 policies, not raw counts. | Raw extortion claims rose 27%, but policies rose 38%. Its 82% AI figure is Corvane's. VPN login page finding (2.6 times the intrusion claims) is not adjusted for size. |
| Ostrander Leak Site Review 2026 and post list | Counts victims named on criminals' own websites, US and Canada. | Used only to test last year's growth claim. | Nobody checks the posts. One crew's October event is 812 of 3,784. Another crew re-listed 216 of the same victims. |
| Corvane Identity Threat Report 2026 | Sells the sign-in product all our members use. | Push fatigue per customer. Device code detections. | Customers went from 2,900 to 6,100 through a takeover, and a new rule was added in September. 82% AI is an opinion poll. It says number match closes the gap on captured sessions. Our log says it does not: 12 of 12. |
| MAFCE Member Digest, April 2026 | Survey, 64 replies (58 last year), all under \$1 billion. | Second source on help desk calls, suppliers and mailboxes. | Self-reported and not checked. 9 of the 64 are our own members. Its AI figure is Corvane's. |
| CU Operations Monthly, 4 May 2026 | Trade article. | Nothing. | No figures of its own. Repeats Harrowgate, Ostrander and Corvane headlines. The buying advice comes from vendors at a trade show. |

**Sheet: Number trail**

| Where each number came from |   |   |   |   |
|---|---|---|---|---|
| Each figure quoted in the register or the briefing. The value column is a live formula into the working tabs. |   |   |   |   |
| Line | Figure | Last year | This year | Where it comes from |
| All | Desk tickets | 118 | 231 | Desk summary |
| All | opened by the Report Phish button | 0 | 86 | Desk summary |
| All | Tickets with harm | 16 | 31 | Desk summary |
| All | Separate incidents with harm | 16 | 24 | Desk summary |
| All | Gross loss | 214250 | 319530 | Desk summary |
| All | Recovered | 117950 | 160050 | Desk summary |
| All | share recovered | 0.5505 | 0.5009 | Desk summary |
| T-01 | Break-in claims using a genuine user's account, financial institutions | 0.47 | 0.54 | Pell Harbor p.2 |
| T-01 | Sign-ins and people, financial services cases | 60 | 67 | Harrowgate recut |
| T-01 | share | 0.5085 | 0.5537 | Harrowgate recut |
| T-01 | Captured sessions at our members | 4 | 12 | Desk summary, from Harm tickets |
| T-03 | Members with at least one |   | 10 | Desk summary |
| T-03 | Captured sessions, same nine members | 4 | 11 | Desk summary |
| T-03 | Repeated approval requests | 4 | 1 | Desk summary |
| T-03 | Corvane session capture per customer | 14.2069 | 16.6148 | Other sources |
| T-03 | change |   | 0.1695 | Other sources |
| T-03 | without the new rule, change |   | -0.0371 | Other sources |
| T-03 | Corvane push fatigue per customer | 13.4138 | 4.9672 | Other sources |
| T-05 | Exploited, as published | 0.2516 | 0.3145 | Harrowgate p.2 |
| T-05 | Exploited, pool only |   | 0.48 | Harrowgate recut |
| T-05 | Exploited, without the pool | 0.2516 | 0.2492 | Harrowgate recut |
| T-05 | Exploited, financial services | 0.2373 | 0.2314 | Harrowgate recut |
| T-05 | Flaw in an internet-facing device, financial institutions | 0.23 | 0.22 | Pell Harbor p.2 |
| T-05 | Firewall incidents at our members | 1 | 1 | Desk summary |
| T-06 | Median days notice to use, as published | 15.5 | 31 | Harrowgate p.5. 2024 works out at 15.5 and is printed as 16. |
| T-06 | Median days, without the pool | 15.5 | 9 | Harrowgate recut |
| T-06 | Used before the notice | 22 | 36 | Harrowgate recut |
| T-06 | share of dated cases | 0.1864 | 0.3 | Harrowgate recut |
| T-06 | Dated cases | 118 | 120 | Harrowgate recut |
| T-06 | Second-Saturday window in time | 58 | 40 | Harrowgate recut |
| T-06 | 48-hour fix in time | 90 | 68 | Harrowgate recut |
| T-07 | Extortion claims per 1,000 policies, financial institutions | 6.3 | 5.8 | Pell Harbor p.1 |
| T-07 | Extortion share of cases, without the pool | 0.3431 | 0.3502 | Harrowgate recut |
| T-07 | Posts as published | 2410 | 3784 | Ostrander p.1 |
| T-07 | October event posts |   | 812 | Leak sites recut |
| T-07 | Re-listed posts |   | 216 | Leak sites recut |
| T-07 | Separate victims, event taken out | 2314 | 2644 | Leak sites recut |
| T-07 | change |   | 0.1426 | Leak sites recut |
| T-07 | Financial services, same basis | 141 | 173 | Leak sites recut |
| T-07 | Credit unions, same basis | 31 | 30 | Leak sites recut |
| T-08 | Theft only, share of extortion, without the pool | 0.1714 | 0.3514 | Harrowgate recut |
| T-08 | Theft only, financial services, cases | 8 | 19 | Harrowgate recut |
| T-08 | Theft only, share of claims | 0.1393 | 0.2903 | Pell Harbor p.1 |
| T-08 | Ransom paid, share of claims | 0.4098 | 0.271 | Pell Harbor p.1 |
| T-10 | Median days to discovery, as published | 14 | 11 | Harrowgate p.4 |
| T-10 | Median days, without the pool | 14 | 15 | Harrowgate recut |
| T-11 | Payments to changed bank details | 3 | 4 | Desk summary |
| T-11 | gross | 214250 | 312050 | Desk summary |
| T-11 | followed a takeover of our own mailbox | 0 | 202850 | Desk summary |
| T-11 | Funds transfer fraud per 1,000 policies | 9.8 | 10.4 | Pell Harbor p.1 |
| T-11 | Sent to changed details, share of MAFCE replies | 0.2414 | 0.25 | Other sources |
| T-13 | Attempts on the desk log | 1 | 7 | Desk summary |
| T-13 | that worked | 0 | 3 | Desk summary |
| T-13 | MAFCE replies with an attempt | 0.0862 | 0.2656 | Other sources |
| T-13 | leaving out our own members | 0.08 | 0.2 | Other sources |
| T-13 | Help desk claims, whole book | 3 | 11 | Pell Harbor p.2 |
| T-13 | Voice and help desk, financial services, share | 0.0424 | 0.0992 | Harrowgate recut |

… (9 more rows in the original file)

**Sheet: Desk summary**

| Desk log: totals by year |   |   |   |
|---|---|---|---|
| Every count is a formula on the All tickets tab. Years run May to April. |   |   |   |
| Tickets | 2024-25 | 2025-26 | Note |
| Tickets | 118 | 231 | Matches the desk's Year totals tab (118 and 231) |
| opened by the Report Phish button | 0 | 86 | Button went live 1 October 2025 |
| everything else | 118 | 145 | The fair comparison. Part of the rise is two new members. |
| phishing reports without the button | 44 | 42 | Level |
| Tickets with harm | 16 | 31 | Matches the desk's tab (16 and 31) |
| Separate incidents with harm | 16 | 24 | Larkmoor counts once. Two payments belong to earlier takeovers. |
| Gross loss | 214250 | 319530 |   |
| Recovered | 117950 | 160050 | By the time the ticket closed |
| Separate incidents with harm, by my reading | 2024-25 | 2025-26 | Note |
| Captured session, fake page | 4 | 9 |   |
| Captured session, device code | 0 | 3 |   |
| Repeated approval requests | 4 | 1 |   |
| Help desk talked into a reset | 0 | 3 |   |
| Payment to changed bank details | 3 | 2 | Payments that did not start in our own mailboxes. Two more are inside the takeover events. |
| Supplier break-in | 0 | 1 | One event, six tickets |
| Pasted command | 0 | 4 |   |
| Attachment | 2 | 0 |   |
| Firewall or VPN flaw | 1 | 1 |   |
| Password guessed, old mail server | 2 | 0 |   |
| Check: should equal separate incidents | 16 | 24 |   |
| Totals used in the register | 2024-25 | 2025-26 | Note |
| All captured sessions | 4 | 12 | T-01, T-03 |
| as a share of separate incidents | 0.25 | 0.5 |   |
| Help desk attempts, all | 1 | 7 | T-13. Includes the ones that were refused. |
| Payments to changed bank details, tickets | 3 | 4 | T-11 |
| Payments to changed bank details, gross | 214250 | 312050 | T-11 |
| of which followed a takeover of our own mailbox | 0 | 202850 | TC-25-136 and TC-26-052 |
| Share of all losses recovered | 0.5505 | 0.5009 |   |
| Same nine members in both years | 2024-25 | 2025-26 | Note |
| Separate incidents with harm | 16 | 21 | Leaves out Hobbins Knob (joined Sept 2025) and Wythe Furnace (Jan 2026) |
| Captured sessions | 4 | 11 | The rise is not the new members |
| Captured sessions 2025-26, by member | Count | Share |   |
| Back Fork (BFK) | 1 | 0.0833 |   |
| Catawba Run (CAT) | 2 | 0.1667 |   |
| Franklin Line (FRL) | 1 | 0.0833 |   |
| Goshen Pass (GOS) | 1 | 0.0833 |   |
| Hobbins Knob (HBN) | 1 | 0.0833 |   |
| James Headwaters (JRV) | 1 | 0.0833 |   |
| New River (NRR) | 1 | 0.0833 |   |
| Peaks Teachers (PKS) | 2 | 0.1667 |   |
| Salem Foundry (SLM) | 1 | 0.0833 |   |
| Smith River (SMR) | 1 | 0.0833 |   |
| Wythe Furnace (WYT) | 0 | 0 | Its one takeover was by repeated requests, before number match was on |
| Members with at least one | 10 |   |   |

**Sheet: Harm tickets**

| How I read the tickets that matter |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| The 47 tickets with harm, then 10 without harm that bear on a line. The desk log keeps the label the caller gave. I read the words instead. |   |   |   |   |   |   |   |   |   |   |   |
| How I read them: |   |   |   |   |   |   |   |   |   |   |   |
| 1. Many prompts and no link or page: repeated approval requests (fatigue). |   |   |   |   |   |   |   |   |   |   |   |
| 2. One prompt after following a link, then the same session used from somewhere else: a captured session. If the page was Microsoft's own and a code was typed in, it is the device code kind. |   |   |   |   |   |   |   |   |   |   |   |
| 3. A person phoned and a password or phone was changed: help desk. The label on the ticket does not matter. |   |   |   |   |   |   |   |   |   |   |   |
| 4. Tickets about one event share an event number and count once. A payment that followed a takeover belongs to the takeover. |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Opened | Member | Desk category | My reading | What in the ticket decided it | Number matched? | Event | Counts as event | Gross loss \$ | Recovered \$ | How sure |
| TC-24-219 | 2024-05-21 | SMR | Account takeover - other | Password guessed, old mail server | Long run of guesses, one or two per account, on the old mail server. | - | E01 | 1 |   |   | Clear |
| TC-24-226 | 2024-06-11 | SLM | MFA fatigue | Repeated approval requests | Thirty or forty prompts near midnight, no link, not at a computer. | Not on yet | E02 | 1 |   |   | Clear |
| TC-24-236 | 2024-07-18 | PKS | Phishing | Captured session, fake page | Link, sign-in, one approval, then the same session from a hosting company two minutes later. | Not on yet | E03 | 1 |   |   | Clear |
| TC-24-239 | 2024-08-06 | CAT | Malware - attachment | Attachment | Macro in an invoice spreadsheet. | - | E04 | 1 |   |   | Clear |
| TC-24-246 | 2024-08-22 | NRR | MFA fatigue | Repeated approval requests | About 20 prompts, then a text saying to accept. No link. | Not on yet | E05 | 1 |   |   | Clear |
| TC-24-256 | 2024-09-12 | FRL | Account takeover - other | Password guessed, old mail server | Shared mailbox on the old server, password Summer2024. Guessed or reused. | - | E06 | 1 |   |   | Likely |
| TC-24-263 | 2024-09-25 | PKS | Payment / wire | Payment to changed bank details | Look-alike address. Nobody in our mail. | - | E07 | 1 | 68400 | 41000 | Clear |
| TC-24-265 | 2024-10-03 | CAT | MFA fatigue | Repeated approval requests | 47 requests in 38 minutes, no email first. | Not on yet | E08 | 1 |   |   | Clear |
| TC-24-270 | 2024-11-06 | GOS | Phishing | Captured session, fake page | Voicemail link, signed in, one prompt, forwarding rule from outside 11 minutes later. | Not on yet | E09 | 1 |   |   | Clear |
| TC-24-283 | 2024-12-10 | FRL | MFA fatigue | Repeated approval requests | 26 prompts. Last site waiting for number match. | Not on yet | E10 | 1 |   |   | Clear |
| TC-24-285 | 2024-12-19 | SLM | Payment / wire | Payment to changed bank details | Fax and a look-alike domain registered the day before. | - | E11 | 1 | 52150 | 52150 | Clear |
| TC-25-008 | 2025-01-15 | NRR | Malware - attachment | Attachment | Zip attachment with a script inside. | - | E12 | 1 |   |   | Clear |
| TC-25-011 | 2025-01-29 | FRL | Network / firewall | Firewall or VPN flaw | Unknown admin session. Flaw public for two weeks, fix waiting for the monthly window. | - | E13 | 1 |   |   | Clear |
| TC-25-017 | 2025-02-19 | JRV | MFA fatigue | Captured session, fake page | Logged as fatigue, but one prompt only. Typed the number from the page into Verify. Rule made seven minutes later. | Yes | E14 | 1 |   |   | Clear |
| TC-25-028 | 2025-03-27 | BFK | Phishing | Captured session, fake page | Secure message link, number entered as usual, contacts exported from a hosting range. | Yes | E15 | 1 |   |   | Clear |
| TC-25-035 | 2025-04-08 | GOS | Payment / wire | Payment to changed bank details | Contractor's mailbox broken into, not ours. Callback went to the number in the email. | - | E16 | 1 | 93700 | 24800 | Clear |
| TC-25-045 | 2025-05-20 | CAT | MFA fatigue | Captured session, fake page | Logged as fatigue, but one request, number matched, same session from Chicago in four minutes. | Yes | E17 | 1 |   |   | Clear |
| TC-25-053 | 2025-06-14 | PKS | Password / access issue | Help desk talked into a reset | Caller had employee number and manager. Verify moved and password reset by weekend cover. | - | E18 | 1 |   |   | Clear |
| TC-25-067 | 2025-07-09 | SLM | MFA fatigue | Captured session, fake page | Logged as fatigue, but a QR code in a fake HR email, number matched, one prompt. | Yes | E19 | 1 |   |   | Clear |
| TC-25-079 | 2025-07-30 | BFK | Network / firewall | Firewall or VPN flaw | Extra admin account dated two days before the fix, which went on six days after the notice. So in use by day 4. | - | E20 | 1 |   |   | Clear |
| TC-25-086 | 2025-08-14 | PKS | Phishing | Captured session, fake page | Link from a real partner mailbox. Log shows MFA satisfied, then same session ID from Frankfurt. | Yes | E21 | 1 |   |   | Clear |
| TC-25-092 | 2025-08-27 | NRR | Malware - download | Pasted command | Robot check told her to press Windows and R and paste. | - | E22 | 1 |   |   | Clear |
| TC-25-097 | 2025-09-10 | SMR | Payment / wire | Payment to changed bank details | Look-alike domain. Our mail checked twice and clean. | - | E23 | 1 | 61900 | 38400 | Clear |
| TC-25-100 | 2025-09-23 | NRR | MFA fatigue | Captured session, fake page | Logged as fatigue, but a fake Verify email, number typed, single request, mail read for three days. | Yes | E24 | 1 |   |   | Clear |
| TC-25-115 | 2025-10-21 | FRL | MFA fatigue | Captured session, device code | Code sent over Teams, typed at the real Microsoft page. Nothing fake. | Yes | E25 | 1 |   |   | Clear |
| TC-25-118 | 2025-10-27 | CAT | Third party | Supplier break-in | Larkmoor, same event as the five below. | - | E26 | 1 |   |   | Clear |
| TC-25-121 | 2025-10-27 | PKS | Third party | Supplier break-in | Larkmoor. Nothing on our own systems. | - | E26 | 0 |   |   | Clear |
| TC-25-122 | 2025-10-28 | GOS | Third party | Supplier break-in | Larkmoor. | - | E26 | 0 |   |   | Clear |
| TC-25-123 | 2025-10-28 | SLM | Third party | Supplier break-in | Larkmoor. | - | E26 | 0 |   |   | Clear |
| TC-25-125 | 2025-10-29 | HBN | Third party | Supplier break-in | Larkmoor. | - | E26 | 0 |   |   | Clear |
| TC-25-128 | 2025-10-30 | NRR | Third party | Supplier break-in | Larkmoor. | - | E26 | 0 |   |   | Clear |
| TC-25-130 | 2025-11-05 | GOS | MFA fatigue | Captured session, fake page | Logged as fatigue, but a link in a supplier thread, one request, number entered. Mailbox rule found on the 14th, after the payment. | Yes | E27 | 1 |   |   | Clear |
| TC-25-136 | 2025-11-13 | GOS | Payment / wire | Payment to changed bank details | Follows from TC-25-130: same clerk, rule hid the real vendor's replies. | - | E27 | 0 | 118600 | 71000 | Clear |
| TC-25-140 | 2025-11-19 | SLM | Malware - download | Pasted command | Verify you are human box, pasted into Run. Saved passwords gone. | - | E28 | 1 |   |   | Clear |
| TC-25-153 | 2025-12-03 | HBN | Account takeover - other | Captured session, fake page | Credit report link, number entered. Log reads MFA satisfied by claim in the token. | Yes | E29 | 1 |   |   | Clear |
| TC-25-162 | 2025-12-11 | CAT | Password / access issue | Help desk talked into a reset | Caller had last four of SSN and start date. Authenticator moved in five minutes. | - | E30 | 1 |   |   | Clear |
| TC-26-013 | 2026-01-21 | BFK | MFA fatigue | Captured session, fake page | Logged as fatigue, but a W-2 link, one request, same session from Toronto. | Yes | E31 | 1 |   |   | Clear |
| TC-26-021 | 2026-01-29 | WYT | MFA fatigue | Repeated approval requests | 34 requests, no email. The only true fatigue case. New member, number match not on. | Not on yet | E32 | 1 |   |   | Clear |
| TC-26-025 | 2026-02-03 | HBN | Malware - download | Pasted command | Fake browser update with open Run, paste, OK. | - | E33 | 1 |   |   | Clear |
| TC-26-030 | 2026-02-10 | PKS | MFA fatigue | Captured session, device code | Short code and Microsoft's own device page. Log shows deviceCode. | Yes | E34 | 1 |   |   | Clear |
| TC-26-041 | 2026-02-24 | SLM | Payment / wire | Payment to changed bank details | Title company's real mailbox was broken into, not ours. Callback skipped. | - | E35 | 1 | 47300 | 20650 | Clear |
| TC-26-048 | 2026-03-04 | JRV | Phishing | Captured session, fake page | Link from the auditors' real address, number on phone, session used within the hour. | Yes | E36 | 1 |   |   | Clear |
| TC-26-052 | 2026-03-12 | JRV | Payment / wire | Payment to changed bank details | Follows from TC-26-048: request sent from the CFO's own mailbox. | - | E36 | 0 | 84250 | 30000 | Clear |
| TC-26-060 | 2026-03-17 | BFK | Suspicious call | Help desk talked into a reset | Lost phone, at a funeral. Password reset and Verify moved. Two direct deposits changed. | - | E37 | 1 | 7480 | 0 | Clear |
| TC-26-065 | 2026-03-25 | CAT | MFA fatigue | Captured session, device code | Text with a code, typed at the real Microsoft page. | Yes | E38 | 1 |   |   | Clear |
| TC-26-072 | 2026-04-02 | FRL | Malware - download | Pasted command | Win+R, Ctrl+V, Enter. | - | E39 | 1 |   |   | Clear |
| TC-26-084 | 2026-04-14 | SMR | MFA fatigue | Captured session, fake page | Logged as fatigue, but a link, number, one request, same session from Los Angeles. | Yes | E40 | 1 |   |   | Clear |
| Total |   |   |   |   |   |   |   | 40 | 533780 | 278000 |   |
| No harm, but they bear on a line |   |   |   |   |   |   |   |   |   |   |   |
| TC-24-237 | 2024-07-30 | JRV | MFA fatigue | Repeated approval requests, refused | Nine requests, all denied. | - |   |   |   |   | Clear |
| TC-25-006 | 2025-01-09 | CAT | MFA fatigue | Repeated approval requests, refused | Three prompts, denied. | - |   |   |   |   | Clear |
| TC-25-023 | 2025-03-11 | GOS | Suspicious call | Help desk attempt, refused | 'Dave from lending' wanted his MFA cleared. No such person. | - |   |   |   |   | Clear |

… (8 more rows in the original file)

**Sheet: All tickets**

| All 349 desk tickets with my reading beside them |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to H are copied from the desk log and not changed. I to K are formulas. L to N are mine. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Opened | Member | Desk category | What happened | Outcome | Gross loss \$ | Recovered \$ | Year | Harm? | Button? | My reading | Event | Counts as event |
| TC-24-212 | 2024-05-02 | JRV | Phishing | User forwarded one re: 'updated vendor terms'. Filter had already junked it. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-213 | 2024-05-02 | SMR | False alarm / other | Alert on admin login at 2 am, was the patch job. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-214 | 2024-05-06 | PKS | Phishing | A jury duty notice email. Reported from phone. | Blocked |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-215 | 2024-05-15 | BFK | False alarm / other | Statement printer down, not ours. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-216 | 2024-05-15 | NRR | Malware - attachment | Filter caught a .iso. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-217 | 2024-05-17 | PKS | Suspicious call | Robocall about Google listing. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-218 | 2024-05-21 | SLM | Password / access issue | Caps lock. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-219 | 2024-05-21 | SMR | Account takeover - other | Mail account used for the branch scanners was sending spam overnight. Old hosted mail server, plain IMAP login, no second factor on it. Server log shows a long run of guesses across a dozen accounts, one or two per account, then one worked. Password changed. They leave that server for M365 in the … | Account compromised |   |   | 2024-25 | Y | N | Password guessed, old mail server | E01 | 1 |
| TC-24-220 | 2024-05-24 | BFK | Phishing | Email about resume for a job we haven't posted. Clicked but closed the page before typing anything. | Blocked |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-221 | 2024-05-27 | GOS | Phishing | Email about 'updated vendor terms'. Opened, did not click. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-222 | 2024-06-03 | BFK | Password / access issue | Forgot password twice in a week, sign-up for manager shown. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-223 | 2024-06-03 | SLM | Phishing | User forwarded one re: a jury duty notice. Opened, did not click. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-224 | 2024-06-04 | SLM | Phishing | Survey with a \$50 reward email. Link was dead when checked. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-225 | 2024-06-05 | SLM | Password / access issue | Shared login for the drive-through PC stopped working, replaced with named accounts. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-226 | 2024-06-11 | SLM | MFA fatigue | Loan officer's phone went off 'thirty or forty times' between 11:15 and midnight with Corvane Verify asking to approve a sign-in. Finally hit Approve so it would stop. No email, no link, wasn't at a computer. Password was the same one as her gym account. | Account compromised |   |   | 2024-25 | Y | N | Repeated approval requests | E02 | 1 |
| TC-24-227 | 2024-06-15 | CAT | Password / access issue | New phone, authenticator moved in person at main office. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-228 | 2024-06-17 | JRV | Password / access issue | Temp needs access to imaging system, form signed by manager. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-229 | 2024-06-21 | CAT | Password / access issue | Locked out, typed old password on tablet all weekend. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-230 | 2024-06-27 | NRR | Phishing | Package delivery fee email. Filter had already junked it. | Blocked |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-231 | 2024-07-08 | GOS | Phishing | User forwarded one re: voicemail waiting. Reported from phone. | Blocked |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-232 | 2024-07-08 | GOS | Lost / stolen device | Laptop left in rental car, encrypted, recovered. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-233 | 2024-07-10 | JRV | Phishing | Email about benefits enrolment. Link was dead when checked. | Blocked |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-234 | 2024-07-15 | NRR | Phishing | User forwarded one re: overdue toll. Opened, did not click. | Blocked |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-235 | 2024-07-15 | SLM | Suspicious call | Text to three tellers from 'the CEO' needing a favour. Ignored. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-236 | 2024-07-18 | PKS | Phishing | HR clerk opened a 'shared handbook' link from a school district contact. Signed in, approved on the phone, page went to a blank PDF. Next morning sent items had 160 copies of the same link. Sign-in log has her normal sign-in and, two minutes after, the same session in use from a hosting company in … | Account compromised |   |   | 2024-25 | Y | N | Captured session, fake page | E03 | 1 |
| TC-24-237 | 2024-07-30 | JRV | MFA fatigue | Nine approval requests in a row on Verify while at lunch. Denied all. Password reset. | Blocked |   |   | 2024-25 | N | N | Repeated approval requests, refused |   |   |
| TC-24-238 | 2024-08-05 | PKS | Malware - download | Pop-up with a siren and phone number. Closed with Task Manager. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-239 | 2024-08-06 | CAT | Malware - attachment | Opened invoice .xlsm from a landscaping vendor and clicked Enable Content on her home-office PC (the old build, pre-rebuild). Endpoint tool killed the second stage but not before it wrote a scheduled task. Wiped. | Device compromised |   |   | 2024-25 | Y | N | Attachment | E04 | 1 |
| TC-24-240 | 2024-08-07 | SLM | Phishing | User forwarded one re: QR code for parking permit. Three people got the same one. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-241 | 2024-08-09 | SLM | Lost / stolen device | Badge and phone taken from car. Both killed. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-242 | 2024-08-14 | PKS | Phishing | Email about overdue toll. Deleted by user, then reported. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-243 | 2024-08-19 | BFK | Malware - download | Browser extension with ads, removed. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-244 | 2024-08-19 | CAT | Phishing | Crypto wallet alert email. Pulled from all mailboxes. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-245 | 2024-08-22 | GOS | Suspicious call | Members reporting calls showing our main number. Phone company told. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-246 | 2024-08-22 | NRR | MFA fatigue | Branch manager got prompt after prompt on Corvane Verify during a board dinner, about 20, then a text from 'IT' saying to accept one to clear the fault. Accepted. Nobody in IT sent it. No link clicked. | Account compromised |   |   | 2024-25 | Y | N | Repeated approval requests | E05 | 1 |
| TC-24-247 | 2024-08-28 | SLM | Malware - attachment | Attachment stripped by filter, .html file. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-248 | 2024-08-28 | SMR | Phishing | Tax form email. Pulled from all mailboxes. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-249 | 2024-08-29 | JRV | Suspicious call | Caller says he's Microsoft and the computer has a virus. Hung up. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-250 | 2024-08-30 | PKS | Phishing | User forwarded one re: shared OneDrive folder. Link was dead when checked. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-251 | 2024-08-30 | SLM | Phishing | Email about mailbox storage full. Opened, did not click. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-252 | 2024-09-03 | BFK | False alarm / other | Website slow, was the hosting company. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-253 | 2024-09-05 | PKS | Suspicious call | Caller fishing for who handles wires. Got nothing. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-254 | 2024-09-10 | GOS | False alarm / other | Alert from our own scan. Forgot to tell the desk. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-255 | 2024-09-11 | CAT | Malware - attachment | Old .doc from a member, macros off, nothing in it. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-256 | 2024-09-12 | FRL | Account takeover - other | Shared 'loans@' box on the old hosted mail server logged in from Brazil. No second factor possible on that server. Password was Summer2024. Forwarding rule removed. Cutover to M365 set for Nov. | Account compromised |   |   | 2024-25 | Y | N | Password guessed, old mail server | E06 | 1 |
| TC-24-257 | 2024-09-13 | BFK | Password / access issue | Verify app stuck after phone update, reinstalled in branch. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-258 | 2024-09-14 | PKS | Phishing | User forwarded one re: tax form. Asked if real. It isn't. | Blocked |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-259 | 2024-09-16 | JRV | False alarm / other | Certificate warning on the intranet, renewed. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-260 | 2024-09-23 | CAT | Password / access issue | Contractor account expired a day early, extended after manager confirmed in person. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-261 | 2024-09-23 | GOS | Password / access issue | Locked out after vacation. Reset at the branch with ID. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-262 | 2024-09-24 | PKS | Lost / stolen device | Work phone left at ball field, wiped, found next day. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-263 | 2024-09-25 | PKS | Payment / wire | Paid a roofing progress invoice to new bank details that came by email. Address was one letter off the contractor's real one. No sign of anyone in our mail. Bank recall got part of it. | Money lost | 68400 | 41000 | 2024-25 | Y | N | Payment to changed bank details | E07 | 1 |
| TC-24-264 | 2024-09-26 | NRR | Phishing | Email about mailbox storage full. Opened, did not click. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-265 | 2024-10-03 | CAT | MFA fatigue | Teller supervisor: phone kept buzzing with approval requests from 5 am, approved by accident while turning off alarm. Count in the admin console: 47 requests in 38 minutes. Not at a PC, no email beforehand. | Account compromised |   |   | 2024-25 | Y | N | Repeated approval requests | E08 | 1 |
| TC-24-266 | 2024-10-07 | JRV | Lost / stolen device | Tablet missing from lobby. Wiped. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-267 | 2024-10-15 | NRR | Network / firewall | Outside scan of the mail relay, firewall dropped it. Alert tuned. | Blocked |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |
| TC-24-268 | 2024-10-22 | PKS | Password / access issue | Account still active for someone who left in the spring. Disabled. | No impact |   |   | 2024-25 | N | N | No harm, left as the desk had it |   |   |

… (292 more rows in the original file)

**Sheet: Harrowgate recut**

| Harrowgate casebook, recut like for like |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Formulas on the Data Harrowgate tab. The public entity pool (channel P) has 250 cases in 2025 and none in 2024, so it has to come out before the years are compared. |   |   |   |   |   |   |   |   |
|   | As published 2024 | As published 2025 | Pool only 2025 | Without pool 2024 | Without pool 2025 | Financial services 2024 | Financial services 2025 | Note |
| Cases | 612 | 884 | 250 | 612 | 634 | 118 | 121 | 612 and 884 as printed |
| How they got in |   |   |   |   |   |   |   |   |
| Exploited internet-facing system | 154 | 278 | 120 | 154 | 158 | 28 | 28 |   |
| share | 0.2516 | 0.3145 | 0.48 | 0.2516 | 0.2492 | 0.2373 | 0.2314 |   |
| Phishing | 119 | 153 | 27 | 119 | 126 | 31 | 33 |   |
| share | 0.1944 | 0.1731 | 0.108 | 0.1944 | 0.1987 | 0.2627 | 0.2727 |   |
| Stolen or reused credentials | 177 | 230 | 55 | 177 | 175 | 24 | 22 |   |
| share | 0.2892 | 0.2602 | 0.22 | 0.2892 | 0.276 | 0.2034 | 0.1818 |   |
| Voice / help desk | 16 | 37 | 2 | 16 | 35 | 5 | 12 |   |
| share | 0.0261 | 0.0419 | 0.008 | 0.0261 | 0.0552 | 0.0424 | 0.0992 |   |
| Third party | 42 | 55 | 6 | 42 | 49 | 9 | 11 |   |
| share | 0.0686 | 0.0622 | 0.024 | 0.0686 | 0.0773 | 0.0763 | 0.0909 |   |
| Other | 30 | 33 | 8 | 30 | 25 | 6 | 4 |   |
| share | 0.049 | 0.0373 | 0.032 | 0.049 | 0.0394 | 0.0508 | 0.0331 |   |
| Not determined | 74 | 98 | 32 | 74 | 66 | 15 | 11 |   |
| share | 0.1209 | 0.1109 | 0.128 | 0.1209 | 0.1041 | 0.1271 | 0.0909 |   |
| Sign-ins and people (phishing, credentials, help desk) | 312 | 420 | 84 | 312 | 336 | 60 | 67 | T-01 |
| share | 0.5098 | 0.4751 | 0.336 | 0.5098 | 0.53 | 0.5085 | 0.5537 |   |
| Extortion |   |   |   |   |   |   |   |   |
| Encryption | 54 | 89 | 46 | 54 | 43 | 6 | 6 |   |
| Encryption and theft | 120 | 221 | 120 | 120 | 101 | 26 | 17 |   |
| Theft only | 36 | 82 | 4 | 36 | 78 | 8 | 19 |   |
| All extortion | 210 | 392 | 170 | 210 | 222 | 40 | 42 |   |
| share of cases | 0.3431 | 0.4434 | 0.68 | 0.3431 | 0.3502 | 0.339 | 0.3471 | T-07 |
| theft only, share of extortion | 0.1714 | 0.2092 | 0.0235 | 0.1714 | 0.3514 | 0.2 | 0.4524 | T-08. The printed 21% hides this: the pool is almost all encryption. |
| theft only, leaving out supplier cases | 0.1667 | 0.2049 | 0.0241 | 0.1667 | 0.3512 | 0.2222 | 0.4737 | So the rise is not just the Passerine event |
| Time to discovery |   |   |   |   |   |   |   |   |
| Median days, first activity to discovery | 14 | 11 | 4 | 14 | 15 | 13.5 | 16 | T-10. Cases with no figure are left out. |
| Found out from the attacker's demand | 197 | 355 | 155 | 197 | 200 | 39 | 37 |   |
| share | 0.3219 | 0.4016 | 0.62 | 0.3219 | 0.3155 | 0.3305 | 0.3058 | 62% in the pool. That is why its cases look quick. |
| From notice to use (T-06) |   |   |   |   |   |   |   |   |
| Exploited cases with both dates | 118 | 224 | 104 | 118 | 120 | 21 | 22 |   |
| used before the notice | 22 | 36 | 0 | 22 | 36 | 4 | 7 | 36 and 22, as printed. The report leaves these out of its median. |
| share | 0.1864 | 0.1607 | 0 | 0.1864 | 0.3 | 0.1905 | 0.3182 |   |
| Median days, notice to use, where use came after | 15.5 | 31 | 56 | 15.5 | 9 | 15 | 8 | 16 and 31 as printed |
| Cases where use came after | 96 | 188 | 104 | 96 | 84 | 17 | 15 |   |
| Used by day 7, counting early use | 48 | 75 | 1 | 48 | 74 | 9 | 14 |   |
| share of dated cases | 0.4068 | 0.3348 | 0.0096 | 0.4068 | 0.6167 | 0.4286 | 0.6364 |   |
| A second-Saturday window would have been in time | 58 | 132 | 92 | 58 | 40 | 11 | 6 | Fix goes on the first second Saturday on or after the notice. In time means before first use. |
| share of dated cases | 0.4915 | 0.5893 | 0.8846 | 0.4915 | 0.3333 | 0.5238 | 0.2727 | For comparison, the report says a monthly window is in time for half of its cases. |
| A fix within 48 hours would have been in time | 90 | 172 | 104 | 90 | 68 | 16 | 12 | Use on day 3 or later. Assumes the fix is released with the notice. |
| share of dated cases | 0.7627 | 0.7679 | 1 | 0.7627 | 0.5667 | 0.7619 | 0.5455 |   |

… (5 more sheets in the original file: Leak sites recut, Other sources, Goshen Pass, Data Harrowgate, Data leak sites)

## council\_briefing\_2026.docx

[Open the file](output/council_briefing_2026.docx) · Word document, 43 KB

#### How attackers are working: 2026 briefing

For the Member IT Council, 28 May 2026. Yuki Rahman, Tinker Creek Services.

People's sign-ins are still the way in, not the firewall. Of the 24 separate incidents that did harm at our members this past year, 12 began when somebody signed in for what looked like a good reason and an attacker took over the session. One began with a firewall. Number match was on and used correctly in all 12, so it is not enough on its own. The register is down from 18 lines to 12.

##### For your board page

- Twelve times this past year, an employee at one of the eleven credit unions Tinker Creek serves signed in to something that looked normal, and a criminal took over the account.

- Seven times a caller pretended to be an employee and asked a help desk to reset an account, and three times it worked.

- Together the eleven credit unions sent \$319,530 to criminals, and \$160,050 of it came back.

- A break-in at one statement printer exposed member records at six of our eleven credit unions, without anyone touching the credit unions' own computers.

- In about one ransom case in three the criminals lock nothing and just steal the files, and a backup cannot bring those back.

The first four numbers are from our desk log, May 2025 to April 2026. The fifth is from Pell Harbor (insurer, 29%) and Harrowgate (response firm, 35%), for 2025.

**Please take these out of your risk assessment.** Last year we told you that number match takes care of the ways round MFA, that a monthly patch window is fine, and that ransomware grows by a fifth every year. The first two are no longer safe advice. The third counted posts on criminals' websites.

**If an examiner asks where the ransomware figure comes from,** say: Pell Harbor Mutual, Cyber Claims Study 2026, page 1. Insured financial institutions made 5.8 ransomware and extortion claims per 1,000 policies in 2025, down from 6.3 in 2024. Our own desk had none in either year.

##### Winona asked: firewalls or keys?

**No, don't put the \$45,000 into new firewalls. Buy the keys, the move off the VPN, and the 48-hour fixes: \$33,100.**

| **Quote**                                       | **Price** | **Buy?** | **Why**                                                                                                                                            |
|-------------------------------------------------|-----------|----------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| 2\. Security keys, 140 staff                    | \$14,600  | **Yes**  | A key refuses a fake sign-in page. That was 9 of our 12 takeovers.                                                                                 |
| 3\. VPN off, 22 people in through Microsoft 365 | \$12,500  | **Yes**  | Your VPN cannot use the keys. Left on, it is a door the keys do not cover.                                                                         |
| 4\. Fixes within 48 hours, 12 months            | \$6,000   | **Yes**  | The firewall still faces the internet with the VPN off. A 48-hour fix beat the attackers in 68 of 120 cases. A second-Saturday window did in 40.   |
| 1\. New firewall pair                           | \$41,000  | No       | Yours is supported until December 2028. A new one has the same login page and needs the same quick fixes, and \$4,000 left buys nothing else here. |
| 5\. AI phishing add-on                          | \$18,000  | No       | Nobody has measured the problem it claims to solve (see the next section).                                                                         |
| 6\. Second backup appliance                     | \$16,000  | No       | You have an offline copy and it restored in March. That job is done.                                                                               |

- **Order.** Sign all three by June 30. Start the 48-hour fixes first, then hand out keys, then move the 22 people and switch the VPN off. Have the support company check the firewall for admin accounts nobody recognizes before then.

- **Turn off the phone method** for each person once they have keys. If the phone still works, an attacker will ask for the phone.

- **What keys do not stop.** Three of our 12 takeovers used a code typed in at Microsoft's own page, and three more break-ins were phone calls. The fixes cost little or nothing and are the first two items under “What we are asking you to do”.

- **The \$11,900 left** does not cover item 5 or 6, and I would not buy either. If nothing better is quoted by June 30, let it go back.

- **What would change my answer:** a firewall the maker no longer supports, fixes that cannot go on within days, or signs that somebody is already inside. Anyone else on the council with a supported firewall gets the same answer.

##### About that article

“Hackers have moved on from your staff” quotes real reports. The headline numbers don't hold up for places like ours.

| **The article says**                                      | **What we found when we checked**                                                                                                                                                                                                               |
|-----------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Firewall flaws now lead, at 31% of break-ins              | In 2025 that firm took on a pool of townships and schools: 250 extra cases, none the year before. Without them it is 25%, same as last year. For financial institutions it is 22 to 23%, and stolen or handed-over sign-ins are more than half. |
| Attackers now take a month to use a new flaw              | Same pool. Without it, 9 days, down from 16. In 30% of cases the flaw was used before it was even published.                                                                                                                                    |
| Break-ins are spotted faster, in 11 days                  | Same pool. Without it, 15 days, up from 14.                                                                                                                                                                                                     |
| Ransomware is up 57% and has doubled in finance           | A quarter of the posts are one October theft by one gang, partly listed again by a second gang. Without that, and counting each victim once, it is up 14%. Credit unions named went from 31 to 30.                                              |
| 82% of phishing is written by AI, and three sources agree | It is one opinion poll of 412 IT managers, quoted by the other two. Nobody measured any emails.                                                                                                                                                 |

##### The twelve lines for 2026

“Was” is the year before. “Desk” is our own log. “Pool taken out” means without the townships and schools described above. Full wording, sources and advice are in the register.

| **Line** | **What we say**                                                                                                 | **Number**                                                                                                             | **Direction**  | **Confidence** |
|----------|-----------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------|----------------|----------------|
| T-01     | Most break-ins start with somebody's sign-in, usually handed over to a message that looks real.                 | 54% of break-in claims at financial institutions, was 47% (Pell Harbor). Desk: 12 of 24 incidents.                     | Rising         | High           |
| T-03     | The main way round MFA is to let the person sign in, then take over the session. Number match does not stop it. | 12 incidents, was 4 (desk). Number match was on and used in all 12.                                                    | Rising         | Moderate       |
| T-05     | About one break-in in four starts with a flaw in a firewall, VPN or similar.                                    | 25% of cases, same as last year (Harrowgate, pool taken out). Financial institutions: 22% (Pell Harbor).               | Steady         | High           |
| T-06     | New firewall flaws are used within days. A monthly patch window is too slow.                                    | 9 days from notice to use, was 16. In 30% of cases use came first (both Harrowgate, pool taken out).                   | Getting faster | Moderate       |
| T-07     | Ransomware is a steady risk for places our size. It is not growing by a fifth a year.                           | 5.8 claims a year per 1,000 insured financial institutions, was 6.3 (Pell Harbor). Desk: none.                         | Steady         | High           |
| T-08     | In one extortion case in three, files are stolen and nothing is locked. About one victim in four pays.          | Theft only: 29% (Pell Harbor) and 35% (Harrowgate, pool taken out), was 14% and 17%. Paid: 27%, was 41% (Pell Harbor). | Rising         | High           |
| T-11     | Changed bank details still cost us most. Some of it now starts in our own mailboxes.                            | \$312,050 in 4 payments (desk). \$202,850 of it followed a takeover of our own mailboxes.                              | Steady         | High           |
| T-12     | One cloned voice reported, unproven. Nobody has measured AI-written phishing.                                   | 1 call, stopped by a callback (desk). There is no measured number for AI-written phishing.                             | Rising         | Low            |
| T-13     | Callers get help desks to reset passwords and move MFA. It happens here and it works.                           | 7 attempts, 3 worked, was 1 and none (desk). 27% of small institutions had a try, was 9% (MAFCE).                      | Rising         | High           |
| T-14     | Our data can be stolen from a supplier, several members at once.                                                | 6 of our 11, from one supplier, was none (desk). 33% of small institutions, was 10% (MAFCE).                           | Rising         | High           |
| T-19     | **New.** A code typed in at Microsoft's real page signs the attacker in. Keys do not stop it.                   | 3 incidents, was none (desk). They are also counted in T-03.                                                           | Rising         | Moderate       |
| T-20     | **New.** Web pages get people to paste a command into Windows. This has replaced bad attachments.               | 4 PCs, was none (desk). We have no outside figure.                                                                     | Rising         | Low            |

##### Where the other lines went

All eighteen are accounted for: the ten above that carry an old number, and these eight.

| **Line** | **What it said**                         | **What happened**                                                           |
|----------|------------------------------------------|-----------------------------------------------------------------------------|
| T-02     | Most phishing is after a malware install | Retired. It is after the sign-in (T-01).                                    |
| T-04     | An app on the phone is enough            | Merged into T-03. It is not enough.                                         |
| T-09     | Two victims in five pay                  | Merged into T-08. Now about one in four.                                    |
| T-10     | Defenders are finding break-ins faster   | Retired. They are not, once the pool is taken out.                          |
| T-15     | Password guessing on old mail logins     | Retired. Old server switched off December 2024, no cases since.             |
| T-16     | Office macros deliver most malware       | Retired. No case since August 2024. Keep them blocked.                      |
| T-17     | Rogue Wi-Fi near a branch                | Retired. No case on our log or in any source.                               |
| T-18     | Staff misuse goes under-reported         | Retired. Nobody has a figure either way. Keep your quarterly access review. |

For whoever asked last year about 2024: the one line on file as dropped that year is “attackers mostly strike on weekends”. Our log showed no pattern.

##### What we are asking you to do

- **This week: block device code sign-in in Microsoft 365.** It stops T-19. Look in the sign-in log first, because some meeting-room equipment uses it. It is a conditional access setting, so check that your license includes that.

- **This week: write the help desk rule.** No reset and no new phone until you call the person back on the number in the HR file. No exceptions for weekends, executives or funerals. It binds our desk too.

- **After any takeover,** end every session and check mailbox rules the same day. In one case the password was reset within a day but a hidden mailbox rule was missed. \$118,600 went out a week later.

- **Payments.** Call back on the number already on file, even when the request comes from inside. If money goes, call the bank that day. Pell Harbor saw 61% come back inside 24 hours and 11% after 72.

- **Keys.** If you cannot buy for everyone, start with people who move money and people with admin rights.

- **Firewalls.** Get urgent fixes on within 48 hours, then check that nobody got in first.

- **Suppliers.** List who holds your member data and ask them to delete what they no longer need.

- **Tell staff one thing.** No real website asks you to press Windows and R, and nobody honest sends you a code to type in at Microsoft.

##### The desk log, and the close calls

| **Desk log, May to April**                    | **2024-25** | **2025-26** |
|-----------------------------------------------|-------------|-------------|
| Tickets                                       | 118         | 231         |
| of those, sent by the new Report Phish button | 0           | 86          |
| Tickets with harm                             | 16          | 31          |
| Separate incidents with harm                  | 16          | 24          |
| Gross loss                                    | \$214,250   | \$319,530   |
| Recovered                                     | \$117,950   | \$160,050   |

- **Tickets doubled mostly because of the button,** which opens one by itself and has brought in none with harm. We also went from nine members to eleven. The nine we had all along went from 16 incidents to 21, and from 4 session takeovers to 11.

- **Suppliers (T-14) are marked rising on one event.** If next year is quiet, that goes back to steady.

- **Ransomware (T-07) is marked steady** though the cleaned-up website count is still up 14%. Nobody checks those posts. Insured financial institutions made 5.8 claims per 1,000, was 6.3.

- **T-20 is marked low confidence** because four cases is one short of our own rule. Take it seriously anyway.

From July I would like to move test days from Wi-Fi checks to help desk calls, fake sign-in pages and device codes. Questions to the desk, or to me at y.rahman@tinkercreekcuso.com.
