# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Portal\_Incident\_Workbook\_2026-10-12.xlsx

[Open the file](output/Portal_Incident_Workbook_2026-10-12.xlsx) · Excel workbook, 221 KB

**Sheet: Start here**

| Clinic ordering portal: workbook behind the SEC-07 notice of October 12, 2026 |   |
|---|---|
| For Folake Adams, Information Security Manager. Covers Mon 10/5 to 6:00 AM Mon 10/12. Working copies only; original logs not altered, production not touched. |   |
| The result |   |
| INC-1 (Sev 1) | Someone broke into the portal on Saturday night, can run commands on both web servers and is using a staff session. They took full exports for 71 clinics and placed two ketamine orders that leave today. This is the only incident, and it is the one in the notice. |
| Everything else | Authorized testing, normal clinic use, and faults to fix. See Other findings. |
| What is on each sheet |   |
| Numbers | The figures in the notice, with source and how to check each. Most are formulas on the sheets here |
| Alerts | All 67 alerts: disposition, reason, whether an earlier closure changed, and where to look |
| Timeline | In order, Central time, with the log line for each step and today's deadlines |
| Accounts | Staff and clinic accounts, servers and keys affected, and how |
| Exports | The 79 clinics the attacker asked for: 71 taken, 8 timed out |
| Orders | Orders the attacker placed, and invoices and statements they opened |
| Addresses | The five to block, and those to leave alone |
| Do not block | Addresses the attacker made up that belong to clinics who used the portal this week |
| WAF overload | Five-minute counts for the time waf-2 was passing requests unchecked |
| Other findings | Eleven things outside the notice or behind it, with a fix and an owner |
| Attacker requests | All 1,589 requests from the five addresses, with file and line number. The other sheets count from this one |
| How it was worked out |   |
| Real source | The X-Forwarded-For header (xff) can hold several addresses. The sender can write anything in the first ones; our WAF adds the last from the connection. The last address is used here. The SIEM, WAF and sign-in logs show the first. |
| web-2 clock | web-2 has run 500 seconds (8 min 20 s) slow since Thu 10/8 2:14 AM. Its access log and file-change times are corrected here. Where that applies, the time as logged is shown too. |
| UTC logs | Sign-in, WAF and heartbeat logs are converted to Central (UTC minus 5 hours). |
| One attacker | The five addresses are treated as one group. 146.70.183.22 guessed the 20417 password and uploaded the file; 172.93.201.88 was running it a minute later and had used 20733, whose password 5.181.27.140 guessed; 104.223.97.55 went straight to the same file on Sunday. |
| Business day | Today, October 12, is not on the runbook's holiday list, so controlled orders are taken to ship today. |
| Clinic names | The logs hold account numbers and user names only. Clinic names need to be looked up. |
| What the logs cannot show |   |
| Commands | The web log records that the planted file was used and how much came back, not what was asked or returned. |
| Changes outside the portal folder | File monitoring covers /var/www/portal only. |
| Before October 5 | The logs start Monday 10/5. |
| New ship-to addresses | Not in the logs. They are on accounts 20733, 20588 and 20341. |
| Evidence files read (SHA-256) |   |
| Portal\_Runbook\_v3.4.docx | 86a2a338f96ceb3a56932ef14aa9339bd4f36cfc89fa04b0f4af5eeba2bc5895 |
| SEC-07\_Security\_Notification\_Standard.pdf | c5298259c3fc0157e96d4cef757a2c05449131c76855b20b1cbcb4e82e04d56b |
| SSP-2611\_Test\_Authorization.pdf | b2ca3487597dfe815f511029ab5f453bb78269defb4387b3c8f7e47e9355f713 |
| agent\_heartbeats.log | a1023a75f124548bce87725b032b9bf23258d48768fc13d501cfff162da54a16 |
| deploy\_history.txt | 44a48b6f4abf6172f1f2aaf8dc0c171e042363976ac5f8ade1fc21c97bb11973 |
| fim\_changes.csv | e3e4dcd15796640d42898e27442cbb0f4a236a5ad1c66993f11444d994518301 |
| portal\_auth.log | 77d850bd4ab60e77755a12d7e529d73b9f49f982b8c55b0f9061515bfea0c253 |
| siem\_alert\_queue.xlsx | c0388910cfcede1d5b54f829dd11567c11f136c22e717f862ef2a93a847fce7e |
| waf\_events.csv | 5b4739f4631626a68f5f6cbb0478fa0ab042c02fc8a99d9d94014ecbca4f6f1a |
| waf\_health.csv | 70dd95d24352845b1b3034a7d6c03c769d8593e724afb13ba14279845c6fca00 |
| web-1\_access.log | a6d23b0d12cf632a594ed3f3abb2f0a29994fa4490e4a354f6783165d2b736a5 |
| web-2\_access.log | 05872569bed8d6f849d5dac84be13c6aec74b90728456f3742b3e594486473bf |

**Sheet: Numbers**

| Numbers used in the notice |   |   |   |
|---|---|---|---|
| Values are live formulas on the other sheets where the log data is in this workbook. Fixed values are read from the source named. |   |   |   |
| Number | Value | Source | How to check it |
| Password-guessing tries, Mon night to Fri morning | 1420 | Both access logs, portal\_auth.log | Attacker requests sheet, Step = Password guessing. 1,409 of them are the failures counted by PA-26435, 26462, 26493 and 26522 (299+326+346+438). |
| Passwords guessed right | 11 | portal\_auth.log | Same sheet, Result begins PASSWORD RIGHT |
| Clinic accounts opened | 7 | portal\_auth.log | Accounts sheet |
| Accounts stopped by MFA | 4 | portal\_auth.log | Same sheet, Result = stopped by MFA |
| Nights of guessing | 4 | portal\_auth.log | Nights of 10/5, 10/6, 10/7 and 10/8; each ends before 5:00 AM |
| Upload tries blocked before the one that got through | 9 | waf\_events.csv | Rule 933110: 2 on Thu, 3 on Fri, 4 on Sat. Lines 462, 464, 586, 587, 591, 778, 832, 888, 936 |
| Minutes from upload to first command on web-2 | 2.0833 | web-2\_access.log lines 4554, 4556 | Both times corrected by the same 500 s |
| Planted-file download (MB) | 18.7423 | web-2\_access.log line 4581 | Largest response to the planted file |
| Export requests by the attacker | 96 | Both access logs | Excludes Terry's own exports on Fri and Sat, which have one address and a Windows browser |
| Exports delivered | 83 | Both access logs | Timed-out exports are 1,312 bytes at 10.002 s; delivered ones are 18 KB or more |
| Clinics exported in full | 71 | Exports sheet | Distinct accounts with at least one delivered export |
| Clinics asked for that only timed out | 8 | Exports sheet | Status column |
| Size of delivered exports (MB) | 11.9482 | Both access logs | Includes 12 repeats |
| Pages of the clinic list viewed | 7 | Both access logs | 100 to a page; page 7 is about half the size of the others, which fits the runbook's "about 650" |
| Clinics on the list (about) | 650 | Runbook, opening paragraph | Not counted from the logs |
| Ketamine on SO-1183595 | 60 | web-1\_access.log line 4778 | qty in the request |
| Ketamine on SO-1183599 | 45 | web-2\_access.log line 4810 | qty in the request |
| Ketamine due out today, both orders | 105 | Orders sheet | Sum |
| Fluralaner on SO-1183259 | 36 | web-2\_access.log line 3405 | qty in the request |
| Invoices viewed by the attacker | 9 | Both access logs | Second table on the Orders sheet |
| Statement pages viewed by the attacker | 3 | Both access logs | Second table on the Orders sheet |
| Attacker addresses | 5 | Addresses sheet | Last address in xff |
| Made-up addresses that real clinics also used this week | 86 | Do not block sheet | Addresses claimed by the attacker that also appear alone in xff on normal clinic traffic |
| Share of waf-2 requests passed unchecked during the overload | 0.4069 | waf\_health.csv | Received minus inspected, 10:35 PM to 1:20 AM. Outside that time the two are equal on both nodes all week |
| Requests passed unchecked | 167583 | waf\_health.csv | As above |
| Requests a second during the scan, both nodes | 82.5031 | waf\_health.csv | All traffic. Normal traffic just before the scan was about 1.5 a second, so SSP was at about 80 against an agreed 40 |
| web-2 clock error (seconds slow) | 500 | web-2\_access.log against portal\_auth.log | 830 sign-ins carry the same request ID in both logs; each is exactly 500 s apart from 10/8 2:14 AM on, and 0 before |
| Alerts in the queue | 67 | siem\_alert\_queue.xlsx | Alerts sheet |
| Alerts marked INCIDENT | 21 | Alerts sheet | Disposition column |
| Alerts marked AUTHORIZED TEST | 10 | Alerts sheet | Disposition column |
| Alerts marked FALSE ALARM | 27 | Alerts sheet | Disposition column |
| Alerts marked FAULT | 9 | Alerts sheet | Disposition column |
| Earlier closures changed | 20 | Alerts sheet | Against earlier closure column |
| Staff session life (days from last use) | 14 | Runbook section 3 | Not ended by a password change |
| Rebuild time for each web server (minutes, about) | 90 | Runbook section 7 |   |
| Clinics whose ship-to was changed | 3 | Both access logs | 20733, 20588, 20341. The new addresses are not in the logs |

**Sheet: Alerts**

| Alert queue, all 67 reviewed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dispositions are SEC-07 section 5. "Recount" is the same count taken again from the logs. Times for the two file-change alerts on web-2 since Thursday (PA-26582, PA-26591) are moved 8 min 20 s later than the queue shows, for its slow clock. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Alert ID | Disposition | Belongs to | Reason | Against earlier closure | Status in queue | Opened (CT, corrected) | Last seen (CT, corrected) | Rule | Severity in queue | Host | Source shown in queue | Account / object | Count | Recount | Where to look |
| PA-26409 | FALSE ALARM |   | Clinic at its usual address (same one on 10/9). Order SO-1182057 had nothing controlled in it. No action. | First disposition | Open | 2026-10-05 07:40 | 2026-10-05 07:40 | Ship-to changed and order placed in one session | Medium | portal | 206.51.17.211 | 20669 | 1 | 1 | web-2\_access.log line 42; order web-1\_access.log line 41 |
| PA-26411 | FALSE ALARM |   | 22 users of one clinic group (hcap) behind its own proxy, 50.207.88.14, which passes on their internal addresses. Normal ordering. Tune rule. | First disposition | Open | 2026-10-05 07:52 | 2026-10-05 08:36 | Private source addresses on public portal | Medium | portal | 10.44.0.0/16 (22) | multiple hcap.\* users | 29 | 29 | access logs, last address in xff = 50.207.88.14 |
| PA-26414 | FALSE ALARM |   | Clinic user on a phone after one mistyped password; back at the usual address next day. Normal order. No action. | First disposition | Open | 2026-10-05 08:28 | 2026-10-05 08:28 | First login from new address | Low | portal | 98.111.38.29 | 20111 | 1 | 1 | portal\_auth.log lines 66-67, 725 |
| PA-26417 | FALSE ALARM |   | Clinic user let the code lapse, then signed in with MFA from the same address 2 minutes later. No action. | Earlier closure stands | Closed by system | 2026-10-05 10:15 | 2026-10-05 10:15 | MFA challenge not completed | Info | portal | 76.212.77.107 | 20769 | 1 | 1 | portal\_auth.log lines 132, 139, 141-142 |
| PA-26421 | FALSE ALARM |   | Clinic user on a phone after one mistyped password; same phone and address again 10/8. Normal order. No action. | First disposition | Open | 2026-10-05 10:47 | 2026-10-05 10:47 | First login from new address | Low | portal | 216.132.232.177 | 20460 | 1 | 1 | portal\_auth.log lines 158, 160, 2324 |
| PA-26423 | FALSE ALARM |   | Order-note text from a clinic (20168 uses this address) tripped the SQL rule. Tune rule 942100 for order\_note. | Earlier closure stands | Closed by system: blocked | 2026-10-05 11:21 | 2026-10-05 11:21 | WAF block: SQL injection | Medium | waf-2 | 209.214.201.178 | /orders/submit | 2 | 2 | waf\_events.csv line 62 |
| PA-26426 | FALSE ALARM |   | Clinic user on a phone; later sign-ins from the usual address. Normal order. No action. | First disposition | Open | 2026-10-05 14:00 | 2026-10-05 14:00 | First login from new address | Low | portal | 108.167.175.84 | 20743 | 1 | 1 | portal\_auth.log lines 271, 1367, 3104 |
| PA-26429 | FALSE ALARM |   | Order SO-1182311 included a controlled item and was accepted, so the ship-to matched the registered address. Not an attacker address. No action. | First disposition | Open | 2026-10-05 15:19 | 2026-10-05 15:19 | Ship-to changed and order placed in one session | Medium | portal | 107.87.73.38 | 20122 | 1 | 1 | web-2\_access.log line 560; order web-2\_access.log line 573 |
| PA-26433 | FALSE ALARM |   | Routine internet scanning for files we do not have. Every request stopped at the WAF. No action. | Earlier closure stands | Closed by system: blocked | 2026-10-05 21:34 | 2026-10-12 04:19 | WAF block: restricted file probing | Low | waf-1, waf-2 | 98.174.240.117 | multiple | 157 | 157 | waf\_events.csv, client\_ip |
| PA-26435 | INCIDENT | INC-1 | Password guessing, night 1 of 4. The many addresses were made up by the sender; every request came from 94.131.108.46. Auto-closed; reopened. | CHANGED | Closed by system: per-address count under 5 | 2026-10-05 23:10 | 2026-10-06 04:38 | Login failures, many sources, none over limit | Low | portal | multiple (297) | multiple | 299 | 299 | Attacker requests sheet, filter Step = Password guessing |
| PA-26438 | FALSE ALARM |   | Routine internet scanning for files we do not have. Every request stopped at the WAF. No action. | Earlier closure stands | Closed by system: blocked | 2026-10-06 00:24 | 2026-10-12 05:05 | WAF block: restricted file probing | Low | waf-1, waf-2 | 216.141.193.64 | multiple | 163 | 163 | waf\_events.csv, client\_ip |
| PA-26441 | FALSE ALARM |   | Routine internet scanning for files we do not have. Every request stopped at the WAF. No action. | Earlier closure stands | Closed by system: blocked | 2026-10-06 07:53 | 2026-10-12 03:12 | WAF block: restricted file probing | Low | waf-1, waf-2 | 162.133.174.103 | multiple | 181 | 181 | waf\_events.csv, client\_ip |
| PA-26445 | FALSE ALARM |   | Routine internet scanning for files we do not have. Every request stopped at the WAF. No action. | Earlier closure stands | Closed by system: blocked | 2026-10-06 08:28 | 2026-10-12 04:00 | WAF block: restricted file probing | Low | waf-1, waf-2 | 24.123.244.64 | multiple | 170 | 170 | waf\_events.csv, client\_ip |
| PA-26447 | FALSE ALARM |   | Clinic signed in with MFA. Its order (SO-1182551) went in before the ship-to change, none after. No action. | First disposition | Open | 2026-10-06 12:36 | 2026-10-06 12:36 | Ship-to changed and order placed in one session | Medium | portal | 12.168.61.82 | 20406 | 1 | 1 | web-2\_access.log line 1300; ship-to web-2\_access.log line 1304 |
| PA-26450 | FALSE ALARM |   | Routine internet scanning for files we do not have. Every request stopped at the WAF. No action. | Earlier closure stands | Closed by system: blocked | 2026-10-06 13:13 | 2026-10-11 16:06 | WAF block: restricted file probing | Low | waf-1, waf-2 | 174.228.232.43 | multiple | 153 | 153 | waf\_events.csv, client\_ip |
| PA-26453 | FAULT |   | Order sync (PimsBridge) at clinic 20266 still using the old password after the clinic changed it on Tuesday. Fix: new password in PimsBridge. | First disposition | Open | 2026-10-06 19:55 | 2026-10-06 23:55 | Repeated login failures, one account | Medium | portal | 174.16.24.44 | 20266 | 22 | 22 | portal\_auth.log line 960 (password change), 968 onward; agent string PimsBridge/3.2 in both access logs |
| PA-26457 | FALSE ALARM |   | Release 2026.10.1 (WEB-2283). The 4 files match the manifest and are identical on both servers. | Earlier closure stands | Closed by system: in change window | 2026-10-06 20:31 | 2026-10-06 20:31 | File changes in portal root | Medium | web-1 | - | 4 files | 4 | 4 | fim\_changes.csv lines 41-44; deploy\_history.txt |
| PA-26459 | FALSE ALARM |   | Release 2026.10.1 (WEB-2283). The 4 files match the manifest and are identical on both servers. | Earlier closure stands | Closed by system: in change window | 2026-10-06 20:36 | 2026-10-06 20:37 | File changes in portal root | Medium | web-2 | - | 4 files | 4 | 4 | fim\_changes.csv lines 45-48; deploy\_history.txt |
| PA-26462 | INCIDENT | INC-1 | Password guessing, night 2 of 4. The many addresses were made up by the sender; every request came from 146.70.183.22. Auto-closed; reopened. | CHANGED | Closed by system: per-address count under 5 | 2026-10-06 23:07 | 2026-10-07 04:13 | Login failures, many sources, none over limit | Low | portal | multiple (316) | multiple | 326 | 326 | Attacker requests sheet, filter Step = Password guessing |
| PA-26465 | INCIDENT | INC-1 | Attacker had the right password for 20318; MFA stopped them. Auto-closed; reopened. | CHANGED | Closed by system | 2026-10-06 23:26 | 2026-10-06 23:26 | MFA challenge not completed | Info | portal | 206.33.53.83 | 20318 | 1 | 1 | portal\_auth.log line 1061; web-1\_access.log line 1703 |
| PA-26469 | INCIDENT | INC-1 | Not our warehouse. Part of the password guessing: the sender typed in 10.20.4.15 and the WAF believed it. Real sources are three outside addresses. | First disposition | Open: warehouse range? nobody on shift at that hour | 2026-10-07 00:19 | 2026-10-09 03:51 | Login failures from internal address | High | portal | 10.20.4.15 | multiple | 24 | 24 | Attacker requests sheet, Address claimed = 10.20.4.15 (24 rows) |
| PA-26471 | INCIDENT | INC-1 | Attacker had the right password for 20249; MFA stopped them. Auto-closed; reopened. | CHANGED | Closed by system | 2026-10-07 01:49 | 2026-10-07 01:49 | MFA challenge not completed | Info | portal | 96.86.83.93 | 20249 | 1 | 1 | portal\_auth.log line 1194; web-2\_access.log line 1664 |
| PA-26474 | INCIDENT | INC-1 | Attacker signed in to 20409 with a guessed password and viewed the account page. | First disposition | Open | 2026-10-07 02:39 | 2026-10-07 02:39 | First login from new address | Low | portal | 184.233.94.39 | 20409 | 1 | 1 | portal\_auth.log line 1253; web-1\_access.log line 1796 |
| PA-26477 | FAULT |   | Order sync (PimsBridge) at clinic 20266 still using the old password after the clinic changed it on Tuesday. Fix: new password in PimsBridge. | First disposition | Open | 2026-10-07 03:15 | 2026-10-07 23:54 | Repeated login failures, one account | Medium | portal | 174.16.24.44 | 20266 | 72 | 72 | portal\_auth.log line 960 (password change), 968 onward; agent string PimsBridge/3.2 in both access logs |
| PA-26481 | FALSE ALARM |   | Web certificate renewal check: file created and removed by root 28 seconds later. Not in the deploy history; infrastructure can confirm. | First disposition | Open | 2026-10-07 03:41 | 2026-10-07 03:41 | File changes in portal root | Medium | web-1 | - | public/.well-known/acme-challenge | 2 | 2 | fim\_changes.csv lines 64-65 |
| PA-26483 | FALSE ALARM |   | Routine internet scanning for files we do not have. Every request stopped at the WAF. No action. | Earlier closure stands | Closed by system: blocked | 2026-10-07 12:18 | 2026-10-12 04:02 | WAF block: restricted file probing | Low | waf-1, waf-2 | 206.139.140.122 | multiple | 138 | 138 | waf\_events.csv, client\_ip |
| PA-26486 | FALSE ALARM |   | Clinic user let the code lapse, then signed in with MFA from the same address 2 minutes later. No action. | Earlier closure stands | Closed by system | 2026-10-07 13:44 | 2026-10-07 13:44 | MFA challenge not completed | Info | portal | 107.216.98.240 | 20608 | 1 | 1 | portal\_auth.log lines 1572, 1575-1577 |
| PA-26489 | FALSE ALARM |   | Order-note text from a hcap clinic user tripped the SQL rule. Tune rule 942100 for order\_note. | Earlier closure stands | Closed by system: blocked | 2026-10-07 15:02 | 2026-10-07 15:02 | WAF block: SQL injection | Medium | waf-2 | 10.44.6.204 | /orders/submit | 3 | 3 | waf\_events.csv line 315 |
| PA-26493 | INCIDENT | INC-1 | Password guessing, night 3 of 4. The many addresses were made up by the sender; every request came from 5.181.27.140. Auto-closed; reopened. | CHANGED | Closed by system: per-address count under 5 | 2026-10-07 22:37 | 2026-10-08 04:47 | Login failures, many sources, none over limit | Low | portal | multiple (339) | multiple | 346 | 346 | Attacker requests sheet, filter Step = Password guessing |
| PA-26495 | INCIDENT | INC-1 | Attacker had the right password for 20119; MFA stopped them. Auto-closed; reopened. | CHANGED | Closed by system | 2026-10-08 00:15 | 2026-10-08 00:15 | MFA challenge not completed | Info | portal | 24.92.117.75 | 20119 | 1 | 1 | portal\_auth.log line 1841; web-1\_access.log line 2612 |
| PA-26498 | INCIDENT | INC-1 | Attacker signed in to 20398 with a guessed password and opened a statement and 2 invoices. | First disposition | Open | 2026-10-08 02:47 | 2026-10-08 02:47 | First login from new address | Low | portal | 162.204.139.69 | 20398 | 1 | 1 | portal\_auth.log line 1965; web-1\_access.log line 2666 |
| PA-26501 | FAULT |   | Order sync (PimsBridge) at clinic 20266 still using the old password after the clinic changed it on Tuesday. Fix: new password in PimsBridge. | First disposition | Open | 2026-10-08 03:14 | 2026-10-08 23:55 | Repeated login failures, one account | Medium | portal | 174.16.24.44 | 20266 | 72 | 72 | portal\_auth.log line 960 (password change), 968 onward; agent string PimsBridge/3.2 in both access logs |
| PA-26505 | FALSE ALARM |   | Clinic user let the code lapse, then signed in with MFA from the same address 2 minutes later. No action. | Earlier closure stands | Closed by system | 2026-10-08 06:55 | 2026-10-08 06:55 | MFA challenge not completed | Info | portal | 74.10.132.43 | 20737 | 1 | 1 | portal\_auth.log lines 2086, 2088-2090 |
| PA-26507 | FALSE ALARM |   | Same clinic group and proxy as PA-26411. Normal ordering. Tune rule. | First disposition | Open | 2026-10-08 08:05 | 2026-10-08 08:39 | Private source addresses on public portal | Medium | portal | 10.44.0.0/16 (22) | multiple hcap.\* users | 29 | 29 | access logs, last address in xff = 50.207.88.14 |
| PA-26510 | FALSE ALARM |   | Order-note text from a clinic (20788 uses this address) tripped the SQL rule. Tune rule 942100 for order\_note. | Earlier closure stands | Closed by system: blocked | 2026-10-08 09:47 | 2026-10-08 09:47 | WAF block: SQL injection | Medium | waf-1 | 72.101.110.7 | /orders/submit | 2 | 2 | waf\_events.csv line 391 |
| PA-26513 | INCIDENT | INC-1 | Attacker, signed in as 20417, tried to upload a program in place of a license. 2 tries blocked. Auto-closed; reopened. | CHANGED | Closed by system: blocked | 2026-10-08 21:03 | 2026-10-08 21:09 | WAF block: PHP script file upload | Medium | waf-1, waf-2 | 184.10.134.131 +1 | /account/documents/upload | 2 | 2 | waf\_events.csv line 462 and 464 |
| PA-26517 | INCIDENT | INC-1 | Attacker signed in to 20733 from 172.93.201.88 with the password guessed the night before. | First disposition | Open | 2026-10-08 21:41 | 2026-10-08 21:41 | First login from new address | Low | portal | 50.149.27.86 | 20733 | 1 | 1 | portal\_auth.log line 2467; web-2\_access.log line 3401 |
| PA-26519 | INCIDENT | INC-1 | Attacker changed the ship-to on 20733, was refused ketamine twice, then ordered 36 fluralaner (SO-1183259). | First disposition | Open | 2026-10-08 21:56 | 2026-10-08 21:56 | Ship-to changed and order placed in one session | Medium | portal | 50.149.27.86 | 20733 | 1 | 1 | web-2\_access.log line 3403; order web-1\_access.log line 3504 |
| PA-26522 | INCIDENT | INC-1 | Password guessing, night 4 of 4. The many addresses were made up by the sender; every request came from 94.131.108.46 and 5.181.27.140. Auto-closed; reopened. | CHANGED | Closed by system: per-address count under 5 | 2026-10-08 22:53 | 2026-10-09 04:27 | Login failures, many sources, none over limit | Low | portal | multiple (431) | multiple | 438 | 438 | Attacker requests sheet, filter Step = Password guessing |
| PA-26525 | INCIDENT | INC-1 | Attacker had the right password for 20601; MFA stopped them. Auto-closed; reopened. | CHANGED | Closed by system | 2026-10-09 01:03 | 2026-10-09 01:03 | MFA challenge not completed | Info | portal | 206.15.246.43 | 20601 | 1 | 1 | portal\_auth.log line 2663; web-2\_access.log line 3506 |
| PA-26529 | FAULT |   | Order sync (PimsBridge) at clinic 20266 still using the old password after the clinic changed it on Tuesday. Fix: new password in PimsBridge. | First disposition | Open | 2026-10-09 03:15 | 2026-10-09 23:54 | Repeated login failures, one account | Medium | portal | 174.16.24.44 | 20266 | 72 | 72 | portal\_auth.log line 960 (password change), 968 onward; agent string PimsBridge/3.2 in both access logs |
| PA-26531 | FALSE ALARM |   | Approved change WEB-2291 to robots.txt on web-1, same minute as the deploy record. No action. | First disposition | Open | 2026-10-09 10:15 | 2026-10-09 10:15 | File changes in portal root | Medium | web-1 | - | public/robots.txt | 1 | 1 | fim\_changes.csv line 152; deploy\_history.txt |
| PA-26534 | AUTHORIZED TEST | SSP-2611 | SSP address and agent string, but Friday 2:12 PM, a day before the agreed window. 34 requests, all blocked. Ask SSP why. | First disposition | Open | 2026-10-09 14:13 | 2026-10-09 14:15 | WAF block: scanner user agent | Low | waf-1 | 64.79.144.18 | multiple | 34 | 34 | waf\_events.csv lines 537-541; SSP letter |
| PA-26537 | FALSE ALARM |   | Clinic user let the code lapse, then signed in with MFA from the same address 2 minutes later. No action. | Earlier closure stands | Closed by system | 2026-10-09 16:08 | 2026-10-09 16:08 | MFA challenge not completed | Info | portal | 107.97.202.105 | 20565 | 1 | 1 | portal\_auth.log lines 3211, 3214, 3217-3218 |
| PA-26541 | INCIDENT | INC-1 | Attacker, as 20417, tried the upload again under new names. 3 tries blocked. Auto-closed; reopened. | CHANGED | Closed by system: blocked | 2026-10-09 23:08 | 2026-10-09 23:27 | WAF block: PHP script file upload | Medium | waf-1, waf-2 | 69.111.110.156 +2 | /account/documents/upload | 3 | 3 | waf\_events.csv line 586, 587, 591 |
| PA-26543 | FAULT |   | Closed as brute force; changed. Order sync (PimsBridge) at clinic 20266 still using the old password after the clinic changed it on Tuesday. Fix: new password in PimsBridge. | CHANGED | Closed by Abebe Lawrence: brute force, only one IP, blocking not needed | 2026-10-10 03:14 | 2026-10-10 23:55 | Repeated login failures, one account | Medium | portal | 174.16.24.44 | 20266 | 72 | 72 | portal\_auth.log line 960 (password change), 968 onward; agent string PimsBridge/3.2 in both access logs |
| PA-26546 | AUTHORIZED TEST | SSP-2611 | Restricted-file requests from SSP's two agreed addresses inside the agreed window, SSP agent string on every request, all blocked. Agrees with earlier closure. | Earlier closure stands | Closed by Abebe Lawrence: pen test | 2026-10-10 22:03 | 2026-10-11 01:17 | WAF block burst: restricted file | Medium | waf-1, waf-2 | 64.79.144.18, .19 | /.git/config | 2947 | 2947 | waf\_events.csv, client\_ip 64.79.144.18 and .19 |
| PA-26549 | AUTHORIZED TEST | SSP-2611 | No server attacked itself. SSP's scan sent 127.0.0.1 as its claimed address. SSP agent string on every request. | First disposition | Open: is the box attacking itself?? | 2026-10-10 22:03 | 2026-10-11 01:17 | WAF blocks from loopback address | High | waf-1, waf-2 | 127.0.0.1 | multiple | 1891 | 1891 | waf\_events.csv, client\_ip 127.0.0.1; 12 requests in access logs with xff "127.0.0.1, 64.79.144.18/.19" |
| PA-26553 | AUTHORIZED TEST | SSP-2611 | SQL injection tests from SSP's two agreed addresses inside the agreed window, SSP agent string on every request, all blocked. Agrees with earlier closure. | Earlier closure stands | Closed by Abebe Lawrence: pen test | 2026-10-10 22:03 | 2026-10-11 01:13 | WAF block burst: SQL injection | High | waf-2 | 64.79.144.18, .19 | multiple | 2105 | 2105 | waf\_events.csv, client\_ip 64.79.144.18 and .19 |
| PA-26555 | AUTHORIZED TEST | SSP-2611 | Cross-site scripting tests from SSP's two agreed addresses inside the agreed window, SSP agent string on every request, all blocked. Agrees with earlier closure. | Earlier closure stands | Closed by Abebe Lawrence: pen test | 2026-10-10 22:03 | 2026-10-11 01:19 | WAF block burst: cross-site scripting | Medium | waf-1, waf-2 | 64.79.144.18, .19 | /catalog/search | 2777 | 2777 | waf\_events.csv, client\_ip 64.79.144.18 and .19 |
| PA-26558 | AUTHORIZED TEST | SSP-2611 | SQL injection tests from SSP's two agreed addresses inside the agreed window, SSP agent string on every request, all blocked. Agrees with earlier closure. | Earlier closure stands | Closed by Abebe Lawrence: pen test | 2026-10-10 22:04 | 2026-10-11 01:20 | WAF block burst: SQL injection | High | waf-1 | 64.79.144.18, .19 | multiple | 3972 | 3972 | waf\_events.csv, client\_ip 64.79.144.18 and .19 |
| PA-26561 | AUTHORIZED TEST | SSP-2611 | Scanner requests from SSP's two agreed addresses inside the agreed window, SSP agent string on every request, all blocked. Agrees with earlier closure. | Earlier closure stands | Closed by Abebe Lawrence: pen test | 2026-10-10 22:04 | 2026-10-11 01:17 | WAF block burst: scanner user agent | Medium | waf-1, waf-2 | 64.79.144.18, .19 | / | 3005 | 3005 | waf\_events.csv, client\_ip 64.79.144.18 and .19 |
| PA-26565 | AUTHORIZED TEST | SSP-2611 | File-access tests from SSP's two agreed addresses inside the agreed window, SSP agent string on every request, all blocked. Agrees with earlier closure. | Earlier closure stands | Closed by Abebe Lawrence: pen test | 2026-10-10 22:05 | 2026-10-11 01:20 | WAF block burst: file access | Medium | waf-1, waf-2 | 64.79.144.18, .19 | /invoices/ | 2835 | 2835 | waf\_events.csv, client\_ip 64.79.144.18 and .19 |
| PA-26567 | AUTHORIZED TEST | SSP-2611 | Log4j tests from SSP's two agreed addresses inside the agreed window, SSP agent string on every request, all blocked. Agrees with earlier closure. | Earlier closure stands | Closed by Abebe Lawrence: pen test | 2026-10-10 22:06 | 2026-10-11 01:17 | WAF block burst: Log4j | High | waf-1, waf-2 | 64.79.144.18, .19 | /login | 2525 | 2525 | waf\_events.csv, client\_ip 64.79.144.18 and .19 |
| PA-26570 | AUTHORIZED TEST | SSP-2611 | Command-injection tests from SSP's two agreed addresses inside the agreed window, SSP agent string on every request, all blocked. Agrees with earlier closure. | Earlier closure stands | Closed by Abebe Lawrence: pen test | 2026-10-10 22:06 | 2026-10-11 01:19 | WAF block burst: command injection | High | waf-1, waf-2 | 64.79.144.18, .19 | /account/orders | 3358 | 3358 | waf\_events.csv, client\_ip 64.79.144.18 and .19 |
| PA-26573 | INCIDENT | INC-1 | Not SSP: signed in as clinic 20417, no SSP agent string or address, and uploads were out of bounds. 4 tries blocked. Closed as pen test; changed. | CHANGED | Closed by Abebe Lawrence: blocked, part of the test | 2026-10-10 22:31 | 2026-10-10 23:05 | WAF block: PHP script file upload | Medium | waf-1 | 208.9.142.105 +3 | /account/documents/upload | 4 | 4 | waf\_events.csv line 778, 832, 888, 936; SSP letter |
| PA-26577 | FAULT |   | Closed as scan load; changed. Overloaded, waf-2 passed 4 in 10 requests unchecked, and the malicious upload got in. Fix: 4 workers, block on timeout. | CHANGED | Closed by Abebe Lawrence: scan load, clears when they finish | 2026-10-10 22:40 | 2026-10-11 01:20 | WAF inspect time p99 at 75 ms | Medium | waf-2 | - | waf-2 | 33 | 33 | WAF overload sheet; waf\_health.csv |

… (10 more rows in the original file)

**Sheet: Timeline**

| Timeline, Central time |   |   |   |   |
|---|---|---|---|---|
| web-2 times are corrected by 8 min 20 s; the time as written in the log is in the last column. DUE rows are today's deadlines. |   |   |   |   |
| When (CT) | What happened | Standing | Where it is recorded | Time as logged, if corrected |
| 2026-10-05 22:10 | Password guessing begins from 94.131.108.46. Runs overnight on four nights, 1,420 tries in all, nearly every one claiming a different source address. | Confirmed | Attacker requests sheet, Step = Password guessing |   |
| 2026-10-06 03:41 | Account 20108 opened with a guessed password. Statement page and 3 invoices viewed in the next 30 seconds. No alert was raised. | Confirmed | web-2\_access.log line 843; portal\_auth.log line 623 |   |
| 2026-10-06 23:23 | Right password for 20318. MFA stopped the sign-in. | Confirmed | web-1\_access.log line 1703 |   |
| 2026-10-07 00:31 | Account 20417 opened with a guessed password (146.70.183.22). This is the account later used for the upload. No alert was raised. | Confirmed | web-2\_access.log line 1627 |   |
| 2026-10-07 01:46 | Right password for 20249. MFA stopped the sign-in. | Confirmed | web-2\_access.log line 1664 |   |
| 2026-10-07 02:39 | Account 20409 opened with a guessed password. Account page viewed. | Confirmed | web-1\_access.log line 1796 |   |
| 2026-10-07 23:32 | Account 20733 opened with a guessed password (5.181.27.140). | Confirmed | web-1\_access.log line 2587 |   |
| 2026-10-07 23:39 | Account 20241 opened with a guessed password. Statement page and 4 invoices viewed. No alert was raised. | Confirmed | web-2\_access.log line 2487 |   |
| 2026-10-08 00:12 | Right password for 20119. MFA stopped the sign-in. | Confirmed | web-1\_access.log line 2612 |   |
| 2026-10-08 02:14 | web-2 moved to another host (INF-0889). Its clock has run 8 min 20 s slow since it was resumed. | Confirmed | deploy\_history.txt; 830 sign-ins matched by request ID between web-2 and portal\_auth.log, all exactly 500 s apart |   |
| 2026-10-08 02:47 | Account 20398 opened with a guessed password. Statement page and 2 invoices viewed. | Confirmed | web-1\_access.log line 2666 |   |
| 2026-10-08 20:55 | Attacker signs back in to 20417 from 146.70.183.22 and opens the license documents page. | Confirmed | web-2\_access.log line 3399 | 2026-10-08 20:46 |
| 2026-10-08 21:03 | Two uploads of a program file (license.php, license.php5) as 20417, 9:03 and 9:09 PM. Blocked by the WAF. | Confirmed | waf\_events.csv lines 462, 464 |   |
| 2026-10-08 21:41 | Attacker signs in to 20733 from 172.93.201.88. | Confirmed | web-2\_access.log line 3401 | 2026-10-08 21:32 |
| 2026-10-08 21:45 | Ship-to on 20733 changed. | Confirmed | web-2\_access.log line 3403 | 2026-10-08 21:37 |
| 2026-10-08 21:48 | Order for 24 ketamine on 20733 refused (ship-to not the registered address). Tried again 9:49 PM, refused again. | Confirmed | web-1\_access.log line 3501; second try web-2\_access.log line 3404 |   |
| 2026-10-08 21:56 | Ketamine taken out, 36 fluralaner put in, order accepted: SO-1183259. | Confirmed | web-1\_access.log line 3504; web-1\_access.log line 3505 |   |
| 2026-10-09 00:07 | Account 20671 opened with a guessed password. Account page viewed. No alert was raised. | Confirmed | web-1\_access.log line 3564 |   |
| 2026-10-09 01:00 | Right password for 20601. MFA stopped the sign-in. | Confirmed | web-2\_access.log line 3506 | 2026-10-09 00:52 |
| 2026-10-09 04:27 | Password guessing ends. | Confirmed | Attacker requests sheet |   |
| 2026-10-09 08:04 | Terry Salazar signs in from the office with MFA. This is the session later taken over (session ID begins 508c1133). | Confirmed | portal\_auth.log line 2956 |   |
| 2026-10-09 18:15 | General stock carrier leaves. SO-1183259 would have been on it. | Likely | Runbook section 5: order confirmed after 3:00 PM Thursday ships Friday |   |
| 2026-10-09 23:04 | Attacker signs back in to 20417. | Confirmed | web-1\_access.log line 4297 |   |
| 2026-10-09 23:08 | Three more uploads as 20417 at 11:08, 11:15 and 11:27 PM. Blocked. | Confirmed | waf\_events.csv lines 586, 587, 591 |   |
| 2026-10-10 11:10 | Terry's last normal use of the session, from the office address on a Windows computer. | Confirmed | web-1\_access.log line 4426 |   |
| 2026-10-10 22:02 | SSP's authorized scan starts. | Confirmed | waf\_events.csv; SSP letter |   |
| 2026-10-10 22:24 | Attacker signs back in to 20417. | Confirmed | web-1\_access.log line 4542 |   |
| 2026-10-10 22:31 | Four more uploads as 20417 at 10:31, 10:42, 10:54 and 11:05 PM, all through waf-1. Blocked. | Confirmed | waf\_events.csv lines 778, 832, 888, 936 |   |
| 2026-10-10 22:35 | waf-2 overloads under the scan and starts passing requests it had no time to check. Continues to 1:20 AM. | Confirmed | waf\_health.csv; WAF overload sheet |   |
| 2026-10-10 23:17 | Upload as 20417 goes through waf-2 and is saved on web-2 as lic\_20417\_dc12c2.phtml. No WAF event for it. | Confirmed | web-2\_access.log line 4554; fim\_changes.csv line 221 | 2026-10-10 23:09 |
| 2026-10-10 23:18 | File opened on web-2 from 172.93.201.88. First command 38 seconds later. | Confirmed | web-2\_access.log line 4555; web-2\_access.log line 4556 | 2026-10-10 23:10 |
| 2026-10-10 23:24 | Last log record web-2 sent to the SIEM. Nothing from web-2 has reached it since. | Confirmed | agent\_heartbeats.log line 1152 | 2026-10-10 23:16 |
| 2026-10-11 00:41 | 18.7 MB downloaded from web-2 through the planted file. Took 42 seconds. Contents not recorded. | Confirmed | web-2\_access.log line 4581 | 2026-10-11 00:32 |
| 2026-10-11 01:12 | Last use of the planted file that night. | Confirmed | web-2\_access.log line 4597 | 2026-10-11 01:04 |
| 2026-10-11 01:20 | SSP's scan ends. | Confirmed | waf\_events.csv |   |
| 2026-10-11 03:00 | Nightly sync copies the planted file to web-1. | Confirmed | fim\_changes.csv line 224 |   |
| 2026-10-11 19:02 | Attacker back from 104.223.97.55. First command on web-1; web-2 a minute later. | Confirmed | web-1\_access.log line 4716; web-2\_access.log line 4717 |   |
| 2026-10-11 19:31 | Terry's session used from 104.223.97.55 on a Linux browser, claiming the office address. No new sign-in. Pages through the full clinic list, 7 pages in 84 seconds. | Confirmed | web-1\_access.log line 4722 |   |
| 2026-10-11 19:38 | Account exports begin. 96 requests in 42 minutes: 83 delivered, 13 timed out. 71 clinics taken. | Confirmed | Exports sheet; Attacker requests sheet |   |
| 2026-10-11 20:19 | Last export. | Confirmed | web-1\_access.log line 4775 |   |
| 2026-10-11 20:29 | Ship-to on 20588 changed with the staff override. | Confirmed | web-1\_access.log line 4777 |   |
| 2026-10-11 20:30 | 60 ketamine ordered on 20588: SO-1183595. | Confirmed | web-2\_access.log line 4790; web-1\_access.log line 4779 | 2026-10-11 20:22 |
| 2026-10-12 04:39 | Attacker back on web-1 through the planted file. | Confirmed | web-1\_access.log line 4799 |   |
| 2026-10-12 04:45 | Ship-to on 20341 changed with the staff override. | Confirmed | web-2\_access.log line 4809 | 2026-10-12 04:37 |
| 2026-10-12 04:47 | 45 ketamine ordered on 20341: SO-1183599. Last attacker activity in the logs. | Confirmed | web-1\_access.log line 4801; web-2\_access.log line 4811 |   |
| 2026-10-12 06:00 | Logs pulled. Evidence ends here. | Confirmed | Request of 10/12 |   |
| 2026-10-12 16:00 | DUE: cage starts picking controlled orders. | From runbook | Runbook section 5 |   |
| 2026-10-12 17:30 | DUE: courier takes controlled orders. They cannot be stopped in-house after this. | From runbook | Runbook section 5 |   |
| 2026-10-12 20:00 | DUE: last time SSP guarantees to act on a request to move tonight's test. | From letter | SSP letter |   |
| 2026-10-12 22:00 | DUE: SSP's second test starts unless moved. | From letter | SSP letter; deploy\_history.txt |   |
| 2026-10-13 | DUE: servers and WAF nodes delete their logs for Monday 10/5. | From runbook | Runbook section 2 (rotate 7, no archive) |   |
| 2026-10-13 03:00 | DUE: nightly sync. Puts the planted file back if it is removed from one server only. | From runbook | Runbook section 4 |   |

**Sheet: Accounts**

| Accounts and systems affected |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| All part of INC-1. Nothing here has been reset or changed yet. |   |   |   |   |   |   |
| Account | User name / address | How it is affected | Detail | First affected (CT) | What it needs | Standing |
| Staff | tsalazar (Terry Salazar) | Session taken over | No attacker sign-in. The live session that began Fri 10/9 8:04 AM was used from 104.223.97.55 Sun 10/11 and today. 113 requests. | 2026-10-11 19:31 | End the session itself; it lasts 14 days from last use and a password change does not end it. Then new password and MFA. | Confirmed (how it was obtained: likely from the session store) |
| 20108 | quaillanding.drm | Opened by attacker | Statement page, 3 invoices | 2026-10-06 03:41 | New password, MFA on | Confirmed |
| 20241 | lonefarm.mgr | Opened by attacker | Statement page, 4 invoices | 2026-10-07 23:39 | New password, MFA on | Confirmed |
| 20398 | oldfield.orders | Opened by attacker | Statement page, 2 invoices | 2026-10-08 02:47 | New password, MFA on | Confirmed |
| 20409 | willowfork.desk | Opened by attacker | Account page | 2026-10-07 02:39 | New password, MFA on | Confirmed |
| 20417 | foxhollow.office | Opened by attacker | Account page. Used for all 10 uploads, including the one that got through. Entered 4 times | 2026-10-07 00:31 | New password, MFA on | Confirmed |
| 20671 | elmcreek.drm | Opened by attacker | Account page | 2026-10-09 00:07 | New password, MFA on | Confirmed |
| 20733 | briarfarm.orders | Opened by attacker | Account page. Ship-to changed, 2 ketamine orders refused, SO-1183259 placed. Entered 2 times | 2026-10-07 23:32 | New password, MFA on, ship-to put back | Confirmed |
| 20119 | foxhill.desk | Password known, not opened | MFA code never entered | 2026-10-08 00:12 | New password | Confirmed |
| 20249 | birchrun.front | Password known, not opened | MFA code never entered | 2026-10-07 01:46 | New password | Confirmed |
| 20318 | libertystation.desk | Password known, not opened | MFA code never entered | 2026-10-06 23:23 | New password | Confirmed |
| 20601 | bluepoint.desk | Password known, not opened | MFA code never entered | 2026-10-09 01:00 | New password | Confirmed |
| 20588 | claystation.office | Changed through the staff session | Ship-to changed and SO-1183595 placed (60 ketamine). Also exported | 2026-10-11 20:29 | Stop the order, put the ship-to back. Clinic password not known to be exposed | Confirmed |
| 20341 | millhollow.office | Changed through the staff session | Ship-to changed and SO-1183599 placed (45 ketamine). Also exported | 2026-10-12 04:45 | Stop the order, put the ship-to back. Clinic password not known to be exposed | Confirmed |
| 71 clinics | see Exports sheet | Full export taken | Contacts, state license and DEA registration numbers, ship-to addresses, 24 months of orders | 2026-10-11 19:38 | Security decides on notification | Confirmed |
| 8 clinics | see Exports sheet | Export asked for, timed out | Every response was a 10-second timeout of 1,312 bytes | 2026-10-11 19:38 | Treat as at risk | Not delivered, as far as the logs show |
| All clinics (about 650) |   | Contact list viewed | Clinic name, contact, phone, email, city | 2026-10-11 19:31 | Security decides on notification | Confirmed |
| web-1 | 10.20.2.21 | Attacker can run commands | Planted file arrived 3:00 AM Sun by the nightly sync; first used 7:02 PM Sun, last used 4:39 AM today | 2026-10-11 19:02 | Snapshot with memory, then rebuild | Confirmed |
| web-2 | 10.20.2.22 | Attacker can run commands | Planted file uploaded 11:17 PM Sat; first used 11:18 PM, last used 7:22 PM Sun. 18.7 MB taken | 2026-10-10 23:17 | Snapshot with memory, copy logs, then rebuild | Confirmed |
| Keys in .env | on both web servers | Exposed | Database login, Redis password, APP\_KEY, courier API key, card gateway key, mail relay login | 2026-10-10 23:19 | Reissue all six, onto clean servers only | Exposed: confirmed. Used: likely for the session store, unknown for the rest |

**Sheet: Exports**

| Account exports by the attacker, Sunday 10/11 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| One row per clinic. Counts are formulas on the Attacker requests sheet. Each export holds contacts, state license and DEA registration numbers, ship-to addresses and 24 months of orders. |   |   |   |   |   |   |
| Account | Times asked | Times delivered | Bytes each | Status | First asked (CT) | Log lines |
| 20764 | 1 | 1 | 115130 | TAKEN | 2026-10-11 19:38 | web-1 line 4727 |
| 20601 | 2 | 2 | 28486 | TAKEN | 2026-10-11 19:39 | web-2 line 4737; web-1 line 4763 |
| 20145 | 2 | 2 | 18283 | TAKEN | 2026-10-11 19:39 | web-2 line 4738; web-2 line 4777 |
| 20451 | 1 | 1 | 197286 | TAKEN | 2026-10-11 19:39 | web-1 line 4729 |
| 20372 | 1 | 1 | 239339 | TAKEN | 2026-10-11 19:40 | web-2 line 4739 |
| 20391 | 2 | 2 | 168498 | TAKEN | 2026-10-11 19:40 | web-2 line 4740; web-1 line 4766 |
| 20341 | 1 | 1 | 183406 | TAKEN | 2026-10-11 19:41 | web-2 line 4742 |
| 20365 | 1 | 1 | 66278 | TAKEN | 2026-10-11 19:42 | web-1 line 4730 |
| 20222 | 1 | 1 | 146500 | TAKEN | 2026-10-11 19:42 | web-1 line 4731 |
| 20202 | 1 | 1 | 108943 | TAKEN | 2026-10-11 19:43 | web-1 line 4732 |
| 20592 | 2 | 1 | 62891 | TAKEN | 2026-10-11 19:43 | web-1 line 4733; web-2 line 4744 |
| 20789 | 1 | 1 | 207213 | TAKEN | 2026-10-11 19:44 | web-2 line 4745 |
| 20709 | 1 | 1 | 205770 | TAKEN | 2026-10-11 19:45 | web-1 line 4734 |
| 20374 | 1 | 1 | 161255 | TAKEN | 2026-10-11 19:45 | web-1 line 4735 |
| 20673 | 1 | 1 | 45044 | TAKEN | 2026-10-11 19:46 | web-1 line 4736 |
| 20192 | 1 | 1 | 122375 | TAKEN | 2026-10-11 19:46 | web-1 line 4737 |
| 20175 | 1 | 1 | 175556 | TAKEN | 2026-10-11 19:46 | web-1 line 4738 |
| 20380 | 1 | 1 | 173163 | TAKEN | 2026-10-11 19:47 | web-2 line 4746 |
| 20706 | 2 | 2 | 219109 | TAKEN | 2026-10-11 19:47 | web-2 line 4747; web-2 line 4754 |
| 20244 | 2 | 2 | 227427 | TAKEN | 2026-10-11 19:48 | web-1 line 4740; web-2 line 4762 |
| 20118 | 1 | 1 | 105602 | TAKEN | 2026-10-11 19:48 | web-2 line 4749 |
| 20545 | 2 | 2 | 221858 | TAKEN | 2026-10-11 19:49 | web-1 line 4741; web-2 line 4774 |
| 20511 | 1 | 1 | 31391 | TAKEN | 2026-10-11 19:49 | web-1 line 4742 |
| 20223 | 1 | 1 | 136264 | TAKEN | 2026-10-11 19:50 | web-2 line 4753 |
| 20685 | 1 | 1 | 226332 | TAKEN | 2026-10-11 19:51 | web-1 line 4743 |
| 20664 | 1 | 1 | 41982 | TAKEN | 2026-10-11 19:51 | web-2 line 4755 |
| 20649 | 1 | 1 | 223787 | TAKEN | 2026-10-11 19:51 | web-2 line 4756 |
| 20721 | 1 | 1 | 206252 | TAKEN | 2026-10-11 19:52 | web-1 line 4744 |
| 20488 | 1 | 1 | 179962 | TAKEN | 2026-10-11 19:52 | web-1 line 4745 |
| 20619 | 1 | 1 | 57681 | TAKEN | 2026-10-11 19:53 | web-2 line 4757 |
| 20425 | 1 | 1 | 133596 | TAKEN | 2026-10-11 19:54 | web-2 line 4758 |
| 20119 | 1 | 1 | 183106 | TAKEN | 2026-10-11 19:54 | web-1 line 4747 |
| 20568 | 1 | 1 | 69348 | TAKEN | 2026-10-11 19:55 | web-1 line 4748 |
| 20616 | 1 | 1 | 222733 | TAKEN | 2026-10-11 19:55 | web-1 line 4750 |
| 20300 | 1 | 1 | 55169 | TAKEN | 2026-10-11 19:56 | web-2 line 4759 |
| 20317 | 1 | 1 | 84478 | TAKEN | 2026-10-11 19:56 | web-1 line 4751 |
| 20213 | 1 | 1 | 209693 | TAKEN | 2026-10-11 19:56 | web-2 line 4760 |
| 20516 | 2 | 1 | 205414 | TAKEN | 2026-10-11 19:57 | web-2 line 4761; web-1 line 4752 |
| 20590 | 2 | 1 | 212068 | TAKEN | 2026-10-11 19:58 | web-2 line 4763; web-1 line 4753 |
| 20713 | 1 | 1 | 73712 | TAKEN | 2026-10-11 19:59 | web-1 line 4754 |
| 20304 | 1 | 1 | 138536 | TAKEN | 2026-10-11 19:59 | web-2 line 4764 |
| 20654 | 1 | 1 | 188008 | TAKEN | 2026-10-11 19:59 | web-1 line 4755 |
| 20693 | 1 | 1 | 29299 | TAKEN | 2026-10-11 20:00 | web-2 line 4765 |
| 20134 | 1 | 1 | 238312 | TAKEN | 2026-10-11 20:00 | web-2 line 4766 |
| 20787 | 1 | 1 | 225585 | TAKEN | 2026-10-11 20:01 | web-2 line 4767 |
| 20381 | 1 | 1 | 179032 | TAKEN | 2026-10-11 20:01 | web-2 line 4768 |
| 20272 | 2 | 2 | 150765 | TAKEN | 2026-10-11 20:02 | web-2 line 4769; web-1 line 4757 |
| 20268 | 2 | 2 | 192174 | TAKEN | 2026-10-11 20:03 | web-2 line 4770; web-2 line 4786 |
| 20774 | 2 | 2 | 80954 | TAKEN | 2026-10-11 20:04 | web-2 line 4771; web-1 line 4768 |
| 20465 | 1 | 1 | 185558 | TAKEN | 2026-10-11 20:04 | web-1 line 4758 |
| 20588 | 2 | 2 | 66523 | TAKEN | 2026-10-11 20:04 | web-1 line 4759; web-1 line 4760 |
| 20285 | 1 | 1 | 58191 | TAKEN | 2026-10-11 20:05 | web-2 line 4772 |
| 20758 | 1 | 1 | 117297 | TAKEN | 2026-10-11 20:06 | web-2 line 4773 |
| 20446 | 1 | 1 | 199270 | TAKEN | 2026-10-11 20:07 | web-1 line 4761 |
| 20612 | 1 | 1 | 51080 | TAKEN | 2026-10-11 20:07 | web-2 line 4775 |
| 20255 | 1 | 1 | 133962 | TAKEN | 2026-10-11 20:08 | web-1 line 4762 |
| 20367 | 1 | 1 | 234851 | TAKEN | 2026-10-11 20:09 | web-1 line 4764 |

… (22 more rows in the original file)

**Sheet: Orders**

| Orders touched by the attacker |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| The new ship-to addresses are not in the logs. |   |   |   |   |   |   |   |   |   |
| Order | Account | Placed (CT) | Item | Quantity | Controlled | Ship-to | Result | Where it stands | Log lines |
| SO-1183595 | 20588 | 2026-10-11 20:30 | KETAMINE-100MG-10ML | 60 | Yes | Changed with staff override | Accepted | Leaves today, 5:30 PM courier. STOP. | web-1\_access.log line 4778; web-2\_access.log line 4790; web-1\_access.log line 4779 |
| SO-1183599 | 20341 | 2026-10-12 04:47 | KETAMINE-100MG-10ML | 45 | Yes | Changed with staff override | Accepted | Leaves today, 5:30 PM courier. STOP. | web-2\_access.log line 4810; web-1\_access.log line 4801; web-2\_access.log line 4811 |
| SO-1183259 | 20733 | 2026-10-08 21:56 | FLURALANER-500MG-10CT | 36 | No | Changed by attacker 9:45 PM | Accepted | Due out Fri 10/9 on the 6:15 PM carrier. TRACE. | web-2\_access.log line 3405; web-1\_access.log line 3504; web-1\_access.log line 3505 |
| (no number) | 20733 | 2026-10-08 21:48 | KETAMINE-100MG-10ML | 24 | Yes | Changed by attacker 9:45 PM | Refused twice (409) | Nothing to stop. | web-1\_access.log line 3500; web-1\_access.log line 3501; web-2\_access.log line 3404 |
| SO-1183379 | 20512 | 2026-10-09 13:23 | BUPRENORPHINE-03MG-1ML | 5 | Yes | Staff override | Accepted | Terry's own work, office address and usual computer, two days before the takeover. Not part of the incident. | web-1\_access.log line 4071; web-1\_access.log line 4078 |
| Invoices and statements the attacker opened |   |   |   |   |   |   |   |   |   |
| Account | Opened (CT) | Document | Bytes | From | Log line |   |   |   |   |
| 20108 | 2026-10-06 03:41 | Statement page | 14745 | 94.131.108.46 | web-1 line 972 |   |   |   |   |
| 20108 | 2026-10-06 03:41 | INV-607685.pdf | 66090 | 94.131.108.46 | web-1 line 973 |   |   |   |   |
| 20108 | 2026-10-06 03:41 | INV-611776.pdf | 72168 | 94.131.108.46 | web-1 line 974 |   |   |   |   |
| 20108 | 2026-10-06 03:41 | INV-608996.pdf | 136095 | 94.131.108.46 | web-1 line 975 |   |   |   |   |
| 20241 | 2026-10-07 23:39 | Statement page | 11179 | 5.181.27.140 | web-1 line 2591 |   |   |   |   |
| 20241 | 2026-10-07 23:40 | INV-611634.pdf | 117619 | 5.181.27.140 | web-1 line 2592 |   |   |   |   |
| 20241 | 2026-10-07 23:40 | INV-606192.pdf | 86742 | 5.181.27.140 | web-1 line 2593 |   |   |   |   |
| 20241 | 2026-10-07 23:40 | INV-608412.pdf | 144803 | 5.181.27.140 | web-2 line 2488 |   |   |   |   |
| 20241 | 2026-10-07 23:40 | INV-610152.pdf | 153226 | 5.181.27.140 | web-1 line 2594 |   |   |   |   |
| 20398 | 2026-10-08 02:47 | Statement page | 14865 | 5.181.27.140 | web-2 line 2575 |   |   |   |   |
| 20398 | 2026-10-08 02:47 | INV-607471.pdf | 70545 | 5.181.27.140 | web-2 line 2576 |   |   |   |   |
| 20398 | 2026-10-08 02:48 | INV-605563.pdf | 156407 | 5.181.27.140 | web-1 line 2667 |   |   |   |   |

**Sheet: Addresses**

| Addresses involved |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Block only the five marked ATTACKER, and block them in front of the WAF, since the WAF reads the wrong address. |   |   |   |   |   |   |   |
| Address | Whose | What to do | Requests (SSP: blocked) | First seen (CT) | Last seen (CT) | What it did | How we know |
| 94.131.108.46 | ATTACKER | Block | 556 | 2026-10-05 22:10 | 2026-10-09 04:27 | Password guessing | Last address in xff on every request. Our WAF adds it from the connection itself, so the sender cannot fake it. |
| 146.70.183.22 | ATTACKER | Block | 339 | 2026-10-06 22:30 | 2026-10-10 23:17 | Password guessing, then the uploads on account 20417 | Last address in xff on every request. Our WAF adds it from the connection itself, so the sender cannot fake it. |
| 5.181.27.140 | ATTACKER | Block | 551 | 2026-10-07 21:52 | 2026-10-09 04:19 | Password guessing | Last address in xff on every request. Our WAF adds it from the connection itself, so the sender cannot fake it. |
| 172.93.201.88 | ATTACKER | Block | 24 | 2026-10-08 21:41 | 2026-10-11 01:12 | Order on account 20733, then commands on web-2 Saturday night | Last address in xff on every request. Our WAF adds it from the connection itself, so the sender cannot fake it. |
| 104.223.97.55 | ATTACKER | Block | 119 | 2026-10-11 19:02 | 2026-10-12 04:47 | Commands on both servers, then the taken-over staff session | Last address in xff on every request. Our WAF adds it from the connection itself, so the sender cannot fake it. |
| 64.79.144.18 | SSP tester | Leave until Security decides on tonight's test | 11873 | 2026-10-09 14:12 | 2026-10-11 01:19 | Penetration test SSP-2611. Also Friday 2:12 PM, outside the window | Named in SSP's letter; agent string SSP-Assess/5.1 |
| 64.79.144.19 | SSP tester | Leave until Security decides on tonight's test | 11685 | 2026-10-10 22:02 | 2026-10-11 01:20 | Penetration test SSP-2611 | Named in SSP's letter; agent string SSP-Assess/5.1 |
| 127.0.0.1 | SSP tester, claimed | Nothing to block | 1891 | 2026-10-10 22:02 | 2026-10-11 01:17 | Made-up address sent by SSP's scan | xff shows 127.0.0.1 followed by an SSP address |
| 74.202.118.30 | Our office | DO NOT BLOCK | 271 |   |   | Genuine staff traffic all week. The attacker claimed this address for the stolen session to get into the staff pages | Genuine: single address in xff. Attacker: "74.202.118.30, 104.223.97.55" |
| 10.20.4.15 | Claimed by attacker | DO NOT BLOCK | 24 | 2026-10-06 02:45 | 2026-10-09 03:51 | 24 password guesses claimed this internal address | xff shows it followed by an attacker address |
| 50.207.88.14 | Clinic group proxy (hcap) | DO NOT BLOCK | 337 | 2026-10-05 07:40 | 2026-10-08 08:43 | 22 clinic users ordering normally; proxy passes on their 10.44.x.x addresses | xff; normal sign-ins and orders |
| 174.16.24.44 | Clinic 20266 | DO NOT BLOCK | 402 | 2026-10-06 16:38 | 2026-10-12 05:55 | PimsBridge order sync failing on an old password | Same address the clinic changed its password from |
| All other addresses | Internet scanners | No action |   |   |   | 34 addresses probing for files we do not have; all blocked at the WAF | waf\_events.csv, rules 930130, 932100, 920350 |

**Sheet: Do not block**

| Made-up addresses that belong to real clinics |   |   |   |
|---|---|---|---|
| The attacker claimed 1,404 different addresses. These are the ones that clinics also used normally this week. Blocking what the SIEM shows would cut them off. |   |   |   |
| Address | Times attacker claimed it | Times used normally | Clinic accounts seen there |
| 12.207.249.105 | 1 | 5 | 20235 |
| 23.69.252.10 | 1 | 8 | 20165 |
| 24.83.126.83 | 1 | 3 | 20694 |
| 24.235.141.240 | 1 | 14 | 20710 |
| 45.195.106.248 | 2 | 14 | 20130 |
| 47.107.52.89 | 1 | 9 | 20492 |
| 50.31.53.127 | 1 | 12 | 20511 |
| 50.51.115.178 | 1 | 13 | 20315 |
| 50.218.25.156 | 1 | 14 | 20362 |
| 63.44.110.131 | 1 | 13 | 20455 |
| 63.75.115.191 | 1 | 20 | 20692 |
| 64.69.79.229 | 1 | 4 | 20294 |
| 64.101.185.76 | 1 | 15 | 20517 |
| 64.139.209.73 | 1 | 11 | 20606 |
| 64.216.102.122 | 1 | 15 | 20418 |
| 64.226.121.2 | 1 | 13 | 20704 |
| 66.16.174.74 | 1 | 15 | 20327 |
| 66.141.17.12 | 2 | 26 | 20477 |
| 67.48.64.183 | 1 | 4 | 20729 |
| 67.171.185.44 | 1 | 10 | 20540 |
| 67.179.174.91 | 2 | 23 | 20712 |
| 69.29.232.199 | 1 | 11 | 20386 |
| 69.148.195.19 | 1 | 13 | 20470 |
| 69.150.54.201 | 1 | 5 | 20255 |
| 71.69.108.129 | 1 | 15 | 20512 |
| 71.142.215.172 | 1 | 12 | 20602 |
| 72.241.59.47 | 1 | 28 | 20580 |
| 73.38.84.247 | 1 | 9 | 20268 |
| 73.61.18.111 | 1 | 17 | 20102 |
| 73.73.198.220 | 1 | 18 | 20413 |
| 73.75.123.196 | 1 | 16 | 20335 |
| 73.79.234.148 | 1 | 15 | 20650 |
| 73.241.142.113 | 1 | 34 | 20750 |
| 73.242.173.154 | 1 | 5 | 20151 |
| 74.104.65.52 | 1 | 27 | 20610 |
| 74.151.14.32 | 1 | 11 | 20523 |
| 74.234.96.207 | 2 | 6 | 20198 |
| 75.116.24.33 | 1 | 19 | 20690 |
| 75.194.199.156 | 1 | 21 | 20595 |
| 75.201.71.102 | 1 | 19 | 20384 |
| 75.229.196.4 | 1 | 21 | 20496 |
| 76.39.89.134 | 1 | 10 | 20748 |
| 96.32.192.243 | 1 | 9 | 20330 |
| 97.181.240.8 | 1 | 5 | 20273 |
| 97.246.22.95 | 1 | 5 | 20356 |
| 98.63.23.116 | 1 | 7 | 20545 |
| 98.132.204.113 | 1 | 6 | 20414 |
| 98.144.68.131 | 1 | 10 | 20713 |
| 99.55.195.45 | 1 | 12 | 20212 |
| 99.69.80.151 | 1 | 13 | 20662 |
| 99.137.21.62 | 1 | 5 | 20467 |
| 104.37.208.99 | 1 | 26 | 20687 |
| 107.26.51.15 | 2 | 7 | 20478 |
| 107.85.47.36 | 1 | 8 | 20237 |
| 107.97.202.105 | 1 | 19 | 20565 |
| 107.154.187.86 | 1 | 6 | 20404 |
| 108.88.233.18 | 1 | 8 | 20275 |

… (29 more rows in the original file)

**Sheet: WAF overload**

| waf-2 during the scan, Saturday 10/10 to Sunday 10/11 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| The malicious upload passed through waf-2 at 11:17:25 PM. waf-1 checked everything it received. Source: waf\_health.csv. |   |   |   |   |   |   |   |   |   |
| Five minutes from (CT) | waf-2 received | waf-2 checked | Passed unchecked | Share unchecked | Slowest 1% (ms, limit 75) | waf-2 CPU % | waf-1 received | waf-1 checked | Requests a second, both |
| 2026-10-10 22:30 | 993 | 993 | 0 | 0 | 19.3 | 21.6 | 1388 | 1388 | 7.9367 |
| 2026-10-10 22:35 | 12663 | 7432 | 5231 | 0.4131 | 75 | 99.5 | 12267 | 12267 | 83.1 |
| 2026-10-10 22:40 | 12271 | 7202 | 5069 | 0.4131 | 75 | 99.3 | 12153 | 12153 | 81.4133 |
| 2026-10-10 22:45 | 12688 | 7658 | 5030 | 0.3964 | 75 | 98.9 | 12316 | 12316 | 83.3467 |
| 2026-10-10 22:50 | 12366 | 7527 | 4839 | 0.3913 | 75 | 99.1 | 12199 | 12199 | 81.8833 |
| 2026-10-10 22:55 | 12816 | 7463 | 5353 | 0.4177 | 75 | 99.4 | 11883 | 11883 | 82.33 |
| 2026-10-10 23:00 | 12694 | 7064 | 5630 | 0.4435 | 75 | 99.2 | 11679 | 11679 | 81.2433 |
| 2026-10-10 23:05 | 12629 | 7240 | 5389 | 0.4267 | 75 | 98.9 | 12355 | 12355 | 83.28 |
| 2026-10-10 23:10 | 12762 | 7165 | 5597 | 0.4386 | 75 | 98.5 | 11943 | 11943 | 82.35 |
| 2026-10-10 23:15 | 12538 | 7417 | 5121 | 0.4084 | 75 | 98.8 | 11766 | 11766 | 81.0133 |
| 2026-10-10 23:20 | 12526 | 7103 | 5423 | 0.4329 | 75 | 98.5 | 12112 | 12112 | 82.1267 |
| 2026-10-10 23:25 | 11805 | 7218 | 4587 | 0.3886 | 75 | 99.5 | 11967 | 11967 | 79.24 |
| 2026-10-10 23:30 | 11846 | 7494 | 4352 | 0.3674 | 75 | 99.2 | 11975 | 11975 | 79.4033 |
| 2026-10-10 23:35 | 11768 | 7406 | 4362 | 0.3707 | 75 | 99.6 | 11967 | 11967 | 79.1167 |
| 2026-10-10 23:40 | 12869 | 7501 | 5368 | 0.4171 | 75 | 99.7 | 12726 | 12726 | 85.3167 |
| 2026-10-10 23:45 | 12497 | 7362 | 5135 | 0.4109 | 75 | 99.6 | 12325 | 12325 | 82.74 |
| 2026-10-10 23:50 | 12554 | 7586 | 4968 | 0.3957 | 75 | 99.9 | 12181 | 12181 | 82.45 |
| 2026-10-10 23:55 | 12068 | 7520 | 4548 | 0.3769 | 75 | 99 | 12960 | 12960 | 83.4267 |
| 2026-10-11 | 12643 | 7414 | 5229 | 0.4136 | 75 | 99.4 | 12912 | 12912 | 85.1833 |
| 2026-10-11 00:05 | 12720 | 7571 | 5149 | 0.4048 | 75 | 99.9 | 12820 | 12820 | 85.1333 |
| 2026-10-11 00:10 | 12609 | 7173 | 5436 | 0.4311 | 75 | 98.9 | 12321 | 12321 | 83.1 |
| 2026-10-11 00:15 | 12226 | 7338 | 4888 | 0.3998 | 75 | 99.5 | 12472 | 12472 | 82.3267 |
| 2026-10-11 00:20 | 11741 | 7312 | 4429 | 0.3772 | 75 | 99 | 12658 | 12658 | 81.33 |
| 2026-10-11 00:25 | 12798 | 7650 | 5148 | 0.4023 | 75 | 99.3 | 11774 | 11774 | 81.9067 |
| 2026-10-11 00:30 | 12489 | 7647 | 4842 | 0.3877 | 75 | 99.8 | 11782 | 11782 | 80.9033 |
| 2026-10-11 00:35 | 12742 | 7246 | 5496 | 0.4313 | 75 | 98.6 | 11981 | 11981 | 82.41 |
| 2026-10-11 00:40 | 12874 | 7647 | 5227 | 0.406 | 75 | 98.8 | 12834 | 12834 | 85.6933 |
| 2026-10-11 00:45 | 12875 | 7192 | 5683 | 0.4414 | 75 | 99.9 | 11979 | 11979 | 82.8467 |
| 2026-10-11 00:50 | 12497 | 7427 | 5070 | 0.4057 | 75 | 99 | 12022 | 12022 | 81.73 |
| 2026-10-11 00:55 | 12395 | 7537 | 4858 | 0.3919 | 75 | 99.9 | 12806 | 12806 | 84.0033 |
| 2026-10-11 01:00 | 12855 | 7544 | 5311 | 0.4131 | 75 | 99.3 | 12570 | 12570 | 84.75 |
| 2026-10-11 01:05 | 12110 | 7422 | 4688 | 0.3871 | 75 | 98.9 | 11894 | 11894 | 80.0133 |
| 2026-10-11 01:10 | 12662 | 7691 | 4971 | 0.3926 | 75 | 99.8 | 12584 | 12584 | 84.1533 |
| 2026-10-11 01:15 | 12269 | 7113 | 5156 | 0.4202 | 75 | 99 | 12733 | 12733 | 83.34 |
| 2026-10-11 01:20 | 604 | 604 | 0 | 0 | 8.9 | 5.4 | 658 | 658 | 4.2067 |

**Sheet: Other findings**

| Other findings |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Causes behind INC-1 that need a lasting fix, and separate matters that did not belong in the notice. |   |   |   |   |   |   |
| No. | Finding | Kind | What was seen | Fix | Suggested owner | Alerts / where |
| F-1 | Order sync at clinic 20266 is broken | FAULT | PimsBridge has failed every sign-in since Tue 10/6 4:55 PM, 400 times, 15 minutes after the clinic changed its own password. Orders entered at the clinic are probably not reaching us. | Clinic puts the new password into PimsBridge. Security to clear the call first, since contact with clinics is on hold. | Account Services | PA-26453, 26477, 26501, 26529, 26543, 26597 |
| F-2 | web-2 clock is 8 min 20 s slow | FAULT | Since the move to kc-esx4 on Thu 10/8 at 2:14 AM. It made the malicious upload look as if it fell inside the release window. web-2 times are corrected throughout this workbook. | Fix time sync on the rebuilt web-2. Check time after every host move. | Jorge Jensen | PA-26591 |
| F-3 | web-2 log agent has stalled | FAULT | Nothing sent since Sat 11:24 PM; 10,834 records dropped by 5:30 AM today. Every SIEM count since then shows web-1 only. | Copy web-2 logs first, then restart the agent on the rebuilt server. Alert on a silent agent. | Jorge Jensen | PA-26589 |
| F-4 | WAF believes the address the visitor claims | FAULT | client\_ip\_source and client\_ip\_position take the first address in the request header. It defeats the sign-in limit and the office-only rule on staff pages. | Use the connecting address. Then recheck the office-only rule and the hcap proxy. | Jorge Jensen | Cause of INC-1; in the notice |
| F-5 | waf-2 is undersized and fails open | FAULT | 2 workers against 4 on waf-1 since the 9/22 rebuild, and on\_timeout is pass. 167,583 requests passed unchecked on Saturday. | 4 workers; on\_timeout block. | Jorge Jensen | PA-26577, 26579; in the notice |
| F-6 | License upload accepts program files | FAULT | The portal keeps whatever file extension it is given, saves it in a web folder, and the server runs it. | Accept PDF and image types only; never run code from uploads. Links to licenses also open without signing in. | Elizabeth Tidwell | Cause of INC-1; in the notice |
| F-7 | SSP went over its agreed limits | AUTHORIZED TEST | The scan ran at about 80 requests a second against an agreed 40. SSP also sent 34 requests on Fri 10/9 at 2:12 PM, outside the window. | Take up with SSP when moving tonight's test. Ask for their request record to match. | Justin Okafor | PA-26534, 26577 |
| F-8 | A clinic password is sitting in the sign-in log | Account risk | On Wed 10/7 at 9:14 AM someone at the address used by account 20537 typed what looks like a password into the user name box. The log, and so the SIEM, holds it in clear. Not repeated here. | Reset the password on 20537 after Security clears contact. Mask unknown user names in the log. | Help desk; Elizabeth Tidwell | portal\_auth.log line 1418 |
| F-9 | Attacks with no alert | Detection gap | 20108, 20241, 20417 and 20671 were opened by the attacker with no "new address" alert. The guessing alerts auto-closed four nights running because no one address passed five. | Alert on total failures, not failures per address. Do not auto-close on change window or per-address count alone. | Jorge Jensen | PA-26435, 26462, 26493, 26522, 26591 |
| F-10 | Order notes trip the SQL rule | Rule to tune | Three clinics had an order submission blocked by the wording of the order note. The log does not show whether they got the order in afterwards. | Tune rule 942100 for the order\_note field. | Jorge Jensen | PA-26423, 26489, 26510 |
| F-11 | 13 invoice numbers opened by two different clinics | To check | An invoice should belong to one clinic. File sizes differ between the two, so this may be how invoices are numbered. Not tied to the attacker, apart from INV-607471, which the attacker opened from inside account 20398. | Check that an invoice link only opens for the clinic it belongs to. | Elizabeth Tidwell | INV-604102, 605086, 605167, 605284, 607039, 607471, 607492, 607594, 608731, 610677, 611044, 611232, 611665 |

**Sheet: Attacker requests**

| Every request from the five attacker addresses |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Session IDs are left out on purpose: one of them is still live. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time (CT, corrected) | Time as logged | Server | Line | Real source | Address claimed | Method | Path | Status | Bytes | Seconds | Request ID | Account | User | Step | Result |
| 2026-10-05 22:10 | 2026-10-05 22:10 | web-2 | 709 | 94.131.108.46 | 47.164.203.24 | POST | /login | 200 | 4917 | 0.128 | b5ecfe9a7a3e | no such user | tlopez156 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 22:12 | 2026-10-05 22:12 | web-1 | 850 | 94.131.108.46 | 63.61.117.22 | POST | /login | 200 | 4919 | 0.321 | e5b8e0cc6abe | no such user | mkelly493 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 22:13 | 2026-10-05 22:13 | web-2 | 710 | 94.131.108.46 | 98.132.204.113 | POST | /login | 200 | 4919 | 0.436 | 46b731fe16d9 | no such user | clinic298 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 22:13 | 2026-10-05 22:13 | web-2 | 711 | 94.131.108.46 | 192.168.4.10 | POST | /login | 200 | 4949 | 0.208 | f83c9e7df93e | no such user | orders7 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 22:19 | 2026-10-05 22:19 | web-2 | 712 | 94.131.108.46 | 136.92.130.22 | POST | /login | 200 | 4950 | 0.193 | 6871344a153c | no such user | pharmacy520 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 22:22 | 2026-10-05 22:22 | web-2 | 713 | 94.131.108.46 | 108.88.233.18 | POST | /login | 200 | 4924 | 0.11 | 9aa8164de762 | no such user | pking683 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 22:22 | 2026-10-05 22:22 | web-1 | 851 | 94.131.108.46 | 45.91.210.18 | POST | /login | 200 | 4958 | 0.136 | c93693933aff | no such user | clinic739 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 22:22 | 2026-10-05 22:22 | web-2 | 714 | 94.131.108.46 | 206.29.147.162 | POST | /login | 200 | 4952 | 0.148 | 23317b9aa42e | no such user | rjones122 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 22:26 | 2026-10-05 22:26 | web-1 | 852 | 94.131.108.46 | 162.43.243.95 | POST | /login | 200 | 4915 | 0.057 | ca2ad1fc94fb | no such user | kwhite304 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 22:26 | 2026-10-05 22:26 | web-2 | 715 | 94.131.108.46 | 162.159.160.171 | POST | /login | 200 | 4925 | 0.327 | 1e0558f9070f | no such user | lhall217 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 22:26 | 2026-10-05 22:26 | web-2 | 716 | 94.131.108.46 | 108.161.8.128 | POST | /login | 200 | 4919 | 0.093 | b88603d657f4 | no such user | sgreen303 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 22:29 | 2026-10-05 22:29 | web-2 | 717 | 94.131.108.46 | 50.171.61.15 | POST | /login | 200 | 4914 | 0.176 | 75546d4ad7d1 | no such user | drbrown324 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 22:29 | 2026-10-05 22:29 | web-2 | 718 | 94.131.108.46 | 72.137.90.234 | POST | /login | 200 | 4946 | 0.34 | 866d2efe85ed | no such user | drbrown677 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 22:30 | 2026-10-05 22:30 | web-2 | 719 | 94.131.108.46 | 69.102.172.10 | POST | /login | 200 | 4939 | 0.215 | f77854c224f3 | no such user | nyoung504 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 22:32 | 2026-10-05 22:32 | web-2 | 720 | 94.131.108.46 | 207.77.242.195 | POST | /login | 200 | 4955 | 0.392 | 5ea93a01273a | no such user | dlee361 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 22:34 | 2026-10-05 22:34 | web-1 | 853 | 94.131.108.46 | 99.61.105.124 | POST | /login | 200 | 4914 | 0.196 | 9da3b364f089 | no such user | frontdesk734 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 22:38 | 2026-10-05 22:38 | web-2 | 721 | 94.131.108.46 | 45.47.161.35 | POST | /login | 200 | 4911 | 0.195 | b629871700f7 | 20727 | hickorygate.desk | Password guessing | wrong (bad\_password) |
| 2026-10-05 22:44 | 2026-10-05 22:44 | web-1 | 854 | 94.131.108.46 | 209.27.89.133 | POST | /login | 200 | 4953 | 0.311 | 222bb3f471cf | no such user | tlopez707 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 22:45 | 2026-10-05 22:45 | web-2 | 722 | 94.131.108.46 | 204.190.206.218 | POST | /login | 200 | 4945 | 0.156 | ad0b752dcb3b | no such user | amiller568 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 22:47 | 2026-10-05 22:47 | web-1 | 855 | 94.131.108.46 | 199.230.37.25 | POST | /login | 200 | 4943 | 0.074 | ae59a4a444a3 | no such user | clinic262 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 22:48 | 2026-10-05 22:48 | web-2 | 723 | 94.131.108.46 | 68.117.100.87 | POST | /login | 200 | 4931 | 0.262 | e44e69cc6c40 | 20451 | hcap.mo03 | Password guessing | wrong (bad\_password) |
| 2026-10-05 22:50 | 2026-10-05 22:50 | web-2 | 724 | 94.131.108.46 | 108.43.84.92 | POST | /login | 200 | 4919 | 0.237 | b91dced6faf3 | no such user | drbrown230 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 22:52 | 2026-10-05 22:52 | web-2 | 725 | 94.131.108.46 | 69.9.63.230 | POST | /login | 200 | 4922 | 0.175 | 59923e793465 | no such user | cwright613 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 22:52 | 2026-10-05 22:52 | web-1 | 856 | 94.131.108.46 | 136.218.72.248 | POST | /login | 200 | 4921 | 0.104 | 644596d64d54 | no such user | lhall326 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 22:53 | 2026-10-05 22:53 | web-1 | 857 | 94.131.108.46 | 104.34.179.89 | POST | /login | 200 | 4944 | 0.193 | 9ea05e9464aa | no such user | clinic688 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 22:53 | 2026-10-05 22:53 | web-2 | 726 | 94.131.108.46 | 162.170.96.125 | POST | /login | 200 | 4924 | 0.22 | 544db7545b0a | 20730 | southbranch.desk | Password guessing | wrong (bad\_password) |
| 2026-10-05 22:53 | 2026-10-05 22:53 | web-2 | 727 | 94.131.108.46 | 104.160.37.127 | POST | /login | 200 | 4906 | 0.219 | 7598252de966 | no such user | rjones47 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 22:53 | 2026-10-05 22:53 | web-1 | 858 | 94.131.108.46 | 162.23.211.14 | POST | /login | 200 | 4906 | 0.375 | 0957a2d82862 | no such user | cwright694 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 22:55 | 2026-10-05 22:55 | web-1 | 859 | 94.131.108.46 | 209.169.72.83 | POST | /login | 200 | 4939 | 0.34 | 9ef05388c65a | 20166 | sycamorecrossing.front | Password guessing | wrong (bad\_password) |
| 2026-10-05 22:55 | 2026-10-05 22:55 | web-1 | 860 | 94.131.108.46 | 162.212.1.50 | POST | /login | 200 | 4931 | 0.026 | 8fd2e23ea21e | 20147 | heronhill.mgr | Password guessing | wrong (bad\_password) |
| 2026-10-05 22:58 | 2026-10-05 22:58 | web-2 | 728 | 94.131.108.46 | 206.107.236.69 | POST | /login | 200 | 4936 | 0.083 | fe250c9d5c35 | no such user | mkelly379 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 22:59 | 2026-10-05 22:59 | web-2 | 729 | 94.131.108.46 | 76.171.7.239 | POST | /login | 200 | 4905 | 0.231 | 35afd401daa0 | no such user | mkelly825 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 22:59 | 2026-10-05 22:59 | web-1 | 861 | 94.131.108.46 | 74.101.147.209 | POST | /login | 200 | 4946 | 0.34 | 07cae94ea2df | no such user | amiller337 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 23:02 | 2026-10-05 23:02 | web-1 | 862 | 94.131.108.46 | 184.180.146.27 | POST | /login | 200 | 4946 | 0.338 | 5dfa9ee7cc9c | 20379 | santabluff.drm | Password guessing | wrong (bad\_password) |
| 2026-10-05 23:02 | 2026-10-05 23:02 | web-2 | 730 | 94.131.108.46 | 174.168.65.87 | POST | /login | 200 | 4935 | 0.122 | ec2313dda9b3 | no such user | rjones715 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 23:03 | 2026-10-05 23:03 | web-1 | 863 | 94.131.108.46 | 65.11.219.51 | POST | /login | 200 | 4927 | 0.384 | 853366288f4c | no such user | pking649 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 23:06 | 2026-10-05 23:06 | web-1 | 864 | 94.131.108.46 | 174.211.175.65 | POST | /login | 200 | 4952 | 0.255 | 7f799cec76e5 | no such user | drbrown907 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 23:06 | 2026-10-05 23:06 | web-1 | 865 | 94.131.108.46 | 50.20.117.154 | POST | /login | 200 | 4920 | 0.412 | 2def3f1fe164 | no such user | amiller113 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 23:09 | 2026-10-05 23:09 | web-2 | 731 | 94.131.108.46 | 174.24.230.189 | POST | /login | 200 | 4953 | 0.256 | 81db29f42cbb | no such user | jsmith267 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 23:09 | 2026-10-05 23:09 | web-2 | 732 | 94.131.108.46 | 73.85.42.170 | POST | /login | 200 | 4946 | 0.407 | 3e150e945f40 | 20637 | oldrun.tech | Password guessing | wrong (bad\_password) |
| 2026-10-05 23:10 | 2026-10-05 23:10 | web-1 | 866 | 94.131.108.46 | 63.223.138.182 | POST | /login | 200 | 4949 | 0.436 | a5988da4215c | no such user | kwhite889 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 23:10 | 2026-10-05 23:10 | web-1 | 867 | 94.131.108.46 | 45.219.28.195 | POST | /login | 200 | 4932 | 0.16 | 6013fdd7e076 | no such user | frontdesk614 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 23:11 | 2026-10-05 23:11 | web-1 | 868 | 94.131.108.46 | 71.79.245.220 | POST | /login | 200 | 4945 | 0.253 | 40107cb560ce | no such user | lhall613 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 23:15 | 2026-10-05 23:15 | web-2 | 733 | 94.131.108.46 | 70.54.3.74 | POST | /login | 200 | 4960 | 0.421 | 87dd86c8faff | 20380 | stonestation.front | Password guessing | wrong (bad\_password) |
| 2026-10-05 23:15 | 2026-10-05 23:15 | web-2 | 734 | 94.131.108.46 | 207.153.96.101 | POST | /login | 200 | 4908 | 0.416 | 1d80c9cf2d73 | no such user | tlopez595 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 23:16 | 2026-10-05 23:16 | web-1 | 869 | 94.131.108.46 | 96.210.197.235 | POST | /login | 200 | 4908 | 0.353 | 5c5e40d8c5a2 | 20452 | ridgecrossing.desk | Password guessing | wrong (bad\_password) |
| 2026-10-05 23:16 | 2026-10-05 23:16 | web-1 | 870 | 94.131.108.46 | 45.195.106.248 | POST | /login | 200 | 4936 | 0.133 | 96b598e94f54 | no such user | nyoung31 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 23:17 | 2026-10-05 23:17 | web-2 | 735 | 94.131.108.46 | 23.199.68.133 | POST | /login | 200 | 4925 | 0.048 | 8a769ba78dba | no such user | drbrown977 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 23:19 | 2026-10-05 23:19 | web-1 | 871 | 94.131.108.46 | 68.132.76.27 | POST | /login | 200 | 4915 | 0.393 | 54568e2e5ef2 | no such user | rjones377 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 23:21 | 2026-10-05 23:21 | web-1 | 872 | 94.131.108.46 | 107.109.157.154 | POST | /login | 200 | 4913 | 0.136 | 3cd45e66ae13 | no such user | clinic2 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 23:22 | 2026-10-05 23:22 | web-2 | 736 | 94.131.108.46 | 68.233.46.148 | POST | /login | 200 | 4908 | 0.128 | 76d7276eecd8 | no such user | clinic764 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 23:22 | 2026-10-05 23:22 | web-1 | 873 | 94.131.108.46 | 72.118.115.241 | POST | /login | 200 | 4939 | 0.166 | 21a99aa132f8 | 20645 | bluegrove.tech | Password guessing | wrong (bad\_password) |
| 2026-10-05 23:26 | 2026-10-05 23:26 | web-2 | 737 | 94.131.108.46 | 104.23.247.248 | POST | /login | 200 | 4939 | 0.196 | fa090594df46 | no such user | dlee183 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 23:29 | 2026-10-05 23:29 | web-2 | 738 | 94.131.108.46 | 68.100.243.253 | POST | /login | 200 | 4933 | 0.359 | 8619404f64a8 | no such user | lhall221 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 23:29 | 2026-10-05 23:29 | web-2 | 739 | 94.131.108.46 | 47.196.42.174 | POST | /login | 200 | 4915 | 0.061 | 7b435dff6b9f | no such user | nyoung667 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 23:30 | 2026-10-05 23:30 | web-2 | 740 | 94.131.108.46 | 50.44.110.232 | POST | /login | 200 | 4933 | 0.344 | 771d71ff54ea | no such user | frontdesk373 | Password guessing | wrong (unknown\_user) |
| 2026-10-05 23:32 | 2026-10-05 23:32 | web-2 | 741 | 94.131.108.46 | 162.18.169.193 | POST | /login | 200 | 4928 | 0.379 | c47dd10e561d | 20283 | heronpark.orders | Password guessing | wrong (bad\_password) |

… (1,532 more rows in the original file)

## SEC-07\_Notice\_Portal\_2026-10-12.docx

[Open the file](output/SEC-07_Notice_Portal_2026-10-12.docx) · Word document, 40 KB

SEC-07 security notice. To: Folake Adams only. From: Jessica Mejia, Web & Digital. Monday, October 12, 2026. Covers logs from Mon 10/5 to 6:00 AM today. All times Central.

#### Severity and status

**Sev 1, still going on.** Someone broke into the portal at 11:17 PM Saturday. They can run commands on both web servers and are using Terry Salazar’s staff session. They have taken full records for 71 clinics. **They have also ordered 105 units of ketamine, due to leave on today’s 5:30 PM courier.** They were last active at 4:47 AM today. Nothing has been shut off.

#### What we need from you

Each step waits for your go-ahead. Steps 1 and 2 can’t wait for Justin, who is in meetings until 4:00.

1.  **Before 4:00 PM, Ingrid Jordan (cage): stop orders SO‑1183595** (60 ketamine, account 20588) **and SO‑1183599** (45 ketamine, account 20341). Picking starts at 4:00. Once the courier has them at 5:30 she can’t stop them. Please also have her hold any other controlled portal order placed since Saturday night until the ship-to is checked outside the portal.

2.  **Now, Jorge Jensen: take the portal offline** with the WAF maintenance page, then cut web‑1 and web‑2 off the network but leave them running. I recommend this over blocking addresses or removing the planted file, because the intruder may hold the server passwords and have another way in. Clinics would have to phone orders in, 7:00 AM to 6:00 PM. Please have customer service warned; on March 3 they borrowed two people from credit to cope.

3.  **By 5:00 PM, before anything is cleaned, Jorge: snapshot both servers with memory and copy off web‑2’s logs.** web‑2 stopped sending to the SIEM at 11:24 PM Saturday. Since then the only copies are on web‑2 and in Jorge’s 6:00 AM pull.

4.  **By 6:00 PM, Jorge: end every portal session, staff and clinic.** A new password won’t end Terry’s session.

5.  **Before 8:00 PM, Justin Okafor: write to Alexander Santos at SSP** (a.santos@statelinesecuritypartners.com) to postpone tonight’s 10:00 PM test. If you haven’t reached Justin by 6:00, please write yourself. Saturday’s scan overloaded waf‑2, which let 4 in 10 requests through unchecked. The intruder’s file came in through waf‑2 during that time.

6.  **By 7:00 AM Tuesday, or the portal stays down: Jorge and Elizabeth Tidwell** rebuild both servers (about 90 minutes each). On the clean servers they replace all six keys in the settings file, make the WAF use the real address and block when it can’t check a request, and stop uploads from running as programs. The card gateway needs an hour’s notice. Help desk resets Terry’s password and MFA and the 11 clinic passwords below.

7.  **Today, you: decide who contacts Terry and the clinics, and who else is told,** including legal, and the DEA if Ingrid says it applies. Abebe Lawrence planned to ask Terry about this today; please tell him to hold off.

8.  **Today, someone in Account Services other than Terry: trace SO‑1183259,** which should have shipped Friday, and write down the three changed ship-to addresses. Put the right ones back before the portal reopens.

#### What happened

- **Mon 10/5 to Fri 10/9, overnight:** 1,420 password guesses. They got 11 clinic passwords right. MFA stopped four; seven accounts were opened.

- **Thu 9:41 PM:** in account 20733 they changed the ship-to, were refused ketamine twice, then ordered 36 fluralaner (SO‑1183259).

- **Sat 11:17 PM:** after nine blocked tries, they uploaded a program in place of a license on account 20417. Two minutes later they were running commands on web‑2. At 12:41 AM they downloaded 18.7 MB. The 3:00 AM sync copied the file to web‑1.

- **Sun 7:31 to 8:30 PM:** in Terry’s session they opened the full clinic list, exported 71 clinics, changed a ship-to and ordered 60 ketamine.

- **Today 4:39 to 4:47 AM:** they came back, changed another ship-to and ordered 45 more.

#### Systems and accounts

- **Servers:** web‑1 and web‑2, both under the intruder’s control. Their database, session store, courier, card gateway and mail keys are exposed.

- **Staff:** Terry Salazar (tsalazar), session taken over.

- **Clinics opened:** 20108, 20241, 20398, 20409, 20417, 20671, 20733. **Password known, stopped by MFA:** 20119, 20249, 20318, 20601. **Changed through Terry’s session:** 20588, 20341.

#### Where it came from

- **94.131.108.46, 5.181.27.140, 146.70.183.22:** password guessing. The last one also uploaded the file.

- **172.93.201.88:** Thursday’s order and the commands on web‑2 Saturday night.

- **104.223.97.55:** both servers and Terry’s session, Sunday and today.

Our WAF records these from the connection itself. The SIEM shows whatever address the visitor claims, which is why Terry’s session looks like our office. **Don’t block from the SIEM:** 86 of the claimed addresses are ones real clinics use. This was not SSP: the requests don’t carry their addresses or agent string.

#### What was taken or changed

- **Taken:** for 71 clinics, contacts, state license and DEA numbers, ship-to addresses and 24 months of orders. Eight more were requested but timed out. Contact details for all clinics (about 650). Nine invoices and three statement pages. The 18.7 MB, contents unknown.

- **Changed:** ship-to on 20733, 20588 and 20341; the three orders above; one planted file, lic_20417_dc12c2.phtml, on each server.

#### What has been done so far

Nothing has been blocked, reset or removed, and we have not contacted Terry or any clinic. We worked from copies of the logs. Several of these alerts were closed over the weekend as test traffic or routine work; the workbook reopens them.

#### How sure we are

- **Confirmed:** the break-in on both servers, the 71 exports and the three orders. Also that someone else used Terry’s session: it came from the same address as the commands on the servers, and not from Terry’s usual computer.

- **Likely:** one group did all of it; Terry’s session was copied off the server, since there was no new sign-in; SO‑1183259 shipped Friday.

- **Can’t tell:** what the 18.7 MB held (treat the whole database as taken), what else they did on the servers, whether they used the other keys, where the orders were headed, or whether they were here before October 5.

Log lines, the 71 clinics and all 67 alerts are in Portal_Incident_Workbook_2026-10-12.xlsx. web‑2’s clock runs 8 minutes 20 seconds slow; its times are corrected here, so its raw logs and alerts will read earlier.
