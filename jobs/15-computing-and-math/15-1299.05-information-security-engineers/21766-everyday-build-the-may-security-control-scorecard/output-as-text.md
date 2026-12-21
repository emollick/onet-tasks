# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Control\_Scorecard\_2026-05.xlsx

[Open the file](output/Control_Scorecard_2026-05.xlsx) · Excel workbook, 25 KB

**Sheet: Scorecard**

| Security Control Scorecard 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Candler Entertainment Payroll, Inc.   \|   Reporting month: May 2026   \|   Prepared for the Security Steering Committee |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Control | Indicator | Unit | Better | Target | Amber limit | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep |
| EDR-1 | Endpoint protection | Endpoints protected by EDR | % | Higher | 98 | 95 | 97.1 | 97.6 | 98.1 | 98.5 | 96.5 |   |   |   |   |
| EDR-2 | Endpoint protection | EDR agents on a supported release | % | Higher | 95 | 90 | 91.8 | 94 | 96.4 | 95.7 | 96.8 |   |   |   |   |
| VUL-1 | Vulnerability remediation | Critical findings fixed within 15 days | % | Higher | 95 | 90 | 96.4 | 92.9 | 96.8 | 94.1 | 93.5 |   |   |   |   |
| VUL-2 | Vulnerability remediation | High findings fixed within 30 days | % | Higher | 90 | 80 | 90.8 | 87.1 | 82.7 | 76.7 | 79.4 |   |   |   |   |
| VUL-3 | Vulnerability remediation | Critical and High findings past due at month end | count | Lower | 5 | 15 | 4 | 8 | 11 | 14 | 18 |   |   |   |   |
| MFA-1 | Strong authentication | Accounts covered by approved MFA | % | Higher | 99 | 97 | 95.7 | 97.3 | 98.1 | 98.5 | 99.2 |   |   |   |   |
| MFA-2 | Strong authentication | Privileged accounts with a FIDO2 key | % | Higher | 100 | 95 | 88.2 | 94.1 | 100 | 100 | 100 |   |   |   |   |
| ACC-1 | Account lifecycle | Leaver accounts disabled on time | % | Higher | 100 | 90 | 100 | 90 | 100 | 91.7 | 76.9 |   |   |   |   |
| ACC-2 | Account lifecycle | Dormant accounts | % | Lower | 1 | 3 | 3.5 | 2.7 | 1.9 | 1.6 | 2 |   |   |   |   |
| DET-1 | Detection and response | Median time to acknowledge, Critical and High | minutes | Lower | 15 | 30 | 24.3 | 19.1 | 15.8 | 13 | 10.2 |   |   |   |   |
| DET-2 | Detection and response | Median time to contain, Critical and High | hours | Lower | 4 | 8 | 6.2 | 5.1 | 4.4 | 3.6 | 2.3 |   |   |   |   |
| DET-3 | Detection and response | Alert precision (true positive share) | % | Higher | 40 | 25 | 36.4 | 41.9 | 43.2 | 42 | 32.8 |   |   |   |   |
| AWR-1 | Security awareness | Phishing simulation click rate | % | Lower | 4 | 8 | 9.4 | 7.7 | 6.2 | 5.1 | 3.4 |   |   |   |   |
| AWR-2 | Security awareness | Phishing simulation report rate | % | Higher | 50 | 35 | 31.2 | 36.4 | 43.1 | 47.4 | 51.7 |   |   |   |   |
| Control ratings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Control | Control owner |   |   |   |   | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep |
|   | Endpoint protection | Victoria Day |   |   |   |   | Partly effective | Partly effective | Effective | Effective | Partly effective |   |   |   |   |
|   | Vulnerability remediation | Adam Simmons |   |   |   |   | Effective | Partly effective | Partly effective | Partly effective | Not effective |   |   |   |   |
|   | Strong authentication | Cynthia Ford |   |   |   |   | Not effective | Not effective | Partly effective | Partly effective | Effective |   |   |   |   |
|   | Account lifecycle | Cynthia Ford |   |   |   |   | Partly effective | Partly effective | Partly effective | Partly effective | Partly effective |   |   |   |   |
|   | Detection and response | Janice Russell |   |   |   |   | Partly effective | Partly effective | Partly effective | Effective | Partly effective |   |   |   |   |
|   | Security awareness | Marilyn Park |   |   |   |   | Not effective | Partly effective | Partly effective | Partly effective | Effective |   |   |   |   |

… (more columns in the original file)

**Sheet: Definitions**

| Indicator definitions |   |   |   |   |
|---|---|---|---|---|
| Version 1.2, 16 January 2026. Owner: Marilyn Park |   |   |   |   |
| ID | Indicator | How it is calculated | Left out | Source export |
| EDR-1 | Endpoints protected by EDR | In Service laptops, desktops and servers whose EDR agent is in Prevent mode and last checked in no more than 7 days before month end, divided by all In Service laptops, desktops and servers. Where a host has more than one agent record, use the latest check-in. | Assets marked edr\_exempt. Anything not In Service. | asset\_inventory, edr\_agents |
| EDR-2 | EDR agents on a supported release | Of the endpoints counted as protected in EDR-1, the share on the current or the previous agent release at month end (see Rules tab for releases). | As EDR-1 | edr\_agents |
| VUL-1 | Critical findings fixed within 15 days | Critical findings with a due date in the month that were closed on or before the due date, divided by all Critical findings with a due date in the month. Due date = first\_seen + 15 days. Findings due in the month and still open count as missed. | Findings closed because the asset was retired. Findings with an exception in force on the due date. | vuln\_findings |
| VUL-2 | High findings fixed within 30 days | Same as VUL-1 for High findings. Due date = first\_seen + 30 days. | As VUL-1 | vuln\_findings |
| VUL-3 | Critical and High findings past due at month end | Number of Critical and High findings open at month end with a due date already passed, whatever month they fell due. | Findings with an exception in force at month end | vuln\_findings |
| MFA-1 | Accounts covered by approved MFA | Enabled Employee, Contractor and Admin accounts with at least one approved factor (Authenticator push or FIDO2 key), divided by all enabled Employee, Contractor and Admin accounts. SMS is not an approved factor. | Service, Shared mailbox and Emergency accounts | idp\_accounts |
| MFA-2 | Privileged accounts with a FIDO2 key | Enabled Employee, Contractor and Admin accounts that hold a privileged role and have a FIDO2 key, divided by all such accounts that hold a privileged role. | Service and Emergency accounts (tested separately each quarter) | idp\_accounts |
| ACC-1 | Leaver accounts disabled on time | People with a last day in the month whose account was disabled on time, divided by all people with a last day in the month. On time = within 4 hours of the separation date/time for Involuntary, within 24 hours for everything else. An account still enabled counts as late. | People who never had an account | hr\_separations, idp\_accounts |
| ACC-2 | Dormant accounts | Enabled Employee, Contractor and Admin accounts with no sign-in for more than 60 days at month end, divided by all enabled Employee, Contractor and Admin accounts. If the account has never signed in, count from the created date. | Accounts marked on\_leave, from both counts | idp\_accounts |
| DET-1 | Median time to acknowledge, Critical and High | Median minutes from created to acknowledged, for Critical and High alerts created in the month. | Duplicate and Authorized test | siem\_alerts |
| DET-2 | Median time to contain, Critical and High | Median hours from created to contained, for Critical and High true positives created in the month. | Anything not a true positive | siem\_alerts |
| DET-3 | Alert precision (true positive share) | True positives divided by true positives plus false positives, all severities, for alerts created in the month and closed by month end. | Duplicate, Authorized test and alerts still open | siem\_alerts |
| AWR-1 | Phishing simulation click rate | Recipients who clicked the link, divided by messages delivered. | Bounced messages. Clicks made by the mail gateway link scanner. | phishing\_sim |
| AWR-2 | Phishing simulation report rate | Recipients who reported the message, divided by messages delivered. A person who clicked and also reported counts in both. | Bounced messages | phishing\_sim |

**Sheet: Rules**

| Status, trend and rating rules |   |
|---|---|
| Version 1.2, 16 January 2026. Owner: Marilyn Park |   |
| Indicator status |   |
| Status | Rule |
| Green | Meets the target |
| Amber | Misses the target but is at or inside the amber limit |
| Red | Outside the amber limit |
| Trend |   |
| Trend | Rule |
| Improved / Worsened | Percentages: moved by more than 1.0 percentage point on the prior month. Times and counts: moved by more than 10% of the prior month. |
| Steady | Anything smaller |
| Control rating |   |
| Rating | Rule |
| Effective | Every indicator for the control is Green |
| Partly effective | Any Amber, or a single Red that was not Red the month before |
| Not effective | Two or more Red indicators in the month, or the same indicator Red two months running |
| Conventions |   |
| Item | Rule |
| Reporting month | Midnight to midnight Eastern. Tool exports are in UTC, HR dates are Eastern. |
| Rounding | Percentages, minutes and hours to one decimal. Set status and trend from the rounded figure. |
| First month | Scorecard started January 2026, so January has no prior month. |
| EDR agent releases (Victoria Day, last updated 12 May 2026) |   |
| Release | Released |
| 7.17 | 2026-02-10 |
| 7.18 | 2026-03-10 |
| 7.19 | 2026-04-14 |
| 7.20 | 2026-05-12 |

**Sheet: Apr Support**

| April 2026 support |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Exports taken 30 April 2026, 23:55 Eastern |   |   |   |   |   |   |   |
| ID | Indicator | Met / counted | Population | Basis | Result | Source file | Note |
| EDR-1 | Endpoints protected by EDR | 258 | 262 | Ratio | 98.5 | asset\_inventory\_2026-04-30, edr\_agents\_2026-04-30 | 4 missed: 2 no check-in for 7 days, 1 no agent, 1 Detect only |
| EDR-2 | EDR agents on a supported release | 247 | 258 | Ratio | 95.7 | edr\_agents\_2026-04-30 | Supported at month end: 7.19 and 7.18 |
| VUL-1 | Critical findings fixed within 15 days | 32 | 34 | Ratio | 94.1 | vuln\_findings\_2026-04 |   |
| VUL-2 | High findings fixed within 30 days | 69 | 90 | Ratio | 76.7 | vuln\_findings\_2026-04 | 8 of the 21 misses on payroll servers |
| VUL-3 | Critical and High findings past due at month end | 14 |   | Count | 14 | vuln\_findings\_2026-04 | 12 of 14 on payroll servers |
| MFA-1 | Accounts covered by approved MFA | 257 | 261 | Ratio | 98.5 | idp\_accounts\_2026-04-30 | 3 SMS only, 1 no factor |
| MFA-2 | Privileged accounts with a FIDO2 key | 17 | 17 | Ratio | 100 | idp\_accounts\_2026-04-30 |   |
| ACC-1 | Leaver accounts disabled on time | 11 | 12 | Ratio | 91.7 | hr\_separations\_2026-04, idp\_accounts\_2026-04-30 | 1 contractor, disabled 41 hours after end date |
| ACC-2 | Dormant accounts | 4 | 258 | Ratio | 1.6 | idp\_accounts\_2026-04-30 | 3 accounts on leave left out |
| DET-1 | Median time to acknowledge, Critical and High |   | 58 | Median | 13 | siem\_alerts\_2026-04 |   |
| DET-2 | Median time to contain, Critical and High |   | 24 | Median | 3.6 | siem\_alerts\_2026-04 |   |
| DET-3 | Alert precision (true positive share) | 63 | 150 | Ratio | 42 | siem\_alerts\_2026-04 | Impossible travel rule live from 27 April, 6 alerts |
| AWR-1 | Phishing simulation click rate | 12 | 234 | Ratio | 5.1 | phishing\_sim\_PS-2026-04 | Parcel delivery theme |
| AWR-2 | Phishing simulation report rate | 111 | 234 | Ratio | 47.4 | phishing\_sim\_PS-2026-04 |   |

**Sheet: May Support**

| May 2026 support |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Exports dated 31 May 2026, latest EDR check-in 23:54 Eastern. HR separations sheet dated 2 June 2026 |   |   |   |   |   |   |   |
| ID | Indicator | Met / counted | Population | Basis | Result | Source file | Note |
| EDR-1 | Endpoints protected by EDR | 249 | 258 | Ratio | 96.5 | asset\_inventory\_2026-05-31, edr\_agents\_2026-05-31 | 9 missed: 4 no agent, 3 no check-in for 7 days, 2 Detect only. 2 exempt servers left out |
| EDR-2 | EDR agents on a supported release | 241 | 249 | Ratio | 96.8 | edr\_agents\_2026-05-31 | Supported at month end: 7.20 and 7.19. 8 missed: 6 on 7.18, 2 on 7.17 |
| VUL-1 | Critical findings fixed within 15 days | 29 | 31 | Ratio | 93.5 | vuln\_findings\_2026-05 | Misses: CEP-PAYAPP02 and 1 laptop. 1 finding with an exception in force left out |
| VUL-2 | High findings fixed within 30 days | 81 | 102 | Ratio | 79.4 | vuln\_findings\_2026-05 | 14 of the 21 misses on payroll servers. 7 findings left out: 5 asset retired, 2 exception in force on the due date |
| VUL-3 | Critical and High findings past due at month end | 18 |   | Count | 18 | vuln\_findings\_2026-05 | 13 of 18 on payroll servers. 3 findings with an exception in force left out. CEP-RPT01 finding counted, exception expired 20 May |
| MFA-1 | Accounts covered by approved MFA | 253 | 255 | Ratio | 99.2 | idp\_accounts\_2026-05-31 | 1 SMS only, 1 no factor |
| MFA-2 | Privileged accounts with a FIDO2 key | 17 | 17 | Ratio | 100 | idp\_accounts\_2026-05-31 |   |
| ACC-1 | Leaver accounts disabled on time | 10 | 13 | Ratio | 76.9 | hr\_separations\_2026-05, idp\_accounts\_2026-05-31 | 3 contractors: 2 disabled 90 and 93 hours after end date, 1 still enabled. 1 person who never had an account left out |
| ACC-2 | Dormant accounts | 5 | 252 | Ratio | 2 | idp\_accounts\_2026-05-31 | 3 accounts on leave left out |
| DET-1 | Median time to acknowledge, Critical and High |   | 65 | Median | 10.2 | siem\_alerts\_2026-05 | 6 Duplicate and 5 Authorized test left out |
| DET-2 | Median time to contain, Critical and High |   | 29 | Median | 2.3 | siem\_alerts\_2026-05 |   |
| DET-3 | Alert precision (true positive share) | 62 | 189 | Ratio | 32.8 | siem\_alerts\_2026-05 | Impossible travel rule: 2 true and 48 false positives. 43.2% without that rule. 10 Duplicate, 5 Authorized test and 4 open alerts left out |
| AWR-1 | Phishing simulation click rate | 8 | 232 | Ratio | 3.4 | phishing\_sim\_PS-2026-05 | 6 link scanner clicks and 2 bounced messages left out |
| AWR-2 | Phishing simulation report rate | 120 | 232 | Ratio | 51.7 | phishing\_sim\_PS-2026-05 | 2 bounced messages left out |

**Sheet: Commentary**

| Monthly commentary |   |   |   |
|---|---|---|---|
| One entry per control per month, newest month first |   |   |   |
| Month | Control | Rating | Comment |
| May 2026 | Endpoint protection | Partly effective | Coverage fell from 98.5% to 96.5%, below the 98% target, with 9 of 258 endpoints missed. Four of the nine are laptops placed in service on 18 May that have no EDR agent. Three more had not checked in for over 7 days, and two run in Detect only mode: the Payroll Apps server CEP-RPT01 and the crew … |
| May 2026 | Vulnerability remediation | Not effective | High findings fixed on time rose to 79.4% but were Red for a second month, just outside the 80% amber limit, and past-due findings rose from 14 to 18, which is also Red. The six payroll servers account for 14 of the 21 late High findings and 13 of the 18 past due. Their 23 May maintenance window … |
| May 2026 | Strong authentication | Effective | Both indicators are Green, and the control is rated Effective for the first time this year. General coverage passed its 99% target at 99.2%, as accounts with only SMS fell from three to one. The other account missed was created on 20 May, has no factor registered and has never signed in. All 17 … |
| May 2026 | Account lifecycle | Partly effective | Leaver accounts disabled on time fell from 91.7% to 76.9%, the first Red month for this indicator, with 3 of 13 late. All three were contractors: two were disabled 90 and 93 hours after their end dates, within four hours of IT being told, and the third was still enabled at month end, 16 days after … |
| May 2026 | Detection and response | Partly effective | Alert precision fell from 42.0% to 32.8%, below the 40% target, which moved the control down from Effective. The impossible travel rule drove the drop: in its first full month it raised 48 false positives, all traced to studio guest Wi-Fi, mobile carrier or VPN connections, and 2 true positives, … |
| May 2026 | Security awareness | Effective | Both indicators reached target for the first time, so the control is rated Effective. Click rate fell from 5.1% to 3.4%, 8 of 232 messages delivered, and report rate rose from 47.4% to 51.7%. Production Accounting had five of the eight clicks and received 50 of the 232 messages. Three of the eight … |
| April 2026 | Endpoint protection | Effective | Coverage rose to 98.5%, with 4 of 262 endpoints missed. Supported-release share slipped slightly to 95.7% after release 7.19 came out mid-month, and is still above target. |
| April 2026 | Vulnerability remediation | Partly effective | High findings fell to 76.7% on time, the first Red month for this indicator. 8 of the 21 late findings were on the six payroll servers, which were not patched in April because of quarter-end processing. Most of the rest were laptops fixed a few days late. Past-due findings rose from 11 to 14, 12 of … |
| April 2026 | Strong authentication | Partly effective | All 17 privileged accounts hold a FIDO2 key for the second month. General coverage is 98.5%, short of target by two accounts: three still use SMS and one has no factor. |
| April 2026 | Account lifecycle | Partly effective | One of 12 leavers was late, a contractor disabled 41 hours after the end date. Dormant accounts edged down to 1.6%. |
| April 2026 | Detection and response | Effective | All three indicators are Green for the first time. Acknowledgement and containment both improved. Precision slipped a little to 42.0% and is still above target. The new impossible travel rule went live on 27 April. |
| April 2026 | Security awareness | Partly effective | Click rate fell to 5.1% and report rate rose to 47.4%. Both are moving the right way and neither has reached target yet. |
| March 2026 | Endpoint protection | Effective | Both indicators are Green for the first time this year, following the February agent clean-up. |
| March 2026 | Vulnerability remediation | Partly effective | Critical findings are back above target. High findings slipped again, to 82.7%, with the January Java update on the payroll application servers among the late items. Past-due findings rose from 8 to 11. |
| March 2026 | Strong authentication | Partly effective | The last privileged account moved to a FIDO2 key, bringing that indicator to 100%. General coverage reached 98.1%. |
| March 2026 | Account lifecycle | Partly effective | Every leaver account was disabled on time. Dormant accounts fell to 1.9%. |
| March 2026 | Detection and response | Partly effective | Acknowledgement (15.8 minutes) and containment (4.4 hours) both improved and are just short of target. Precision is Green at 43.2%. |
| March 2026 | Security awareness | Partly effective | Click and report rates improved for the second month running. Both are still Amber. |

**Sheet: Exceptions**

| May 2026 exceptions |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 57 rows covering 68 misses: 11 findings miss both VUL-2 and VUL-3 and are listed once. MFA-2 had no misses. Dates are Eastern |   |   |   |   |   |   |
| Indicator ID | Host or username | Finding ID | What's wrong | Relevant date | What the date is | Who works it |
| EDR-1 | CEP-L5F0C8R |   | No EDR agent record for this laptop | 2026-05-18 | Placed in service | Service Desk |
| EDR-1 | CEP-LCC0YJC |   | No EDR agent record for this laptop | 2026-05-18 | Placed in service | Service Desk |
| EDR-1 | CEP-LWTF892 |   | No EDR agent record for this laptop | 2026-05-18 | Placed in service | Service Desk |
| EDR-1 | CEP-LZQ1GKV |   | No EDR agent record for this laptop | 2026-05-18 | Placed in service | Service Desk |
| EDR-1 | CEP-CONF02 |   | EDR agent has not checked in for 27 days | 2026-05-04 | Last check-in | Service Desk |
| EDR-1 | CEP-LXDBWP2 |   | EDR agent has not checked in for 72 days | 2026-03-20 | Last check-in | Service Desk |
| EDR-1 | CEP-MVS2Y0W |   | EDR agent has not checked in for 19 days | 2026-05-12 | Last check-in | Service Desk |
| EDR-1 | CEP-KIOSK01 |   | EDR agent in Detect only mode, not Prevent | 2026-05-31 | Last check-in | Service Desk |
| EDR-1 | CEP-RPT01 |   | EDR agent in Detect only mode, not Prevent | 2026-05-31 | Last check-in | Payroll Apps |
| EDR-2 | CEP-LC45B92 |   | EDR agent on release 7.17, out of support | 2026-04-14 | Release left support | Service Desk |
| EDR-2 | CEP-LJ2M1GV |   | EDR agent on release 7.17, out of support | 2026-04-14 | Release left support | Service Desk |
| EDR-2 | CEP-LSLC20D |   | EDR agent on release 7.18, out of support | 2026-05-12 | Release left support | Service Desk |
| EDR-2 | CEP-LTS78QW |   | EDR agent on release 7.18, out of support | 2026-05-12 | Release left support | Service Desk |
| EDR-2 | CEP-LV9YRH0 |   | EDR agent on release 7.18, out of support | 2026-05-12 | Release left support | Service Desk |
| EDR-2 | CEP-LZ60ST0 |   | EDR agent on release 7.18, out of support | 2026-05-12 | Release left support | Service Desk |
| EDR-2 | CEP-M2LBTBD |   | EDR agent on release 7.18, out of support | 2026-05-12 | Release left support | Service Desk |
| EDR-2 | CEP-TIME02 |   | EDR agent on release 7.18, out of support | 2026-05-12 | Release left support | Payroll Apps |
| VUL-1 | CEP-PAYAPP02 | F-49534 | Critical: Apache Tomcat 9.x: remote code execution, vendor fix April 2026. Closed 20 May, 14 days late | 2026-05-06 | Due date | Payroll Apps |
| VUL-1 | CEP-LL54PPX | F-49567 | Critical: Google Chrome: missing April 2026 stable channel security update (2 of 2). Closed 12 May, 4 days late | 2026-05-08 | Due date | Service Desk |
| VUL-2 | CEP-BUILD01 | F-49036 | High: Ubuntu 22.04 LTS: OpenSSL package out of date (USN April 2026). Closed 18 May, 8 days late | 2026-05-10 | Due date | Development |
| VUL-2 | CEP-LSH3WS2 | F-49113 | High: Microsoft Windows 11: missing April 2026 cumulative update. Closed 21 May, 6 days late | 2026-05-15 | Due date | Service Desk |
| VUL-2 | CEP-PAYAPP02 | F-49124 | High: Microsoft Windows Server: missing April 2026 cumulative update. Closed 23 May, 8 days late | 2026-05-15 | Due date | Payroll Apps |
| VUL-2 | CEP-PAYAPP04 | F-49127 | High: Microsoft Windows Server: missing April 2026 cumulative update. Closed 23 May, 8 days late | 2026-05-15 | Due date | Payroll Apps |
| VUL-2 | CEP-PAYAPP01 | F-49207 | High: Microsoft Windows Server: missing April 2026 cumulative update. Closed 23 May, 7 days late | 2026-05-16 | Due date | Payroll Apps |
| VUL-2 | CEP-PAYAPP01 | F-49210 | High: Microsoft .NET Runtime 8.0: missing April 2026 security update. Closed 23 May, 7 days late | 2026-05-16 | Due date | Payroll Apps |
| VUL-2 | CEP-PAYAPP02 | F-49211 | High: Microsoft .NET Runtime 8.0: missing April 2026 security update. Closed 23 May, 7 days late | 2026-05-16 | Due date | Payroll Apps |
| VUL-2 | CEP-PAYAPP03 | F-49212 | High: Microsoft Windows Server: missing April 2026 cumulative update. Closed 23 May, 7 days late | 2026-05-16 | Due date | Payroll Apps |
| VUL-2 | CEP-PAYDB01 | F-49231 | High: Microsoft Windows Server: missing April 2026 cumulative update. Closed 23 May, 7 days late | 2026-05-16 | Due date | Payroll Apps |
| VUL-2 | CEP-L8JKXH0 | F-49489 | High: Adobe Acrobat Reader: missing April 2026 security update. Closed 23 May, 3 days late | 2026-05-20 | Due date | Service Desk |
| VUL-2, VUL-3 | CEP-LJ9D0GD | F-49107 | High: Microsoft Windows 11: missing April 2026 cumulative update. Still open, 16 days past due at month end | 2026-05-15 | Due date | Service Desk |
| VUL-2, VUL-3 | CEP-LQ4ML1D | F-49203 | High: Microsoft Windows 11: missing April 2026 cumulative update. Still open, 15 days past due at month end | 2026-05-16 | Due date | Service Desk |
| VUL-2, VUL-3 | CEP-PAYDB02 | F-49234 | High: Microsoft Windows Server: missing April 2026 cumulative update. Still open, 15 days past due at month end | 2026-05-16 | Due date | Payroll Apps |
| VUL-2, VUL-3 | CEP-PAYDB01 | F-49303 | High: Microsoft SQL Server 2019: missing April 2026 security update. Still open, 14 days past due at month end | 2026-05-17 | Due date | Payroll Apps |
| VUL-2, VUL-3 | CEP-PAYDB02 | F-49308 | High: Microsoft SQL Server 2019: missing April 2026 security update. Still open, 14 days past due at month end | 2026-05-17 | Due date | Payroll Apps |
| VUL-2, VUL-3 | CEP-LG4F3ZL | F-49437 | High: Adobe Acrobat Reader: missing April 2026 security update. Still open, 12 days past due at month end | 2026-05-19 | Due date | Service Desk |
| VUL-2, VUL-3 | CEP-LZTRQWN | F-49476 | High: Microsoft Windows 11: missing April 2026 cumulative update. Still open, 12 days past due at month end | 2026-05-19 | Due date | Service Desk |
| VUL-2, VUL-3 | CEP-PAYAPP01 | F-49582 | High: Oracle Java SE: missing April 2026 Critical Patch Update. Still open, 8 days past due at month end | 2026-05-23 | Due date | Payroll Apps |
| VUL-2, VUL-3 | CEP-PAYAPP02 | F-49586 | High: Oracle Java SE: missing April 2026 Critical Patch Update. Still open, 8 days past due at month end | 2026-05-23 | Due date | Payroll Apps |
| VUL-2, VUL-3 | CEP-PAYAPP03 | F-49594 | High: Oracle Java SE: missing April 2026 Critical Patch Update. Still open, 8 days past due at month end | 2026-05-23 | Due date | Payroll Apps |
| VUL-2, VUL-3 | CEP-PAYAPP04 | F-49596 | High: Oracle Java SE: missing April 2026 Critical Patch Update. Still open, 8 days past due at month end | 2026-05-23 | Due date | Payroll Apps |
| VUL-3 | CEP-PAYAPP03 | F-48659 | High: Oracle Java SE: missing January 2026 Critical Patch Update. Still open, 87 days past due at month end | 2026-03-05 | Due date | Payroll Apps |
| VUL-3 | CEP-PAYAPP04 | F-48661 | High: Oracle Java SE: missing January 2026 Critical Patch Update. Still open, 87 days past due at month end | 2026-03-05 | Due date | Payroll Apps |
| VUL-3 | CEP-PAYDB01 | F-48850 | High: Microsoft .NET Framework: missing March 2026 security update. Still open, 49 days past due at month end | 2026-04-12 | Due date | Payroll Apps |
| VUL-3 | CEP-PAYDB02 | F-48855 | High: Microsoft .NET Framework: missing March 2026 security update. Still open, 49 days past due at month end | 2026-04-12 | Due date | Payroll Apps |
| VUL-3 | CEP-PAYDB01 | F-48877 | High: Microsoft ODBC Driver for SQL Server: out of date (March 2026). Still open, 44 days past due at month end | 2026-04-17 | Due date | Payroll Apps |
| VUL-3 | CEP-PAYDB02 | F-48880 | High: Microsoft ODBC Driver for SQL Server: out of date (March 2026). Still open, 44 days past due at month end | 2026-04-17 | Due date | Payroll Apps |
| VUL-3 | CEP-RPT01 | F-49054 | High: SMB signing not required on server share. Still open, 21 days past due at month end. Exception EX-2026-009 expired 20 May | 2026-05-10 | Due date | Payroll Apps |
| MFA-1 | aeubanks |   | No MFA factor registered. Account has never signed in | 2026-05-20 | Account created | Darnell Ivey (divey) |
| MFA-1 | hvickers |   | SMS is the only MFA factor, not an approved one | 2026-05-29 | Last sign-in | Bianca Bryant (bbryant) |
| ACC-1 | qcochran |   | Contractor account disabled 90 hours after the end date, limit 24. IT told 12 May | 2026-05-08 | Last day | Joanna Vargas (jvargas) |
| ACC-1 | squarles |   | Contractor account still enabled at month end, 16 days after the end date. No IT notification recorded | 2026-05-15 | Last day | Joanna Vargas (jvargas) |
| ACC-1 | wkowalski |   | Contractor account disabled 93 hours after the end date, limit 24. IT told 26 May | 2026-05-22 | Last day | Glenda Sanders (gsanders) |
| ACC-2 | tjenkins |   | Contractor account never signed in, 97 days since it was created | 2026-02-23 | Account created | Vanessa Huynh (vhuynh) |
| ACC-2 | cmoreno |   | Contractor account with no sign-in for 94 days | 2026-02-26 | Last sign-in | Vanessa Huynh (vhuynh) |
| ACC-2 | adm-qweatherly |   | Admin account (Database administrator) with no sign-in for 83 days | 2026-03-09 | Last sign-in | Joanna Vargas (jvargas) |
| ACC-2 | ddubose |   | Contractor account with no sign-in for 80 days | 2026-03-12 | Last sign-in | Joanna Vargas (jvargas) |
| ACC-2 | lpettway |   | Employee account with no sign-in for 72 days | 2026-03-20 | Last sign-in | Darnell Ivey (divey) |
