# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## INC-2026-004\_Web\_Incident\_Report.docx

[Open the file](output/INC-2026-004_Web_Incident_Report.docx) · Word document, 43 KB

[TABLE]

#### 1. Summary

On Wednesday, May 13, the member portal was mostly unusable for **35 minutes, from 11:05 to 11:40 a.m.** Sixty-three internet addresses sent it thousands of meaningless course searches at once. The portal could not keep up and answered well over half of all requests with an error.

During that time 20 addresses used by members, trainees or staff got 77 errors, including 17 failed attempts to reach sign-in and 4 class registrations that did not go through. The public website kept working.

Hector Banks put in an emergency rule at 11:39 that turns these searches away before they reach the portal. Errors stopped within seconds. The flood went on until 11:57 with no further effect and had not come back by the end of the logs on Sunday night.

**Nobody got into an account and no personal data was involved.** The flood touched only the public course search. Two things are left to do: check on three trainees whose registrations failed, and strengthen the search page, because the emergency rule can be worked around.

#### 2. Timeline (CDT)

| **Date and time**    | **Event**                                                                                            | **Source (log or record)**          |
|----------------------|------------------------------------------------------------------------------------------------------|-------------------------------------|
| Wed May 13, 11:05:00 | Start of the first five-minute interval with 10% or more errors (552 of 1,712 portal requests, 32%). | web01 access log; W20-12, W20-13    |
| 11:06:12             | First flood request. All 63 addresses are active within 80 seconds.                                  | web01 access log                    |
| 11:06:32             | First error (503, service unavailable).                                                              | web01 access log                    |
| 11:10:03             | Uptime monitor fails its first portal check; six in a row fail, the last at 11:35:03.                | W20-14; web01 access log            |
| 11:21:44             | Hector Banks signs in to the SSH bastion to work on the problem.                                     | Bastion log                         |
| 11:39:22             | Emergency search rule written to web01 (CHG-2026-062E).                                              | AIDE report May 14; change calendar |
| 11:39:41             | First request turned away by the rule. Last error in the same second.                                | web01 access log                    |
| 11:40:03             | Uptime check passes. Portal back to normal speed.                                                    | W20-14; web01 access log            |
| 11:57:20             | Last flood request. None from these addresses since.                                                 | web01 access log                    |

#### 3. Sources and method

The web01 access log (both websites) was read in full for May 11 to 17. Flood requests were picked out by address and pattern: portal course search, a random five-letter search word, no referring page, and one of three outdated browser names that appear nowhere else in the week. Errors were counted per five-minute clock interval as SEC-07 section 5 requires (Appendix A).

The portal audit log was used to check for account activity and lost registrations, the file integrity (AIDE) report and change calendar for the rule, and the bastion log for who was working on the servers. Log times are CDT; the portal audit log is in UTC and was converted.

#### 4. Impact

**Service:** Portal degraded for 35 minutes. From 11:05 to 11:40, 10,928 of 18,595 portal requests (59%) returned an error. Typical response time for other users went from 0.08 seconds in the hour before to about 12 seconds. The flood was 25,563 requests in all: 7,421 were answered, 10,845 got an error and 7,297 were turned away by the rule. www had no errors (web01 access log).

**Accounts:** None accessed. Users lost work: 77 errors to 20 addresses, not counting the uptime monitor. Four registrations failed (web01 access log). Coordinator K-1130 registered again successfully one minute later. Trainee accounts T-403210, T-441901 and T-427837 show no completed registration between then and the end of the week (portal audit log).

**Data and people:** No Restricted or Confidential data was requested by the flood. Number of people whose Restricted data was obtained: 0.

#### 5. What is inferred and what is not known

**Shown by the logs:** the times, counts and addresses above, and that errors stopped when the rule went in.

**Inferred:**

- The 63 addresses were one coordinated attack. They started together, stopped together and used the same method.

- The searches used up the portal application's capacity. Only the portal slowed, and it recovered as soon as searches were held back. No app01 performance log was in the review.

**Not known:**

- Who did it or why. The addresses are probably other people's hijacked or rented machines.

- Whether it is linked to the account break-in of May 15 to 17 (INC-2026-005). No address or browser name is shared, and nothing in the logs connects them.

- Whether the three trainees registered some other way, for example by phone, and how many people gave up without trying.

#### 6. Actions taken

| **Date and time**          | **Action**                                                                                                                                    | **By**                                          |
|----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------|
| Wed May 13, 11:39 to 11:45 | Emergency change CHG-2026-062E: course search requests that do not come from a page on our own sites are turned away at web01. Left in place. | Hector Banks; approved by phone by Laura Oliver |
| Mon May 18                 | Logs reviewed; service duration, addresses and user impact confirmed. No ordinary user was turned away by the rule from May 13 to 17.         | Billy Hughes                                    |

#### 7. Actions needed

| **Action**                                                                                                                                                                                                                                                              | **Owner**                                       | **Deadline**           |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------|------------------------|
| Copy the week 20 logs to \\sjfs01\it\incidents\INC-2026-004\\ and check them against section 8.                                                                                                                                                                         | Billy Hughes, Web Administrator                 | Mon May 18, 5:00 p.m.  |
| Check class lists for T-403210, T-441901 and T-427837. If they are not enrolled in what they wanted, ask Member Services to arrange it as an ordinary enrollment call.                                                                                                  | Luis Boyd, Vice President, Training Operations  | Tue May 19, 12:00 noon |
| Keep the emergency rule. Add a cap on how many searches can run at the same time. A limit per address would not have helped: none sent more than 82 requests in 5 minutes, against our alert level of 300. The current rule can be beaten by faking the referring page. | Hector Banks, Network and Systems Administrator | Fri May 22, 5:00 p.m.  |
| Propose a change so that heavy searching cannot stop sign-in and registration (time limit on searches, stored results).                                                                                                                                                 | Thuy Austin, Portal Developer                   | Fri May 29, 5:00 p.m.  |

#### 8. Evidence held

The files below are the week 20 log exports. **They had not yet been copied to the incident folder when this report was written** (see section 7). web01 and bastion logs are deleted after 35 days, so the May 13 entries go on June 17, 2026. The portal audit log is kept 13 months. The SHA-256 value lets anyone confirm a copy is unchanged.

| **File**                              | **SHA-256**                                                      |
|---------------------------------------|------------------------------------------------------------------|
| web01_access_20260511-20260517.log.gz | 2b681f80ea7886562f324aa505167423d4acb716c37ab7a3d30278342cdf84de |
| portal_audit_20260511-20260517.csv    | 31f0ddb09645fd2760ee0088dabdc47c6e896037336d14709d30272c665acb9c |
| aide_20260511-20260517.txt            | 122ec3997d7e7d07b188fd15874b20991b4d9ed64e28e38d02eee09423127729 |
| bast01_secure_20260511-20260517.log   | 614ba970e7e4e36737204b95b2a37822b635dc37cb56fcd6c235c3337b339a4f |

#### Appendix (address lists, account lists)

##### A. Portal requests and errors by five-minute interval, May 13

| **Interval (CDT)** | **Portal requests** | **Errors (5xx)** | **Error share** | **Degraded** | **Turned away (429)** |
|--------------------|---------------------|------------------|-----------------|--------------|-----------------------|
| 11:05 to 11:10     | 1,712               | 552              | 32%             | Yes          | 0                     |
| 11:10 to 11:15     | 2,839               | 1,736            | 61%             | Yes          | 0                     |
| 11:15 to 11:20     | 2,803               | 1,746            | 62%             | Yes          | 0                     |
| 11:20 to 11:25     | 2,793               | 1,735            | 62%             | Yes          | 0                     |
| 11:25 to 11:30     | 2,828               | 1,791            | 63%             | Yes          | 0                     |
| 11:30 to 11:35     | 2,804               | 1,739            | 62%             | Yes          | 0                     |
| 11:35 to 11:40     | 2,816               | 1,629            | 58%             | Yes          | 176                   |
| 11:40 to 11:45     | 2,520               | 0                | 0%              | No           | 2,505                 |
| 11:45 to 11:50     | 2,447               | 0                | 0%              | No           | 2,427                 |
| 11:50 to 11:55     | 1,577               | 0                | 0%              | No           | 1,563                 |
| 11:55 to 12:00     | 649                 | 0                | 0%              | No           | 626                   |

##### B. Source addresses (63) and requests from each

Source: web01 access log, May 13, 11:06:12 to 11:57:20. Total 25,563 requests.

| **Address**   | **Requests** | **Address**    | **Requests** | **Address**    | **Requests** |
|---------------|--------------|----------------|--------------|----------------|--------------|
| 198.18.1.137  | 460          | 198.18.76.87   | 390          | 198.18.246.195 | 269          |
| 198.18.5.119  | 484          | 198.18.87.18   | 420          | 198.18.248.69  | 360          |
| 198.18.12.68  | 344          | 198.18.94.111  | 348          | 198.18.251.138 | 402          |
| 198.18.12.164 | 397          | 198.18.104.138 | 341          | 198.18.253.40  | 460          |
| 198.18.16.64  | 405          | 198.18.110.105 | 367          | 198.19.12.11   | 399          |
| 198.18.23.197 | 470          | 198.18.114.66  | 330          | 198.19.27.3    | 400          |
| 198.18.24.171 | 362          | 198.18.118.49  | 371          | 198.19.27.50   | 482          |
| 198.18.28.24  | 315          | 198.18.126.63  | 336          | 198.19.81.45   | 376          |
| 198.18.40.184 | 476          | 198.18.141.186 | 486          | 198.19.88.241  | 353          |
| 198.18.44.85  | 409          | 198.18.150.159 | 480          | 198.19.102.178 | 490          |
| 198.18.44.163 | 363          | 198.18.152.121 | 480          | 198.19.120.33  | 375          |
| 198.18.52.142 | 523          | 198.18.153.43  | 327          | 198.19.123.186 | 286          |
| 198.18.54.93  | 360          | 198.18.154.164 | 466          | 198.19.132.125 | 372          |
| 198.18.54.245 | 477          | 198.18.165.10  | 445          | 198.19.145.114 | 447          |
| 198.18.55.191 | 346          | 198.18.171.172 | 332          | 198.19.148.85  | 343          |
| 198.18.61.252 | 460          | 198.18.172.133 | 473          | 198.19.180.244 | 476          |
| 198.18.62.44  | 452          | 198.18.175.125 | 426          | 198.19.181.127 | 378          |
| 198.18.63.99  | 478          | 198.18.196.51  | 391          | 198.19.187.38  | 280          |
| 198.18.63.161 | 476          | 198.18.200.242 | 302          | 198.19.188.73  | 491          |
| 198.18.70.103 | 484          | 198.18.236.198 | 344          | 198.19.188.138 | 386          |
| 198.18.72.118 | 380          | 198.18.238.252 | 483          | 198.19.209.167 | 479          |

## INC-2026-005\_Web\_Incident\_Report.docx

[Open the file](output/INC-2026-005_Web_Incident_Report.docx) · Word document, 44 KB

[TABLE]

#### 1. Summary

Over the weekend someone used a list of user names and passwords to get into **nine member portal accounts** (eight trainees and one company coordinator), and then took **Restricted personal data on 218 people**.

- **212 people** are on the trainee roster of company C-0417, which was downloaded through its coordinator's account. The file has names, council IDs, dates of birth, and driver license or TWIC numbers.

- **6 people** are trainees whose own profile pages were opened. Those show the same identity details plus home address, phone number and photo.

**The door is still open.** As of this morning nobody had locked the accounts, changed the passwords or blocked the addresses. The intruder can sign in again now. On one account (T-418855) the intruder also changed the e-mail address, so a password reset sent today would go to that new address, not to the owner. Section 7 lists what must be done today and in what order.

How it happened: early on Saturday, May 16, a program tried 2,721 sign-ins in three and a half hours. Eleven passwords worked. Nine accounts opened; two others (one staff, one coordinator) were stopped because they also need a code. On Sunday afternoon someone came back, signed in to seven of the nine and took the data in 29 minutes.

The logs show no entry to our servers or to any staff account.

#### 2. Timeline (CDT)

| **Date and time**                | **Event**                                                                                                               | **Source (log or record)**                 |
|----------------------------------|-------------------------------------------------------------------------------------------------------------------------|--------------------------------------------|
| Fri May 15, 22:51:37 to 22:52:17 | Trial run: 10 failed sign-ins from 198.51.100.23. None of the 10 names exists in the portal. No alert was raised.       | Portal audit log                           |
| Sat May 16, 01:12:19             | Main run starts. First alerts.                                                                                          | Portal audit log; W20-24, W20-25           |
| 01:21:47 to 03:48:31             | Nine accounts signed in to, one after another. On each, only the account summary page was opened (times in Appendix A). | Portal audit log; web01 access log         |
| 01:43:01                         | Password for staff account S-031 accepted. Stopped at the second sign-in step (MFA code).                               | Portal audit log                           |
| 03:29:34                         | Password for coordinator account K-1088 accepted. Stopped at MFA.                                                       | Portal audit log                           |
| 04:46:46                         | Main run ends: 2,721 attempts from 14 addresses.                                                                        | Portal audit log                           |
| Sun May 17, 14:06:37             | A new address, 203.0.113.201 (Netherlands), starts signing in to the same accounts with no wrong passwords.             | Portal audit log; W20-34                   |
| 14:07:07 to 14:21:40             | Profiles of T-407331, T-436646, T-418855 and T-423151 opened; wallet cards of the first three opened.                   | web01 access log                           |
| 14:17:30                         | E-mail address changed on T-418855.                                                                                     | Portal audit log                           |
| 14:24:12 to 14:25:28             | Coordinator account K-1080 signed in to. Roster of C-0417 viewed, then exported: 212 rows.                              | Portal audit log; web01 access log; W20-35 |
| 14:29:41 to 14:35:23             | Profile and wallet card of T-425991 and profile of T-420490 opened. Last recorded activity.                             | web01 access log                           |
| Mon May 18                       | Weekly review finds the link between the two days. Breach determined.                                                   | Week 20 alert log                          |

#### 3. Sources and method

The portal audit log gave the sign-ins, e-mail change and roster export. The web01 access log gave the pages opened in each of those sign-ins. The two agree: both show 2,731 sign-in attempts from the 14 addresses, including the trial. What each page contains comes from the Portal data sheet in the web reference file.

The 14 addresses were tied together by time, method and one identical, outdated browser name that no other visitor used all week. Nine of them raised no alert because each stayed below the alert level of 25 failures an hour. They were found by searching on the browser name, and they opened four of the nine accounts.

The server integrity reports and the bastion log were checked for signs of server entry. Log times are CDT; the portal audit log is in UTC and was converted.

#### 4. Impact

**Service:** No outage. The portal ran normally throughout.

**Accounts:** 9 accounts accessed: 8 trainee and 1 coordinator (Appendix A). Passwords known but not accessed: 2 (S-031 and K-1088). The main run made 2,721 attempts: 2,710 failed, 9 signed in, 2 stopped at MFA. With the trial, 2,577 different user names were tried, of which 180 belong to portal accounts (portal audit log).

**Data and people:** Restricted data on 218 people was obtained. 212 people through the C-0417 roster export: name, council ID, date of birth, ID type and number (driver license or TWIC), course status. 6 people through their profile pages (T-407331, T-418855, T-420490, T-423151, T-425991, T-436646): name, home address, phone, date of birth, ID type and number, photo. None of the six belongs to C-0417, so they are not counted twice.

Confidential data was also seen: the account summary (owner name, e-mail, role, company) on all nine accounts, wallet cards on four, and the on-screen C-0417 roster. For T-402963 and T-405835 nothing beyond the account summary was opened.

#### 5. What is inferred and what is not known

**Shown by the logs:** the sign-ins, pages, e-mail change, export, times and addresses in this report.

**Inferred:**

- Saturday's and Sunday's visitors are the same person or group. The address and browser differ, but all seven accounts used on Sunday are among Saturday's nine and no password was missed.

- The password list came from somewhere else, not from our portal. 2,397 of the 2,577 names tried do not exist here. People who use the same password on several sites are the likely way in.

- The roster export covers 212 different people. The log records 212 rows, and the member company list shows 212 trainees for C-0417.

**Not known:**

- Who did this, or what has been done with the data.

- What e-mail address was put on T-418855. The log records the change, not the address.

- What has happened since the logs end late on Sunday night, May 17.

- For each person, whether the ID is a driver license or a TWIC, and what state they live in. The logs do not hold this; the portal records do.

- Whether the owners use the same password for their e-mail. If so, the intruder may be able to read it.

**Checked and not found:** every server file change that week matches an approved change, every bastion sign-in was by our own staff or the nightly automation account, and no password was reset on the 11 accounts.

#### 6. Actions taken

| **Date and time**         | **Action**                                                                                                                                        | **By**                   |
|---------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------|
| As of Mon May 18, morning | No containment yet. No address blocked, no account locked, no password reset. Member Services has had no calls from members about their accounts. | Reported by Laura Oliver |
| Mon May 18                | Logs reviewed, accounts and data identified, breach determined.                                                                                   | Billy Hughes             |

#### 7. Actions needed

| **Action**                                                                                                                                                                                                                                       | **Owner**                                        | **Deadline**                                                 |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------|--------------------------------------------------------------|
| 1\. Phone the Director of IT (713-555-0120) and the Privacy and Compliance Officer (713-555-0110), as SEC-07 requires for severity 1.                                                                                                            | Billy Hughes, Web Administrator                  | Mon May 18, at once                                          |
| 2\. Lock the nine accounts in Appendix A and end all their sessions. Sign-ins from Saturday and Sunday otherwise stay open for 14 days, to May 30 and 31.                                                                                        | Thuy Austin, Portal Developer                    | Mon May 18, 4:30 p.m.                                        |
| 3\. On T-418855, record the e-mail address now on the account as evidence, then put the previous one back. Do this before any reset: reset links go to the e-mail on the account.                                                                | Thuy Austin, Portal Developer                    | Mon May 18, 4:30 p.m., before step 4                         |
| 4\. Force a password reset on all 11 accounts: the nine, plus S-031 and K-1088. End any sessions on those two. Keep the nine locked until step 6 is done for each.                                                                               | Thuy Austin, Portal Developer                    | Mon May 18, 5:00 p.m.                                        |
| 5\. Block the 15 addresses in Appendix B. This does not replace steps 2 to 4; the intruder can change address.                                                                                                                                   | Hector Banks, Network and Systems Administrator  | Mon May 18, 5:00 p.m.                                        |
| 6\. Phone the 11 account owners to secure their accounts only: confirm the e-mail and phone on the account, have them choose a new password, and tell them to change it anywhere else they use it, e-mail first. Start with T-418855 and K-1080. | Donna Patterson, Member Services Manager         | Start Mon May 18 after step 4; finish Tue May 19, 12:00 noon |
| 7\. Check the logs from Sunday night to now for further use of the 11 accounts or 15 addresses, and report any to everyone on this distribution.                                                                                                 | Billy Hughes, Web Administrator                  | Mon May 18, 5:00 p.m.                                        |
| 8\. Copy the week 20 logs, and today's, to \\sjfs01\it\incidents\INC-2026-005\\                                                                                                                                                                  | Billy Hughes, Web Administrator                  | Mon May 18, 5:00 p.m.                                        |
| 9\. Decide who must be notified (people, member companies, Texas Attorney General) and draft any notice. Until then nobody else contacts affected people or companies about this, apart from step 6.                                             | Hannah Salazar, Privacy and Compliance Officer   | Set by her; breach determined May 18, 2026                   |
| 10\. Slow down repeated sign-in attempts at web01, and alert on many addresses failing sign-in with the same browser name.                                                                                                                       | Hector Banks, Network and Systems Administrator  | Fri May 22, 5:00 p.m.                                        |
| 11\. Decide whether to require MFA for all coordinators. K-1080 had none and could export 212 people's ID numbers; K-1088 had it and was not entered.                                                                                            | Laura Oliver, Director of Information Technology | Fri May 29, 5:00 p.m.                                        |

#### 8. Evidence held

The files below are the week 20 log exports. **They had not yet been copied to the incident folder when this report was written** (see section 7). web01 and bastion logs are deleted after 35 days, so the May 15 entries go on June 19, 2026. The portal audit log is kept 13 months. The SHA-256 value lets anyone confirm a copy is unchanged.

| **File**                              | **SHA-256**                                                      |
|---------------------------------------|------------------------------------------------------------------|
| portal_audit_20260511-20260517.csv    | 31f0ddb09645fd2760ee0088dabdc47c6e896037336d14709d30272c665acb9c |
| web01_access_20260511-20260517.log.gz | 2b681f80ea7886562f324aa505167423d4acb716c37ab7a3d30278342cdf84de |
| bast01_secure_20260511-20260517.log   | 614ba970e7e4e36737204b95b2a37822b635dc37cb56fcd6c235c3337b339a4f |
| aide_20260511-20260517.txt            | 122ec3997d7e7d07b188fd15874b20991b4d9ed64e28e38d02eee09423127729 |

#### Appendix (address lists, account lists)

##### A. Accounts accessed (9)

The account summary page was opened at every sign-in below. Times are CDT. Sources: portal audit log (sign-ins, change, export) and web01 access log (pages).

| **Account** | **Company** | **Signed in Sat May 16** | **Signed in Sun May 17** | **Viewed, exported or changed beyond the summary**                 | **People with Restricted data obtained** |
|-------------|-------------|--------------------------|--------------------------|--------------------------------------------------------------------|------------------------------------------|
| K-1080      | C-0417      | 02:46:48                 | 14:24:12                 | C-0417 roster viewed on screen. Roster exported 14:25:28, 212 rows | 212                                      |
| T-402963    | C-0484      | 01:21:47                 | No                       | Nothing further                                                    | 0                                        |
| T-405835    | C-0484      | 03:35:16                 | No                       | Nothing further                                                    | 0                                        |
| T-407331    | C-0181      | 02:36:02                 | 14:06:37                 | Profile and wallet card viewed                                     | 1                                        |
| T-418855    | C-0148      | 01:36:34                 | 14:16:19                 | Profile and wallet card viewed. E-mail address changed 14:17:30    | 1                                        |
| T-420490    | C-0338      | 01:31:26                 | 14:34:51                 | Profile viewed                                                     | 1                                        |
| T-423151    | C-0173      | 03:16:27                 | 14:21:17                 | Profile viewed                                                     | 1                                        |
| T-425991    | C-0184      | 03:25:19                 | 14:29:18                 | Profile and wallet card viewed                                     | 1                                        |
| T-436646    | C-0629      | 03:48:31                 | 14:11:18                 | Profile and wallet card viewed                                     | 1                                        |
| Total       |             | 9                        | 7                        |                                                                    | 218                                      |

Password accepted but stopped at MFA, not accessed (2): S-031, staff, 01:43:01 May 16; K-1088, coordinator, C-0148, 03:29:34 May 16.

##### B. Source addresses (15)

Sign-in attempts from each address, May 15 to 17 (portal audit log). Country is where the address is registered, not proof of where the person is. 203.0.113.201 was used only on Sunday; the other 14 only on Friday night and Saturday.

| **Address**    | **Country**   | **Attempts** | **Failed** | **Signed in** | **Stopped at MFA** | **Alert**       |
|----------------|---------------|--------------|------------|---------------|--------------------|-----------------|
| 198.51.100.8   | United States | 68           | 67         | 1             | 0                  | None of its own |
| 198.51.100.23  | United States | 442          | 441        | 1             | 0                  | W20-24          |
| 198.51.100.61  | Netherlands   | 430          | 428        | 1             | 1                  | W20-27          |
| 198.51.100.97  | France        | 65           | 65         | 0             | 0                  | None of its own |
| 198.51.100.142 | United States | 66           | 65         | 1             | 0                  | None of its own |
| 198.51.100.174 | Singapore     | 429          | 428        | 0             | 1                  | W20-29          |
| 198.51.100.209 | Brazil        | 66           | 66         | 0             | 0                  | None of its own |
| 203.0.113.12   | Netherlands   | 68           | 68         | 0             | 0                  | None of its own |
| 203.0.113.35   | Germany       | 415          | 414        | 1             | 0                  | W20-26          |
| 203.0.113.54   | United States | 66           | 66         | 0             | 0                  | None of its own |
| 203.0.113.77   | Vietnam       | 69           | 69         | 0             | 0                  | None of its own |
| 203.0.113.119  | United States | 419          | 417        | 2             | 0                  | W20-28          |
| 203.0.113.163  | Germany       | 62           | 62         | 0             | 0                  | None of its own |
| 203.0.113.201  | Netherlands   | 7            | 0          | 7             | 0                  | W20-34, W20-35  |
| 203.0.113.230  | United States | 66           | 64         | 2             | 0                  | None of its own |
| Total          |               | 2,738        | 2,720      | 16            | 2                  |                 |

## Web\_Alert\_Log\_2026.xlsx

[Open the file](output/Web_Alert_Log_2026.xlsx) · Excel workbook, 16 KB

**Sheet: W20 (May 11-17)**

| Web alert log - week 20, Monday May 11 to Sunday May 17, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Exported from the monitor Mon May 18, 2026 07:30 CDT. Columns A-I come from the monitor; J-O are completed at the weekly review (SEC-07 section 4). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Alert ID | First seen (CDT) | Last seen (CDT) | Rule | Monitor priority | Host | Source | Count | Monitor message | Disposition | SEC-07 severity | Incident no. | Finding and evidence | Reviewed by | Review date |
| W20-01 | 2026-05-11 02:17 | 2026-05-11 02:54 | SSH-01 | Medium | bast01 | 198.19.88.3 | 94 | 94 failed SSH connections from one address | ATT | 3 |   | Guessing root and common names. All 94 closed at preauth. Every accepted login this week is a publickey login by staff (from HQ or the VPN) or svc-ansible, so nobody else got in. | B. Hughes | 2026-05-18 |
| W20-02 | 2026-05-11 06:04 | 2026-05-11 06:54 | AUTH-01 | Medium | portal.sjcontractorsafety.org | 192.0.2.66 | 56 | 56 failed sign-ins from one address | OK | n/a |   | Deer Park kiosk address, Monday class check-in. 42 accounts, 1-3 wrong tries each, all 42 then signed in (portal audit 06:04-06:56). | B. Hughes | 2026-05-18 |
| W20-03 | 2026-05-11 13:21 | 2026-05-11 13:22 | WAF-942360 | Medium | portal.sjcontractorsafety.org | 192.0.2.10 | 3 | Blocked. Matched "select ... from the union" in ARGS:note: 'Have students select their respirator size from the union of chart A and chart B' | FP | n/a |   | Staff member S-030 at HQ, signed in with MFA, saving a class note that says "select ... from the union of chart A and chart B". All 3 saves got 403. Rule and sample to go to T. Austin for tuning on /api/class/{id}/notes. | B. Hughes | 2026-05-18 |
| W20-04 | 2026-05-11 23:18 | 2026-05-11 23:22 | SCAN-01 | Low | www.sjcontractorsafety.org | 198.18.144.27 | 71 | 71 not-found (404) responses to one address | ATT | 3 |   | WordPress, .env and backup-file probing (zgrab). All 71 are 404; no other requests from the address this week. | B. Hughes | 2026-05-18 |
| W20-05 | 2026-05-12 09:22 | 2026-05-12 09:22 | AUTH-04 | Medium | portal.sjcontractorsafety.org | 189.203.45.118 | 1 | K-1227 signed in from MX; countries seen in prior 30 days: US, MX | OK | n/a |   | Coordinator K-1227, same Monterrey address as W19-04 and expected through May 29. Password and MFA passed; viewed own roster (C-0658) and made 1 registration. | B. Hughes | 2026-05-18 |
| W20-06 | 2026-05-12 18:52 | 2026-05-12 19:46 | SSH-01 | Medium | bast01 | 203.0.113.66 | 171 | 171 failed SSH connections from one address | ATT | 3 |   | As W20-01. All 171 closed at preauth. No accepted login from the address. | B. Hughes | 2026-05-18 |
| W20-07 | 2026-05-12 19:42 | 2026-05-12 19:48 | AUTH-02 | Low | portal.sjcontractorsafety.org | 24.238.189.93 | 11 | 11 failed sign-ins on account T-408607 | OK | n/a |   | Owner forgot password. 11 wrong tries from one US address and one phone, reset by e-mail link 19:49, signed in 19:50 and opened own wallet card. No e-mail change on the account. | B. Hughes | 2026-05-18 |
| W20-08 | 2026-05-12 22:05 | 2026-05-13 00:48 | WAF-942100 | Medium | portal.sjcontractorsafety.org | 192.0.2.201 | 214 | Blocked. SQL injection detected via libinjection in ARGS:q | OK | n/a |   | Tidemark quarterly scan, CHG-2026-061 (5/12 21:00 to 5/13 02:00). All 214 got 403. The user agent carries the change number and nothing was seen outside the window. | B. Hughes | 2026-05-18 |
| W20-09 | 2026-05-12 22:05 | 2026-05-13 00:48 | SCAN-01 | Low | portal.sjcontractorsafety.org | 192.0.2.202 | 747 | 747 not-found (404) responses to one address | OK | n/a |   | Tidemark scan, CHG-2026-061, as W20-08. All 747 are 404; no page was served to 192.0.2.202. | B. Hughes | 2026-05-18 |
| W20-10 | 2026-05-12 22:05 | 2026-05-13 00:48 | WAF-941100 | Medium | portal.sjcontractorsafety.org | 192.0.2.201 | 114 | Blocked. XSS detected via libinjection in ARGS:q | OK | n/a |   | Tidemark scan, CHG-2026-061, as W20-08. All 114 got 403. | B. Hughes | 2026-05-18 |
| W20-11 | 2026-05-12 22:05 | 2026-05-13 00:48 | WAF-930100 | Medium | portal.sjcontractorsafety.org | 192.0.2.202 | 241 | Blocked. Path traversal (/../) in REQUEST\_URI | OK | n/a |   | Tidemark scan, CHG-2026-061, as W20-08. All 241 tries for /etc/passwd got 403. | B. Hughes | 2026-05-18 |
| W20-12 | 2026-05-13 11:05 | 2026-05-13 11:55 | RATE-01 | High | portal.sjcontractorsafety.org | multiple | 25139 | 25,139 requests to host in period | INC | 2 | INC-2026-004 | Flood of random course searches on the portal: 25,563 requests from 63 addresses, 11:06:12-11:57:20, no referer, 3 outdated browser strings seen nowhere else this week. Each address stayed under 85 requests in 5 min, so RATE-02 did not fire. | B. Hughes | 2026-05-18 |
| W20-13 | 2026-05-13 11:05 | 2026-05-13 11:40 | 5XX-01 | High | portal.sjcontractorsafety.org | - | 10928 | 10,928 5xx responses in period | INC | 2 | INC-2026-004 | Effect of the W20-12 flood. 5xx were 32-63% of portal requests in all 7 intervals from 11:05 to 11:40 (10,928 of 18,595), so degraded for 35 min. Last 503 at 11:39:41, when the CHG-2026-062E search rule took hold. www had no 5xx. | B. Hughes | 2026-05-18 |
| W20-14 | 2026-05-13 11:10 | 2026-05-13 11:35 | UPT-01 | High | portal.sjcontractorsafety.org | - | 6 | Check failed 6 consecutive times; recovered 11:40:03 | INC | 2 | INC-2026-004 | Same outage seen by the uptime monitor: portal checks 11:10-11:35 returned 503, 11:40:03 returned 200. All www checks passed. | B. Hughes | 2026-05-18 |
| W20-15 | 2026-05-14 05:23 | 2026-05-14 05:52 | RATE-02 | Low | portal.sjcontractorsafety.org | 192.0.2.180 | 2196 | 2,196 requests from one address | OK | n/a |   | Barbours Cut gate system, /api/verify only, all 200 or 404. Peak 480 requests in 5 min against the 1,000 allowed during the turnaround (May 11-29). Slowest response 0.05 s. | B. Hughes | 2026-05-18 |
| W20-16 | 2026-05-14 05:30 | 2026-05-14 05:30 | FIM-01 | Medium | web01 | - | 6 | 6 entries added, removed or changed since last run | OK | n/a |   | 5 entries are portal release 4.12.0 (CHG-2026-059, files dated 5/13 21:41). The 6th, search\_guard.conf (5/13 11:39:22), is the emergency search rule, CHG-2026-062E. | B. Hughes | 2026-05-18 |
| W20-17 | 2026-05-14 05:35 | 2026-05-14 05:35 | FIM-01 | Medium | app01 | - | 5 | 5 entries added, removed or changed since last run | OK | n/a |   | All 5 entries are in CHG-2026-059 (portal release 4.12.0), files dated 5/13 21:41-21:44, inside the window. T. Austin was on bast01 21:24-22:22. | B. Hughes | 2026-05-18 |
| W20-18 | 2026-05-14 10:18 | 2026-05-14 10:18 | AUTH-04 | Medium | portal.sjcontractorsafety.org | 189.203.45.118 | 1 | K-1227 signed in from MX; countries seen in prior 30 days: US, MX | OK | n/a |   | K-1227 from Monterrey again, as W20-05. MFA passed; viewed own roster only. | B. Hughes | 2026-05-18 |
| W20-19 | 2026-05-14 15:27 | 2026-05-14 15:36 | WAF-942100 | Medium | portal.sjcontractorsafety.org | 203.0.113.142 | 62 | Blocked. SQL injection detected via libinjection in ARGS:q | ATT | 3 |   | Hand-run SQL injection tries on /courses/search. All 62 got 403 at the WAF. The 4 requests that got 200 were the home page and plain searches ("test", "1") and each returned the same 7,120 bytes, so nothing leaked. No sign-in from the address. | B. Hughes | 2026-05-18 |
| W20-20 | 2026-05-15 02:10 | 2026-05-15 02:26 | RATE-02 | Low | www.sjcontractorsafety.org | 198.18.77.140 | 1150 | 1,150 requests from one address | OK | n/a |   | RankHarborBot crawling public www pages, as W19-11. All 200/301, no errors on www while it ran. Larger than last week (1,150 against 611); still not worth a block. | B. Hughes | 2026-05-18 |
| W20-21 | 2026-05-15 03:52 | 2026-05-15 03:56 | SCAN-01 | Low | www.sjcontractorsafety.org | 203.0.113.88 | 118 | 118 not-found (404) responses to one address | ATT | 3 |   | As W20-04 (python-requests). All 118 are 404; no other requests from the address this week. | B. Hughes | 2026-05-18 |
| W20-22 | 2026-05-15 09:03 | 2026-05-15 09:03 | WAF-944150 | Medium | portal.sjcontractorsafety.org | 198.51.100.9 | 6 | Blocked. Log4j / JNDI expression in REQUEST\_HEADERS:User-Agent | ATT | 3 |   | Log4j probe in the User-Agent on 6 portal URLs. All 6 got 403 at the WAF; no other requests from the address. | B. Hughes | 2026-05-18 |
| W20-23 | 2026-05-15 21:06 | 2026-05-15 21:34 | SSH-01 | Medium | bast01 | 198.18.9.240 | 58 | 58 failed SSH connections from one address | ATT | 3 |   | As W20-01. All 58 closed at preauth. No accepted login from the address. | B. Hughes | 2026-05-18 |
| W20-24 | 2026-05-16 01:12 | 2026-05-16 04:45 | AUTH-01 | Medium | portal.sjcontractorsafety.org | 198.51.100.23 | 431 | 431 failed sign-ins from one address | INC | 1 | INC-2026-005 | Password-list attack on portal sign-in. 431 failures here plus T-436646 signed in at 03:48. The same address ran a 10-try trial on 5/15 22:51:37-22:52:17 that raised no alert; the incident starts there. | B. Hughes | 2026-05-18 |
| W20-25 | 2026-05-16 01:12 | 2026-05-16 04:46 | AUTH-03 | High | portal.sjcontractorsafety.org | multiple | 2710 | Site-wide failed sign-ins above threshold (2710 in period) | INC | 1 | INC-2026-005 | Whole run: 2,721 tries from 14 addresses with one browser string; 2,710 failed, 9 accounts signed in (8 trainee, 1 coordinator), 2 stopped at MFA. 9 of the addresses raised no alert (22 tries an hour at most, under the AUTH-01 limit) but got into 4 of the 9 accounts. | B. Hughes | 2026-05-18 |
| W20-26 | 2026-05-16 01:12 | 2026-05-16 04:44 | AUTH-01 | Medium | portal.sjcontractorsafety.org | 203.0.113.35 | 414 | 414 failed sign-ins from one address | INC | 1 | INC-2026-005 | As W20-25. 414 failures; T-402963 signed in at 01:21. | B. Hughes | 2026-05-18 |
| W20-27 | 2026-05-16 01:12 | 2026-05-16 04:46 | AUTH-01 | Medium | portal.sjcontractorsafety.org | 198.51.100.61 | 428 | 428 failed sign-ins from one address | INC | 1 | INC-2026-005 | As W20-25. 428 failures. T-407331 signed in at 02:36. Password for staff account S-031 accepted at 01:43 but stopped at MFA (202, no sign-in followed). | B. Hughes | 2026-05-18 |
| W20-28 | 2026-05-16 01:12 | 2026-05-16 04:43 | AUTH-01 | Medium | portal.sjcontractorsafety.org | 203.0.113.119 | 417 | 417 failed sign-ins from one address | INC | 1 | INC-2026-005 | As W20-25. 417 failures. T-420490 signed in at 01:31 and T-405835 at 03:35. | B. Hughes | 2026-05-18 |
| W20-29 | 2026-05-16 01:13 | 2026-05-16 04:44 | AUTH-01 | Medium | portal.sjcontractorsafety.org | 198.51.100.174 | 428 | 428 failed sign-ins from one address | INC | 1 | INC-2026-005 | As W20-25. 428 failures, no sign-in. Password for coordinator K-1088 accepted at 03:29 but stopped at MFA. | B. Hughes | 2026-05-18 |
| W20-30 | 2026-05-16 05:30 | 2026-05-16 05:30 | FIM-01 | Medium | web01 | - | 4 | 4 entries added, removed or changed since last run | OK | n/a |   | TLS certificate renewal, STD-04: the 4 letsencrypt files, all dated 00:17:12. Nothing else changed. Not connected to the sign-in attack that night. | B. Hughes | 2026-05-18 |
| W20-31 | 2026-05-16 13:48 | 2026-05-16 13:50 | WAF-930100 | Medium | www.sjcontractorsafety.org | 198.19.203.15 | 17 | Blocked. Path traversal (/../) in REQUEST\_URI | ATT | 3 |   | Path traversal tries for passwd, environ and nginx.conf (curl). All 17 got 403; no other requests from the address. | B. Hughes | 2026-05-18 |
| W20-32 | 2026-05-17 02:05 | 2026-05-17 02:15 | UPT-01 | High | portal, www | - | 3 | Check failed 3 consecutive times; recovered 02:20:03 | OK | n/a |   | Monthly patching and reboot of web01, CHG-2026-060 (02:00-02:30). Both hosts missed the 02:05, 02:10 and 02:15 checks and were back at 02:20:03. H. Banks was on bast01 01:55-02:33. | B. Hughes | 2026-05-18 |
| W20-33 | 2026-05-17 05:30 | 2026-05-17 05:30 | FIM-01 | Medium | web01 | - | 7 | 7 entries added, removed or changed since last run | OK | n/a |   | All 7 entries are the kernel, openssl, openssl-libs and nginx updates in CHG-2026-060, files dated 02:02-02:03. Nothing else changed. | B. Hughes | 2026-05-18 |
| W20-34 | 2026-05-17 14:06 | 2026-05-17 14:34 | AUTH-05 | Medium | portal.sjcontractorsafety.org | 203.0.113.201 | 7 | 7 different accounts signed in from one address within 60 min | INC | 1 | INC-2026-005 | Later use of the passwords found on 5/16: 7 of the same 9 accounts, no wrong tries, 14:06-14:35. Opened 6 trainee profiles (Restricted) and 4 wallet cards; changed the e-mail on T-418855 at 14:17:30. | B. Hughes | 2026-05-18 |
| W20-35 | 2026-05-17 14:24 | 2026-05-17 14:24 | AUTH-04 | Medium | portal.sjcontractorsafety.org | 203.0.113.201 | 1 | K-1080 signed in from NL; countries seen in prior 30 days: US | INC | 1 | INC-2026-005 | Part of W20-34. K-1080 exported the C-0417 roster at 14:25:28, 212 rows (Restricted). First got into at 02:46 on 5/16 from 198.51.100.8, a US address, so AUTH-04 did not fire then. Owner's normal sign-ins are from a different US address. | B. Hughes | 2026-05-18 |
| W20-36 | 2026-05-17 20:11 | 2026-05-17 20:15 | SCAN-01 | Low | portal.sjcontractorsafety.org | 198.19.61.204 | 64 | 64 not-found (404) responses to one address | ATT | 3 |   | As W20-04, on the portal (Go-http-client). All 64 are 404; no other requests from the address this week. | B. Hughes | 2026-05-18 |

**Sheet: W19 (May 4-10)**

| Web alert log - week 19, Monday May 4 to Sunday May 10, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Review complete 2026-05-11, B. Hughes. No incidents. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Alert ID | First seen (CDT) | Last seen (CDT) | Rule | Monitor priority | Host | Source | Count | Monitor message | Disposition | SEC-07 severity | Incident no. | Finding and evidence | Reviewed by | Review date |
| W19-01 | 2026-05-04 06:07 | 2026-05-04 06:58 | AUTH-01 | Medium | portal.sjcontractorsafety.org | 192.0.2.66 | 49 | 49 failed sign-ins from one address | OK | n/a |   | Deer Park kiosk address, Monday class check-in. 44 accounts, 1-2 tries each, all then signed in (portal audit 06:07-06:59). | B. Hughes | 2026-05-11 |
| W19-02 | 2026-05-04 17:30 | 2026-05-04 17:38 | SCAN-01 | Low | www.sjcontractorsafety.org | 198.18.201.9 | 83 | 83 not-found (404) responses to one address | ATT | 3 |   | WordPress and config-file probing. All 83 are 404; no other requests from the address this week. | B. Hughes | 2026-05-11 |
| W19-03 | 2026-05-05 03:11 | 2026-05-05 04:20 | SSH-01 | Medium | bast01 | 198.19.140.77 | 122 | 122 failed SSH connections from one address | ATT | 3 |   | Guessing root and common names, all closed at preauth. Every accepted login this week is a publickey login by staff or svc-ansible. | B. Hughes | 2026-05-11 |
| W19-04 | 2026-05-05 10:02 | 2026-05-05 10:02 | AUTH-04 | Medium | portal.sjcontractorsafety.org | 189.203.45.118 | 1 | K-1227 signed in from MX; countries seen in prior 30 days: US | OK | n/a |   | D. Patterson phoned the coordinator 5/5: working from the Monterrey office through May 29. MFA passed. Expect repeats from this address until then. | B. Hughes | 2026-05-11 |
| W19-05 | 2026-05-06 05:30 | 2026-05-06 05:30 | FIM-01 | Medium | web01 | - | 2 | 2 entries added, removed or changed since last run | OK | n/a |   | Both files are in CHG-2026-056 (www holiday banner, 5/5 16:10). Nothing else changed. | B. Hughes | 2026-05-11 |
| W19-06 | 2026-05-06 12:14 | 2026-05-06 12:14 | WAF-942100 | Medium | portal.sjcontractorsafety.org | 198.18.60.2 | 14 | Blocked. SQL injection detected via libinjection in ARGS:q | ATT | 3 |   | 14 requests to /courses/search, all 403 at the WAF. No 200s from the address. | B. Hughes | 2026-05-11 |
| W19-07 | 2026-05-07 11:25 | 2026-05-07 11:30 | AUTH-02 | Low | portal.sjcontractorsafety.org | 73.166.12.90 | 8 | 8 failed sign-ins on account T-431907 | OK | n/a |   | Same US home address as earlier sign-ins; owner reset password 11:31 and signed in 11:32. | B. Hughes | 2026-05-11 |
| W19-08 | 2026-05-07 14:40 | 2026-05-07 14:41 | WAF-941100 | Medium | portal.sjcontractorsafety.org | 192.0.2.10 | 2 | Blocked. XSS detected via libinjection in ARGS:body | FP | n/a |   | Staff member S-052 pasting a formatted e-mail into a class announcement from HQ. Sent rule and sample to T. Austin for tuning. | B. Hughes | 2026-05-11 |
| W19-09 | 2026-05-08 22:48 | 2026-05-08 23:31 | SSH-01 | Medium | bast01 | 203.0.113.190 | 61 | 61 failed SSH connections from one address | ATT | 3 |   | As W19-03. No accepted login from the address. | B. Hughes | 2026-05-11 |
| W19-10 | 2026-05-09 09:15 | 2026-05-09 09:19 | SCAN-01 | Low | www.sjcontractorsafety.org | 198.19.12.118 | 52 | 52 not-found (404) responses to one address | ATT | 3 |   | Generic probing, all 404. | B. Hughes | 2026-05-11 |
| W19-11 | 2026-05-10 04:02 | 2026-05-10 04:09 | RATE-02 | Low | www.sjcontractorsafety.org | 198.18.77.140 | 611 | 611 requests from one address | OK | n/a |   | RankHarborBot crawling public course pages. All 200/301, response times normal. Not worth a block yet. | B. Hughes | 2026-05-11 |

**Sheet: Incident register**

| Web incident register 2026 |   |   |   |   |
|---|---|---|---|---|
| Numbers are issued in order. Register is updated by the Director of IT when a report is accepted. |   |   |   |   |
| Incident no. | Date | Severity | Description | Status |
| INC-2026-001 | 2026-01-22 | 2 | Portal unavailable 41 min after request flood on /login | Closed 2026-01-30 |
| INC-2026-002 | 2026-02-17 | 2 | One trainee account used by a third party; transcript viewed (Confidential) | Closed 2026-02-27 |
| INC-2026-003 | 2026-04-09 | 2 | Coordinator account left signed in on shared PC at member company; roster page viewed | Closed 2026-04-15 |
