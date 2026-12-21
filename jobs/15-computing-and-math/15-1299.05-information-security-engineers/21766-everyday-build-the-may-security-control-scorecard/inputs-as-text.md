# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Control\_Scorecard\_2026-04.xlsx

[Open the file](inputs/Control_Scorecard_2026-04.xlsx) · Excel workbook, 19 KB

**Sheet: Scorecard**

| Security Control Scorecard 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Candler Entertainment Payroll, Inc.   \|   Reporting month: April 2026   \|   Prepared for the Security Steering Committee |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Control | Indicator | Unit | Better | Target | Amber limit | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep |
| EDR-1 | Endpoint protection | Endpoints protected by EDR | % | Higher | 98 | 95 | 97.1 | 97.6 | 98.1 | 98.5 |   |   |   |   |   |
| EDR-2 | Endpoint protection | EDR agents on a supported release | % | Higher | 95 | 90 | 91.8 | 94 | 96.4 | 95.7 |   |   |   |   |   |
| VUL-1 | Vulnerability remediation | Critical findings fixed within 15 days | % | Higher | 95 | 90 | 96.4 | 92.9 | 96.8 | 94.1 |   |   |   |   |   |
| VUL-2 | Vulnerability remediation | High findings fixed within 30 days | % | Higher | 90 | 80 | 90.8 | 87.1 | 82.7 | 76.7 |   |   |   |   |   |
| VUL-3 | Vulnerability remediation | Critical and High findings past due at month end | count | Lower | 5 | 15 | 4 | 8 | 11 | 14 |   |   |   |   |   |
| MFA-1 | Strong authentication | Accounts covered by approved MFA | % | Higher | 99 | 97 | 95.7 | 97.3 | 98.1 | 98.5 |   |   |   |   |   |
| MFA-2 | Strong authentication | Privileged accounts with a FIDO2 key | % | Higher | 100 | 95 | 88.2 | 94.1 | 100 | 100 |   |   |   |   |   |
| ACC-1 | Account lifecycle | Leaver accounts disabled on time | % | Higher | 100 | 90 | 100 | 90 | 100 | 91.7 |   |   |   |   |   |
| ACC-2 | Account lifecycle | Dormant accounts | % | Lower | 1 | 3 | 3.5 | 2.7 | 1.9 | 1.6 |   |   |   |   |   |
| DET-1 | Detection and response | Median time to acknowledge, Critical and High | minutes | Lower | 15 | 30 | 24.3 | 19.1 | 15.8 | 13 |   |   |   |   |   |
| DET-2 | Detection and response | Median time to contain, Critical and High | hours | Lower | 4 | 8 | 6.2 | 5.1 | 4.4 | 3.6 |   |   |   |   |   |
| DET-3 | Detection and response | Alert precision (true positive share) | % | Higher | 40 | 25 | 36.4 | 41.9 | 43.2 | 42 |   |   |   |   |   |
| AWR-1 | Security awareness | Phishing simulation click rate | % | Lower | 4 | 8 | 9.4 | 7.7 | 6.2 | 5.1 |   |   |   |   |   |
| AWR-2 | Security awareness | Phishing simulation report rate | % | Higher | 50 | 35 | 31.2 | 36.4 | 43.1 | 47.4 |   |   |   |   |   |
| Control ratings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Control | Control owner |   |   |   |   | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep |
|   | Endpoint protection | Victoria Day |   |   |   |   | Partly effective | Partly effective | Effective | Effective |   |   |   |   |   |
|   | Vulnerability remediation | Adam Simmons |   |   |   |   | Effective | Partly effective | Partly effective | Partly effective |   |   |   |   |   |
|   | Strong authentication | Cynthia Ford |   |   |   |   | Not effective | Not effective | Partly effective | Partly effective |   |   |   |   |   |
|   | Account lifecycle | Cynthia Ford |   |   |   |   | Partly effective | Partly effective | Partly effective | Partly effective |   |   |   |   |   |
|   | Detection and response | Janice Russell |   |   |   |   | Partly effective | Partly effective | Partly effective | Effective |   |   |   |   |   |
|   | Security awareness | Marilyn Park |   |   |   |   | Not effective | Partly effective | Partly effective | Partly effective |   |   |   |   |   |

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

**Sheet: Commentary**

| Monthly commentary |   |   |   |
|---|---|---|---|
| One entry per control per month, newest month first |   |   |   |
| Month | Control | Rating | Comment |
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

## asset\_inventory\_2026-05-31.csv

[Open the file](inputs/asset_inventory_2026-05-31.csv) · CSV table, 38 KB

| asset\_tag | hostname | asset\_type | os | assigned\_to | department | location | status | in\_service\_date | support\_group | edr\_exempt | retired\_date | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CEP-01042 | CEP-L6LHTLQ | Laptop | Windows 11 Pro | lhartwell | Executive | Atlanta HQ | In Service | 2024-08-13 | Service Desk |   |   |   |
| CEP-01044 | CEP-LX3Q6SG | Laptop | Windows 11 Pro | mpark | IT &amp; Security | Atlanta HQ | In Service | 2022-06-22 | Service Desk |   |   |   |
| CEP-01046 | CEP-LCP7TXT | Laptop | Windows 11 Pro | asimmons | IT &amp; Security | Atlanta HQ | In Service | 2026-02-14 | Service Desk |   |   |   |
| CEP-01047 | CEP-LVMXWCM | Laptop | Windows 11 Pro | vday | IT &amp; Security | Atlanta HQ | In Service | 2026-02-02 | Service Desk |   |   |   |
| CEP-01050 | CEP-L85ZQ8C | Laptop | Windows 11 Pro | cford | IT &amp; Security | Atlanta HQ | In Service | 2024-02-20 | Service Desk |   |   |   |
| CEP-01053 | CEP-L7JMK05 | Laptop | Windows 11 Pro | jrussell | IT &amp; Security | Atlanta HQ | In Service | 2025-08-02 | Service Desk |   |   |   |
| CEP-01055 | CEP-LGTZ7M2 | Laptop | Windows 11 Pro | bperry | IT &amp; Security | Atlanta HQ | In Service | 2025-12-20 | Service Desk |   |   |   |
| CEP-01058 | CEP-LF5DK39 | Laptop | Windows 11 Pro | nevans | Human Resources | Atlanta HQ | In Service | 2026-01-12 | Service Desk |   |   |   |
| CEP-01060 | CEP-LDDZQ0G | Laptop | Windows 11 Pro | kromero | Finance | Atlanta HQ | In Service | 2025-03-20 | Service Desk |   |   |   |
| CEP-01063 | CEP-LSBKHHG | Laptop | Windows 11 Pro | gsanders | Payroll Operations | Atlanta HQ | In Service | 2024-05-27 | Service Desk |   |   |   |
| CEP-01066 | CEP-D958F5N | Desktop | Windows 11 Pro | achavez | Payroll Operations | Atlanta HQ | In Service | 2024-04-19 | Service Desk |   |   |   |
| CEP-01067 | CEP-LG5N30Y | Laptop | Windows 11 Pro | ysewell | Payroll Operations | Remote | In Service | 2025-03-13 | Service Desk |   |   |   |
| CEP-01069 | CEP-LC45B92 | Laptop | Windows 11 Pro | fwhitaker | Payroll Operations | Remote | In Service | 2024-04-19 | Service Desk |   |   |   |
| CEP-01070 | CEP-DX2CPM9 | Desktop | Windows 11 Pro | dvickers | Payroll Operations | Atlanta HQ | In Service | 2025-11-02 | Service Desk |   |   |   |
| CEP-01073 | CEP-DTSTCSB | Desktop | Windows 11 Pro | dfulton | Payroll Operations | Atlanta HQ | In Service | 2024-08-08 | Service Desk |   |   |   |
| CEP-01076 | CEP-LB43VWZ | Laptop | Windows 11 Pro | lnash | Payroll Operations | Atlanta HQ | In Service | 2024-01-19 | Service Desk |   |   |   |
| CEP-01079 | CEP-LH9C986 | Laptop | Windows 11 Pro | jhuynh | Payroll Operations | Remote | In Service | 2025-07-22 | Service Desk |   |   |   |
| CEP-01080 | CEP-LDGZXN1 | Laptop | Windows 11 Pro | mkaur | Payroll Operations | Atlanta HQ | In Service | 2022-05-28 | Service Desk |   |   |   |
| CEP-01082 | CEP-LNYZSFC | Laptop | Windows 11 Pro | evarner | Payroll Operations | Remote | In Service | 2024-04-02 | Service Desk |   |   |   |
| CEP-01083 | CEP-DM15ZDH | Desktop | Windows 11 Pro | plockhart | Payroll Operations | Atlanta HQ | In Service | 2022-12-14 | Service Desk |   |   |   |
| CEP-01086 | CEP-LJS8FK4 | Laptop | Windows 11 Pro | lmcallister | Payroll Operations | Remote | In Service | 2025-06-20 | Service Desk |   |   |   |
| CEP-01087 | CEP-LGSZCD3 | Laptop | Windows 11 Pro | mibrahim | Payroll Operations | Remote | In Service | 2025-07-11 | Service Desk |   |   |   |
| CEP-01088 | CEP-L83L3KQ | Laptop | Windows 11 Pro | mkowalski | Payroll Operations | Atlanta HQ | In Service | 2023-03-24 | Service Desk |   |   |   |
| CEP-01090 | CEP-DNX14SB | Desktop | Windows 11 Pro | hbeasley | Payroll Operations | Atlanta HQ | In Service | 2026-02-14 | Service Desk |   |   |   |
| CEP-01093 | CEP-LDKB24W | Laptop | Windows 11 Pro | ikowalski | Payroll Operations | Atlanta HQ | In Service | 2024-03-30 | Service Desk |   |   |   |
| CEP-01094 | CEP-LL06535 | Laptop | Windows 11 Pro | cdorsey | Payroll Operations | Remote | In Service | 2023-08-10 | Service Desk |   |   |   |
| CEP-01096 | CEP-LS7JDND | Laptop | Windows 11 Pro | hnguyen | Payroll Operations | Atlanta HQ | In Service | 2023-04-12 | Service Desk |   |   |   |
| CEP-01097 | CEP-L0DG6TZ | Laptop | Windows 11 Pro | afoster | Payroll Operations | Remote | In Service | 2022-06-06 | Service Desk |   |   |   |
| CEP-01099 | CEP-DPT8YGK | Desktop | Windows 11 Pro | djenkins | Payroll Operations | Atlanta HQ | In Service | 2024-09-03 | Service Desk |   |   |   |
| CEP-01102 | CEP-LDYZLQD | Laptop | Windows 11 Pro | mnash | Payroll Operations | Atlanta HQ | In Service | 2025-05-14 | Service Desk |   |   |   |
| CEP-01104 | CEP-LS7P5TQ | Laptop | Windows 11 Pro | anorwood | Payroll Operations | Remote | In Service | 2026-01-14 | Service Desk |   |   |   |
| CEP-01106 | CEP-L0XHFPV | Laptop | Windows 11 Pro | jtillman | Payroll Operations | Atlanta HQ | In Service | 2025-11-10 | Service Desk |   |   |   |
| CEP-01108 | CEP-L9ZBXQL | Laptop | Windows 11 Pro | igoolsby | Payroll Operations | Atlanta HQ | In Service | 2025-04-12 | Service Desk |   |   |   |
| CEP-01109 | CEP-L0Y107V | Laptop | Windows 11 Pro | mneal | Payroll Operations | Remote | In Service | 2024-04-16 | Service Desk |   |   |   |
| CEP-01111 | CEP-LGDZ8R7 | Laptop | Windows 11 Pro | pokafor | Payroll Operations | Atlanta HQ | In Service | 2025-01-27 | Service Desk |   |   |   |
| CEP-01112 | CEP-LBHWZZ4 | Laptop | Windows 11 Pro | mhairston | Payroll Operations | Savannah | In Service | 2023-04-30 | Service Desk |   |   |   |
| CEP-01115 | CEP-DDW19TX | Desktop | Windows 11 Pro | rgupta | Payroll Operations | Atlanta HQ | In Service | 2025-01-03 | Service Desk |   |   |   |
| CEP-01117 | CEP-L963ZHR | Laptop | Windows 11 Pro | tosborne | Payroll Operations | Remote | In Service | 2022-12-28 | Service Desk |   |   |   |
| CEP-01118 | CEP-D2WVYNZ | Desktop | Windows 11 Pro | pnash | Payroll Operations | Atlanta HQ | In Service | 2024-09-03 | Service Desk |   |   |   |
| CEP-01120 | CEP-LRY8VJ7 | Laptop | Windows 11 Pro | gramirez | Payroll Operations | Remote | In Stock | 2025-10-10 | Service Desk |   |   | User on leave, device held by Service Desk |
| CEP-01121 | CEP-LF4M58B | Laptop | Windows 11 Pro | qtillman | Payroll Operations | Atlanta HQ | In Service | 2022-07-16 | Service Desk |   |   |   |
| CEP-01123 | CEP-L0B9VG6 | Laptop | Windows 11 Pro | rpruitt | Payroll Operations | Atlanta HQ | In Service | 2024-06-17 | Service Desk |   |   |   |
| CEP-01126 | CEP-L7ZLB6P | Laptop | Windows 11 Pro | ahargrove | Payroll Operations | Remote | In Service | 2023-08-09 | Service Desk |   |   |   |
| CEP-01127 | CEP-LY8DDD5 | Laptop | Windows 11 Pro | mnguyen | Payroll Operations | Remote | In Service | 2023-04-24 | Service Desk |   |   |   |
| CEP-01128 | CEP-LB9HS4B | Laptop | Windows 11 Pro | qokafor | Payroll Operations | Atlanta HQ | In Service | 2025-12-12 | Service Desk |   |   |   |
| CEP-01131 | CEP-LQRFRC5 | Laptop | Windows 11 Pro | tgupta | Payroll Operations | Remote | In Service | 2023-02-15 | Service Desk |   |   |   |
| CEP-01132 | CEP-LNJ2F7J | Laptop | Windows 11 Pro | jokafor | Payroll Operations | Remote | In Service | 2025-04-04 | Service Desk |   |   |   |
| CEP-01133 | CEP-D8NJWCK | Desktop | Windows 11 Pro | qholloway | Payroll Operations | Atlanta HQ | In Service | 2026-05-04 | Service Desk |   |   |   |
| CEP-01136 | CEP-LSFQMCZ | Laptop | Windows 11 Pro | dvargas | Payroll Operations | Atlanta HQ | In Service | 2025-11-22 | Service Desk |   |   |   |
| CEP-01139 | CEP-LK2V9QD | Laptop | Windows 11 Pro | tjernigan | Payroll Operations | Remote | In Service | 2025-02-23 | Service Desk |   |   |   |
| CEP-01141 | CEP-L511DW7 | Laptop | Windows 11 Pro | wjernigan | Payroll Operations | Atlanta HQ | In Service | 2025-04-17 | Service Desk |   |   |   |
| CEP-01142 | CEP-DJ0NSBM | Desktop | Windows 11 Pro | ccoleman | Payroll Operations | Atlanta HQ | In Service | 2026-01-23 | Service Desk |   |   |   |
| CEP-01143 | CEP-LDZH34G | Laptop | Windows 11 Pro | warnold | Payroll Operations | Atlanta HQ | In Service | 2024-06-14 | Service Desk |   |   |   |
| CEP-01146 | CEP-LKX0P2W | Laptop | Windows 11 Pro | ihargrove | Payroll Operations | Atlanta HQ | In Service | 2023-05-09 | Service Desk |   |   |   |
| CEP-01149 | CEP-LBK043C | Laptop | Windows 11 Pro | rsewell | Payroll Operations | Remote | In Service | 2022-07-05 | Service Desk |   |   |   |
| CEP-01152 | CEP-DQ35G8K | Desktop | Windows 11 Pro | hlopez | Payroll Operations | Atlanta HQ | In Service | 2025-04-21 | Service Desk |   |   |   |
| CEP-01154 | CEP-L4Z981P | Laptop | Windows 11 Pro | hwhitaker | Payroll Operations | Remote | In Service | 2025-06-12 | Service Desk |   |   |   |
| CEP-01156 | CEP-LVZ32S4 | Laptop | Windows 11 Pro | mmathis | Payroll Operations | Savannah | In Service | 2023-01-15 | Service Desk |   |   |   |
| CEP-01159 | CEP-L0CMF80 | Laptop | Windows 11 Pro | sellington | Payroll Operations | Atlanta HQ | In Service | 2023-05-04 | Service Desk |   |   |   |

… (269 more rows in the original file)

## edr\_agents\_2026-05-31.csv

[Open the file](inputs/edr_agents_2026-05-31.csv) · CSV table, 33 KB

| agent\_id | hostname | os | agent\_version | policy | mode | first\_seen | last\_seen\_utc |
|---|---|---|---|---|---|---|---|
| 76b7b6b2d2a56568 | cep-api01.candler.local | Ubuntu 22.04 LTS | 7.19.18822 | Servers - Prevent | Prevent | 2024-09-16 | 2026-06-01T03:42:00Z |
| 5251e5b41a1edf8c | cep-api02.candler.local | Ubuntu 22.04 LTS | 7.20.19107 | Servers - Prevent | Prevent | 2024-09-16 | 2026-06-01T03:22:00Z |
| 4dbc717cc1df5663 | CEP-BKP01 | Windows Server 2022 | 7.20.19107 | Servers - Prevent | Prevent | 2024-09-16 | 2026-06-01T03:15:00Z |
| 606d58da5276fb99 | cep-build01.candler.local | Ubuntu 22.04 LTS | 7.20.19107 | Servers - Prevent | Prevent | 2024-09-16 | 2026-06-01T03:30:00Z |
| d8565ad339d47701 | CEP-CONF01 | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2024-09-16 | 2026-05-30T09:21:00Z |
| a36753761253880f | CEP-CONF02 | Windows 11 Pro | 7.19.18822 | Workstations - Prevent | Prevent | 2024-09-16 | 2026-05-04T15:09:00Z |
| c27936b3aad47e74 | CEP-CONF03 | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2024-09-16 | 2026-05-31T18:49:00Z |
| 2d4f490c2beb6abb | cep-d0jf0vd | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2024-09-16 | 2026-05-31T15:09:00Z |
| e541b418b4d2fc9c | CEP-D2WVYNZ | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2024-09-16 | 2026-05-30T15:59:00Z |
| 11b0e003ae90ef09 | CEP-D8NJWCK | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2026-05-04 | 2026-05-30T18:11:00Z |
| ecc20b27f9ecba69 | CEP-D958F5N | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2024-09-16 | 2026-05-30T03:59:00Z |
| 439bfdf1567e37a7 | cep-dbrfscc | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2026-01-30 | 2026-06-01T01:04:00Z |
| 8187cecab3aa88a2 | CEP-DC01 | Windows Server 2022 | 7.20.19107 | Servers - Prevent | Prevent | 2024-09-16 | 2026-06-01T03:29:00Z |
| 308c09a5b47ba989 | CEP-DC02 | Windows Server 2022 | 7.19.18822 | Servers - Prevent | Prevent | 2024-09-16 | 2026-06-01T03:17:00Z |
| b0373f6c11945cbb | cep-dd0mmck | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2024-09-16 | 2026-05-30T14:53:00Z |
| 69c305546a173d3e | cep-ddw19tx | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2025-01-03 | 2026-05-30T23:07:00Z |
| fdb9516ebad1eb55 | CEP-DEV01 | Windows Server 2022 | 7.20.19107 | Servers - Prevent | Prevent | 2024-09-16 | 2026-06-01T03:41:00Z |
| 1dae3543cdc1f172 | cep-dev02.candler.local | Ubuntu 22.04 LTS | 7.19.18822 | Servers - Prevent | Prevent | 2024-09-16 | 2026-06-01T03:54:00Z |
| 262a0e5ffa92f71a | CEP-DJ0NSBM | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2026-01-23 | 2026-05-31T09:37:00Z |
| 0410c8ed06bdecf6 | cep-dm15zdh | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2024-09-16 | 2026-05-31T04:26:00Z |
| cce22d864fe35a21 | CEP-DNX14SB | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2026-02-14 | 2026-05-30T04:01:00Z |
| 51dd91e1db44aa77 | CEP-DOC01 | Windows Server 2022 | 7.19.18822 | Servers - Prevent | Prevent | 2024-09-16 | 2026-06-01T03:20:00Z |
| b9979afbdaadb55a | cep-dpt8ygk | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2024-09-16 | 2026-05-30T05:22:00Z |
| 1a4f1896fa894a02 | CEP-DQ35G8K | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2025-04-21 | 2026-05-30T05:17:00Z |
| 852f8b6bdf96f320 | CEP-DTL5RLT | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2025-03-27 | 2026-05-30T13:32:00Z |
| da52b61974de4c9e | CEP-DTSTCSB | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2024-09-16 | 2026-05-31T05:34:00Z |
| 0a0b76f19e16cba8 | CEP-DX2CPM9 | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2025-11-02 | 2026-05-30T14:16:00Z |
| eee290598f298cad | CEP-DXTDV9Y | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2024-09-16 | 2026-05-30T19:04:00Z |
| 5c1e1becac90c56d | CEP-FS01 | Windows Server 2022 | 7.19.18822 | Servers - Prevent | Prevent | 2025-02-11 | 2026-06-01T03:45:00Z |
| 06112db2aa252891 | CEP-FS02 | Windows Server 2019 | 7.19.18822 | Servers - Prevent | Prevent | 2025-01-06 | 2026-06-01T03:48:00Z |
| 20f8be4fc8a90758 | cep-kiosk01 | Windows 11 Pro | 7.20.19107 | Workstations - Detect | Detect only | 2025-01-20 | 2026-06-01T00:48:00Z |
| 0a96998d72a346f4 | CEP-L003SLJ | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2024-09-16 | 2026-05-31T03:47:00Z |
| 475f6fac3355b90a | CEP-L09JRR5 | Windows 11 Pro | 7.19.18822 | Workstations - Prevent | Prevent | 2024-09-16 | 2026-05-30T17:11:00Z |
| 1d3f536f7ccf5d00 | CEP-L0B9VG6 | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2024-09-16 | 2026-05-30T13:46:00Z |
| 235a615c3ba60f8f | CEP-L0BLYP9 | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2024-09-16 | 2026-05-30T01:14:00Z |
| 9bad4b56a54befd3 | CEP-L0CMF80 | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2024-09-16 | 2026-05-31T17:35:00Z |
| 45d956bb3fd4ed0d | cep-l0dg6tz | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2024-09-16 | 2026-05-30T07:30:00Z |
| 8e25a7eb629c2623 | CEP-L0GDGXR | Windows 11 Pro | 7.18.18514 | Workstations - Prevent | Prevent | 2024-09-16 | 2026-03-27T15:22:00Z |
| 8f317524607c6701 | cep-l0qz92c | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2024-09-16 | 2026-05-31T12:40:00Z |
| 4c009363f21bc8a1 | CEP-L0TB07C | Windows 11 Pro | 7.19.18822 | Workstations - Prevent | Prevent | 2024-09-16 | 2026-05-31T08:06:00Z |
| 568135b3f5b31817 | cep-l0xhfpv | Windows 11 Pro | 7.19.18822 | Workstations - Prevent | Prevent | 2025-11-10 | 2026-05-31T23:25:00Z |
| 6485f4017fd1e371 | cep-l0y107v | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2024-09-16 | 2026-05-31T18:17:00Z |
| 40924cc59e2d2859 | cep-l0y6dqw | Windows 11 Pro | 7.19.18822 | Workstations - Prevent | Prevent | 2024-09-16 | 2026-05-30T17:25:00Z |
| f0d6487eaceb2634 | cep-l108zcb | Windows 11 Pro | 7.19.18822 | Workstations - Prevent | Prevent | 2024-09-16 | 2026-05-30T05:30:00Z |
| f4d4b6b66e2b8a1a | CEP-L1CYSQ5 | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2025-10-04 | 2026-05-31T07:54:00Z |
| 9c6361c0d1d5044a | CEP-L1NZSDZ | Windows 11 Pro | 7.19.18822 | Workstations - Prevent | Prevent | 2024-09-16 | 2026-05-29T23:01:00Z |
| 89fe827591bb4931 | CEP-L1PB892 | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2025-07-14 | 2026-05-30T21:33:00Z |
| e6d41f71c97e879f | cep-l20cbpl | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2025-11-26 | 2026-05-30T14:07:00Z |
| 895565b718d3b3b8 | CEP-L22T6W2 | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2025-11-15 | 2026-05-30T20:37:00Z |
| 21594c832d15bb03 | cep-l295rp3 | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2024-09-16 | 2026-05-30T00:56:00Z |
| 92a72cd03e2560ac | CEP-L29D064 | Windows 11 Pro | 7.19.18822 | Workstations - Prevent | Prevent | 2026-02-08 | 2026-05-30T19:17:00Z |
| fa4cbf0d1b13b98a | cep-l2f40mk | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2025-03-11 | 2026-05-31T20:18:00Z |
| 6885386d36ad4790 | CEP-L2KLB3W | Windows 11 Pro | 7.19.18822 | Workstations - Prevent | Prevent | 2025-01-07 | 2026-05-30T03:31:00Z |
| 150db62b42be7e8e | cep-l2rvy4r | Windows 11 Pro | 7.19.18822 | Workstations - Prevent | Prevent | 2024-09-16 | 2026-05-31T04:15:00Z |
| 9ee65c1c10587df5 | CEP-L2SBCQR | Windows 11 Pro | 7.19.18822 | Workstations - Prevent | Prevent | 2025-03-17 | 2026-05-30T06:02:00Z |
| 2ffa141d243945e4 | CEP-L3CJGK9 | Windows 11 Pro | 7.19.18822 | Workstations - Prevent | Prevent | 2024-09-16 | 2026-05-31T11:09:00Z |
| ddde81d425bca37e | cep-l3fywbw | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2024-09-16 | 2026-05-30T08:07:00Z |
| 150d0b5c76b321fa | CEP-L3LR52M | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2024-09-16 | 2026-05-31T20:48:00Z |
| 339e162cf1e08687 | CEP-L3V9RLH | Windows 11 Pro | 7.20.19107 | Workstations - Prevent | Prevent | 2025-11-25 | 2026-05-30T09:27:00Z |

… (223 more rows in the original file)

## hr\_separations\_2026-05.xlsx

[Open the file](inputs/hr_separations_2026-05.xlsx) · Excel workbook, 7 KB

**Sheet: May 2026**

| Candler Entertainment Payroll, Inc.  \|  HR Operations |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Separations with a last day from 1 to 31 May 2026. All times Eastern. |   |   |   |   |   |   |   |   |   |   |
| Worker ID | Name | Username | Worker type | Department | Manager | Separation type | Separation date/time | IT notified | Equipment returned | HR note |
| E1877 | Malcolm McAllister | mmcallister | Employee | Residuals &amp; Guild Compliance | divey | Voluntary | 2026-05-01 17:00 | 2026-04-17 10:12 | Yes |   |
| E1353 | Trevor Thornton | tthornton | Employee | Production Accounting | vhuynh | Involuntary | 2026-05-05 10:00 | 2026-05-05 08:40 | Yes |   |
| E1913 | Corey Dunham | none issued | Employee | Client Services | wmercado | Voluntary | 2026-05-06 17:00 | 2026-05-06 09:20 | n/a | Accepted offer, withdrew before first day. No account or equipment issued. |
| E1495 | Luis Moreno | lmoreno | Employee | Production Accounting | vhuynh | Voluntary | 2026-05-08 17:00 | 2026-04-24 14:05 | Yes |   |
| C1260 | Quentin Cochran | qcochran | Contractor | Product &amp; Development | jvargas | Contract end | 2026-05-08 17:00 | 2026-05-12 09:48 | n/a | End date received late from department |
| E1350 | Luis Arnold | larnold | Employee | Finance | kromero | Voluntary | 2026-05-13 17:00 | 2026-04-29 09:31 | Yes |   |
| E1829 | Daniel Patel | dpatel | Employee | Product &amp; Development | jvargas | Involuntary | 2026-05-14 15:30 | 2026-05-14 14:50 | Yes |   |
| E1517 | Rachel Ortega | rortega | Employee | Residuals &amp; Guild Compliance | divey | Voluntary | 2026-05-15 17:00 | 2026-05-01 11:20 | Yes |   |
| C1335 | Derrick Ingram | dingram | Contractor | Payroll Operations | gsanders | Contract end | 2026-05-15 17:00 | 2026-05-14 15:15 | Yes |   |
| C1449 | Sheila Quarles | squarles | Contractor | Product &amp; Development | jvargas | Contract end | 2026-05-15 17:00 |   | n/a | End date from department manager on 6/1 during contractor true-up |
| E1182 | Tyler Vargas | tvargas | Employee | Product &amp; Development | jvargas | Voluntary | 2026-05-22 12:00 | 2026-05-08 16:02 | Yes |   |
| C1288 | Wesley Kowalski | wkowalski | Contractor | Payroll Operations | gsanders | Contract end | 2026-05-22 17:00 | 2026-05-26 10:30 | n/a | End date received late from department |
| E1160 | Trevor Puckett | tpuckett | Employee | Sales | nvickers | Voluntary | 2026-05-29 17:00 | 2026-05-15 09:09 | Yes |   |
| C1842 | Wesley Vickers | wvickers | Contractor | Production Accounting | vhuynh | Contract end | 2026-05-29 17:00 | 2026-05-27 13:00 | n/a |   |
| Prepared by Nicole Evans, HR Operations, 6/2/2026 |   |   |   |   |   |   |   |   |   |   |

## idp\_accounts\_2026-05-31.csv

[Open the file](inputs/idp_accounts_2026-05-31.csv) · CSV table, 39 KB

| username | display\_name | account\_type | department | manager | status | created | last\_sign\_in\_utc | disabled\_utc | mfa\_factors | privileged\_role | on\_leave |
|---|---|---|---|---|---|---|---|---|---|---|---|
| aabbott | Andre Abbott | Employee | Client Services | wmercado | Enabled | 2023-06-22 | 2026-05-09T15:09:00Z |   | Authenticator push |   |   |
| abeasley | Arjun Beasley | Employee | Client Services |   | Disabled | 2021-11-26 | 2026-04-09T16:39:00Z | 2026-04-09T22:46:00Z | Authenticator push |   |   |
| accounting-desk | accounting-desk | Shared mailbox |   |   | Enabled | 2020-06-15 |   |   |   |   |   |
| achavez | Alicia Chavez | Employee | Payroll Operations | gsanders | Enabled | 2022-06-18 | 2026-05-29T16:29:00Z |   | Authenticator push; FIDO2 key |   |   |
| acoleman | Alicia Coleman | Employee | Production Accounting | vhuynh | Enabled | 2021-12-30 | 2026-05-29T16:59:00Z |   | Authenticator push |   |   |
| adm-aodom | Alicia Odom (admin) | Admin | IT &amp; Security | mpark | Enabled | 2023-08-19 | 2026-05-29T14:26:00Z |   | FIDO2 key | Domain administrator |   |
| adm-asimmons | Adam Simmons (admin) | Admin | IT &amp; Security | mpark | Enabled | 2023-02-06 | 2026-05-29T11:24:00Z |   | FIDO2 key | Global administrator |   |
| adm-bperry | Brittany Perry (admin) | Admin | IT &amp; Security | mpark | Enabled | 2023-02-06 | 2026-05-29T11:56:00Z |   | FIDO2 key | Security administrator |   |
| adm-cford | Cynthia Ford (admin) | Admin | IT &amp; Security | mpark | Enabled | 2023-02-06 | 2026-05-29T18:12:00Z |   | FIDO2 key | Security administrator |   |
| adm-cwimberly | Curtis Wimberly (admin) | Admin | IT &amp; Security | mpark | Enabled | 2023-02-06 | 2026-05-29T20:22:00Z |   | FIDO2 key | Backup administrator |   |
| adm-jrussell | Janice Russell (admin) | Admin | IT &amp; Security | mpark | Enabled | 2025-08-02 | 2026-05-29T14:59:00Z |   | FIDO2 key | Security administrator |   |
| adm-jvargas | Joanna Vargas (admin) | Admin | Product &amp; Development | lhartwell | Enabled | 2024-08-19 | 2026-05-29T12:51:00Z |   | FIDO2 key | Azure subscription owner |   |
| adm-lespinoza | Latoya Espinoza (admin) | Admin | Product &amp; Development | jvargas | Enabled | 2024-08-19 | 2026-05-29T16:40:00Z |   | FIDO2 key | Database administrator |   |
| adm-mdorsey | Maya Dorsey (admin) | Admin | IT &amp; Security | mpark | Enabled | 2023-02-06 | 2026-05-21T15:06:00Z |   | FIDO2 key | Server administrator |   |
| adm-meubanks | Malcolm Eubanks (admin) | Admin | IT &amp; Security | mpark | Enabled | 2023-02-06 | 2026-05-29T11:38:00Z |   | FIDO2 key | Exchange administrator |   |
| adm-mpark | Marilyn Park (admin) | Admin | IT &amp; Security | lhartwell | Enabled | 2023-02-06 | 2026-05-29T16:39:00Z |   | FIDO2 key | Global administrator |   |
| adm-oodom | Omar Odom (admin) | Admin | IT &amp; Security | mpark | Enabled | 2023-02-06 | 2026-05-29T15:45:00Z |   | FIDO2 key | Server administrator |   |
| adm-qweatherly | Quentin Weatherly (admin) | Admin | Product &amp; Development | jvargas | Enabled | 2024-08-19 | 2026-03-09T21:17:00Z |   | FIDO2 key | Database administrator |   |
| adm-sneal | Stephanie Neal (admin) | Admin | IT &amp; Security | mpark | Enabled | 2023-09-01 | 2026-05-29T12:08:00Z |   | FIDO2 key | Intune administrator |   |
| adm-tpatel | Tiffany Patel (admin) | Admin | IT &amp; Security | mpark | Enabled | 2025-12-07 | 2026-05-31T06:23:00Z |   | FIDO2 key | Helpdesk administrator |   |
| adm-vday | Victoria Day (admin) | Admin | IT &amp; Security | mpark | Enabled | 2026-02-02 | 2026-05-29T11:21:00Z |   | FIDO2 key | User administrator |   |
| adm-vdubose | Vanessa Dubose (admin) | Admin | IT &amp; Security | mpark | Enabled | 2026-01-03 | 2026-05-30T14:59:00Z |   | FIDO2 key | User administrator |   |
| aeubanks | Alicia Eubanks | Employee | Residuals &amp; Guild Compliance | divey | Enabled | 2026-05-20 |   |   |   |   |   |
| afoster | Andre Foster | Employee | Payroll Operations | gsanders | Enabled | 2019-08-17 | 2026-05-31T19:09:00Z |   | Authenticator push |   |   |
| ahairston | Alicia Hairston | Contractor | Production Accounting | vhuynh | Enabled | 2026-02-18 | 2026-05-29T16:33:00Z |   | Authenticator push |   |   |
| ahargrove | Alicia Hargrove | Employee | Payroll Operations | gsanders | Enabled | 2022-06-06 | 2026-05-29T20:21:00Z |   | Authenticator push; FIDO2 key |   |   |
| alopez | Andre Lopez | Employee | Client Services | wmercado | Enabled | 2021-06-18 | 2026-05-29T11:21:00Z |   | Authenticator push |   |   |
| amercado | Angela Mercado | Employee | Client Services | wmercado | Enabled | 2026-05-18 | 2026-05-29T13:04:00Z |   | Authenticator push |   |   |
| anorwood | Alicia Norwood | Employee | Payroll Operations | gsanders | Enabled | 2019-10-24 | 2026-05-29T19:21:00Z |   | Authenticator push |   |   |
| aodom | Alicia Odom | Employee | IT &amp; Security | mpark | Enabled | 2023-08-19 | 2026-05-29T15:43:00Z |   | Authenticator push; FIDO2 key |   |   |
| apham | Arjun Pham | Employee | Sales | nvickers | Enabled | 2022-09-29 | 2026-05-29T21:14:00Z |   | Authenticator push |   |   |
| asimmons | Adam Simmons | Employee | IT &amp; Security | mpark | Enabled | 2020-12-29 | 2026-05-29T16:46:00Z |   | Authenticator push; FIDO2 key |   |   |
| avarner | Andre Varner | Employee | Production Accounting | vhuynh | Enabled | 2021-11-11 | 2026-05-29T13:09:00Z |   | Authenticator push |   |   |
| avickers | Arjun Vickers | Employee | Tax &amp; Incentives | bbryant | Enabled | 2020-04-04 | 2026-05-29T16:36:00Z |   | Authenticator push |   |   |
| bbryant | Bianca Bryant | Employee | Tax &amp; Incentives | lhartwell | Enabled | 2025-03-11 | 2026-05-29T17:23:00Z |   | Authenticator push; FIDO2 key |   |   |
| bcoleman | Brian Coleman | Employee | Production Accounting | vhuynh | Enabled | 2020-06-26 | 2026-05-29T14:26:00Z |   | Authenticator push; FIDO2 key |   |   |
| bg-admin01 | Emergency access 01 | Emergency | IT &amp; Security | mpark | Enabled | 2023-02-06 | 2026-03-17T14:31:00Z |   | FIDO2 key | Global administrator |   |
| bg-admin02 | Emergency access 02 | Emergency | IT &amp; Security | mpark | Enabled | 2023-02-06 | 2026-03-17T14:25:00Z |   | FIDO2 key | Global administrator |   |
| bgupta | Brian Gupta | Employee | Production Accounting | vhuynh | Enabled | 2025-07-23 | 2026-05-29T17:02:00Z |   | Authenticator push |   |   |
| bkaur | Brian Kaur | Contractor | Production Accounting | vhuynh | Enabled | 2025-04-26 | 2026-05-29T20:15:00Z |   | Authenticator push |   |   |
| bnguyen | Brian Nguyen | Employee | Human Resources | nevans | Enabled | 2025-06-12 | 2026-05-29T16:51:00Z |   | Authenticator push; FIDO2 key |   |   |
| bperry | Brittany Perry | Employee | IT &amp; Security | mpark | Enabled | 2021-07-17 | 2026-05-29T13:26:00Z |   | Authenticator push; FIDO2 key |   |   |
| bpham | Brian Pham | Employee | Production Accounting | vhuynh | Enabled | 2024-05-24 | 2026-05-10T13:20:00Z |   | Authenticator push |   |   |
| bvaughn | Bianca Vaughn | Employee | Client Services | wmercado | Enabled | 2023-07-10 | 2026-05-29T14:19:00Z |   | Authenticator push |   |   |
| bwhitaker | Brian Whitaker | Employee | Tax &amp; Incentives | bbryant | Enabled | 2019-09-14 | 2026-05-29T18:36:00Z |   | Authenticator push |   |   |
| careers | careers | Shared mailbox |   |   | Enabled | 2020-06-15 |   |   |   |   |   |
| cashford | Carmen Ashford | Employee | Production Accounting | vhuynh | Enabled | 2025-08-08 | 2026-05-29T20:10:00Z |   | Authenticator push |   |   |
| ccoleman | Curtis Coleman | Employee | Payroll Operations | gsanders | Enabled | 2022-03-18 | 2026-05-31T05:03:00Z |   | Authenticator push |   |   |
| cdelgado | Cedric Delgado | Employee | Finance | kromero | Enabled | 2023-06-10 | 2026-05-29T19:08:00Z |   | Authenticator push |   |   |
| cdorsey | Carmen Dorsey | Employee | Payroll Operations | gsanders | Enabled | 2020-04-05 | 2026-05-29T21:05:00Z |   | Authenticator push |   |   |
| cford | Cynthia Ford | Employee | IT &amp; Security | mpark | Enabled | 2020-12-28 | 2026-05-29T13:45:00Z |   | Authenticator push; FIDO2 key |   |   |
| chargrove | Colin Hargrove | Employee | Human Resources |   | Disabled | 2022-09-16 | 2026-03-08T17:25:00Z | 2026-03-10T00:13:00Z | Authenticator push |   |   |
| cholloway | Carlos Holloway | Employee | Sales | nvickers | Enabled | 2019-06-21 | 2026-05-30T20:17:00Z |   | Authenticator push |   |   |
| cjoyner | Cedric Joyner | Employee | Client Services | wmercado | Enabled | 2025-06-21 | 2026-05-29T17:08:00Z |   | Authenticator push; SMS |   |   |
| clientservices | clientservices | Shared mailbox |   |   | Enabled | 2020-06-15 |   |   |   |   |   |
| clockhart | Carmen Lockhart | Employee | Client Services | wmercado | Enabled | 2026-05-18 | 2026-05-29T18:35:00Z |   | Authenticator push |   |   |
| cmercado | Carmen Mercado | Employee | Production Accounting | vhuynh | Enabled | 2023-07-01 | 2026-05-29T16:06:00Z |   | Authenticator push |   |   |
| cmoreno | Carlos Moreno | Contractor | Production Accounting | vhuynh | Enabled | 2025-11-03 | 2026-02-26T15:40:00Z |   | Authenticator push |   |   |
| cnorwood | Carmen Norwood | Employee | Client Services | wmercado | Enabled | 2021-07-28 | 2026-05-29T16:30:00Z |   | Authenticator push |   |   |

… (258 more rows in the original file)

## phishing\_sim\_PS-2026-05.csv

[Open the file](inputs/phishing_sim_PS-2026-05.csv) · CSV table, 27 KB

| campaign\_id | recipient | department | worker\_type | sent\_utc | delivery\_status | opened | clicked\_utc | click\_source | credentials\_entered | reported\_utc |
|---|---|---|---|---|---|---|---|---|---|---|
| PS-2026-05 | aabbott@candlerpayroll.com | Client Services | Employee | 2026-05-19T14:34:20Z | Delivered | Y |   |   | N | 2026-05-20T04:07:20Z |
| PS-2026-05 | achavez@candlerpayroll.com | Payroll Operations | Employee | 2026-05-19T14:30:27Z | Delivered | Y |   |   | N |   |
| PS-2026-05 | acoleman@candlerpayroll.com | Production Accounting | Employee | 2026-05-19T14:15:55Z | Delivered | Y |   |   | N | 2026-05-20T01:57:55Z |
| PS-2026-05 | afoster@candlerpayroll.com | Payroll Operations | Employee | 2026-05-19T14:29:40Z | Delivered | Y |   |   | N |   |
| PS-2026-05 | ahairston@candlerpayroll.com | Production Accounting | Contractor | 2026-05-19T14:06:12Z | Delivered | Y |   |   | N | 2026-05-20T02:45:12Z |
| PS-2026-05 | ahargrove@candlerpayroll.com | Payroll Operations | Employee | 2026-05-19T14:34:16Z | Delivered | Y |   |   | N |   |
| PS-2026-05 | alopez@candlerpayroll.com | Client Services | Employee | 2026-05-19T14:39:06Z | Delivered | Y |   |   | N | 2026-05-20T07:14:06Z |
| PS-2026-05 | anorwood@candlerpayroll.com | Payroll Operations | Employee | 2026-05-19T14:14:13Z | Delivered | N |   |   | N |   |
| PS-2026-05 | aodom@candlerpayroll.com | IT &amp; Security | Employee | 2026-05-19T14:06:51Z | Delivered | Y |   |   | N | 2026-05-20T05:02:51Z |
| PS-2026-05 | apham@candlerpayroll.com | Sales | Employee | 2026-05-19T14:13:46Z | Delivered | Y |   |   | N | 2026-05-19T20:11:46Z |
| PS-2026-05 | asimmons@candlerpayroll.com | IT &amp; Security | Employee | 2026-05-19T14:09:11Z | Bounced | N |   |   | N |   |
| PS-2026-05 | avarner@candlerpayroll.com | Production Accounting | Employee | 2026-05-19T14:32:27Z | Delivered | Y |   |   | N | 2026-05-19T23:03:27Z |
| PS-2026-05 | avickers@candlerpayroll.com | Tax &amp; Incentives | Employee | 2026-05-19T14:11:46Z | Delivered | N |   |   | N |   |
| PS-2026-05 | bbryant@candlerpayroll.com | Tax &amp; Incentives | Employee | 2026-05-19T14:17:30Z | Delivered | Y |   |   | N |   |
| PS-2026-05 | bcoleman@candlerpayroll.com | Production Accounting | Employee | 2026-05-19T14:35:12Z | Delivered | Y | 2026-05-20T02:07:12Z | Browser | N | 2026-05-20T19:23:12Z |
| PS-2026-05 | bgupta@candlerpayroll.com | Production Accounting | Employee | 2026-05-19T14:37:05Z | Delivered | Y |   |   | N | 2026-05-19T17:18:05Z |
| PS-2026-05 | bkaur@candlerpayroll.com | Production Accounting | Contractor | 2026-05-19T14:16:01Z | Delivered | Y |   |   | N | 2026-05-19T22:31:01Z |
| PS-2026-05 | bnguyen@candlerpayroll.com | Human Resources | Employee | 2026-05-19T14:35:48Z | Delivered | Y |   |   | N | 2026-05-19T22:22:48Z |
| PS-2026-05 | bperry@candlerpayroll.com | IT &amp; Security | Employee | 2026-05-19T14:28:44Z | Delivered | Y |   |   | N |   |
| PS-2026-05 | bpham@candlerpayroll.com | Production Accounting | Employee | 2026-05-19T14:38:19Z | Delivered | Y |   |   | N |   |
| PS-2026-05 | bvaughn@candlerpayroll.com | Client Services | Employee | 2026-05-19T14:17:06Z | Bounced | N |   |   | N |   |
| PS-2026-05 | bwhitaker@candlerpayroll.com | Tax &amp; Incentives | Employee | 2026-05-19T14:22:07Z | Delivered | N |   |   | N |   |
| PS-2026-05 | cashford@candlerpayroll.com | Production Accounting | Employee | 2026-05-19T14:22:48Z | Delivered | Y |   |   | N | 2026-05-20T07:20:48Z |
| PS-2026-05 | ccoleman@candlerpayroll.com | Payroll Operations | Employee | 2026-05-19T14:12:54Z | Delivered | Y |   |   | N |   |
| PS-2026-05 | cdelgado@candlerpayroll.com | Finance | Employee | 2026-05-19T14:02:01Z | Delivered | Y |   |   | N | 2026-05-19T15:23:01Z |
| PS-2026-05 | cdorsey@candlerpayroll.com | Payroll Operations | Employee | 2026-05-19T14:29:48Z | Delivered | Y | 2026-05-19T14:29:50Z | Link scanner | N |   |
| PS-2026-05 | cford@candlerpayroll.com | IT &amp; Security | Employee | 2026-05-19T14:03:24Z | Delivered | N |   |   | N |   |
| PS-2026-05 | cholloway@candlerpayroll.com | Sales | Employee | 2026-05-19T14:12:38Z | Delivered | Y |   |   | N | 2026-05-19T23:24:38Z |
| PS-2026-05 | cjoyner@candlerpayroll.com | Client Services | Employee | 2026-05-19T14:17:24Z | Delivered | Y |   |   | N | 2026-05-19T14:40:24Z |
| PS-2026-05 | cmercado@candlerpayroll.com | Production Accounting | Employee | 2026-05-19T14:39:24Z | Delivered | Y |   |   | N | 2026-05-20T08:48:24Z |
| PS-2026-05 | cmoreno@candlerpayroll.com | Production Accounting | Contractor | 2026-05-19T14:20:09Z | Delivered | N |   |   | N |   |
| PS-2026-05 | cnorwood@candlerpayroll.com | Client Services | Employee | 2026-05-19T14:24:53Z | Delivered | Y |   |   | N | 2026-05-19T18:20:53Z |
| PS-2026-05 | cokafor@candlerpayroll.com | Residuals &amp; Guild Compliance | Employee | 2026-05-19T14:10:52Z | Delivered | Y |   |   | N |   |
| PS-2026-05 | cortega@candlerpayroll.com | Tax &amp; Incentives | Employee | 2026-05-19T14:09:42Z | Delivered | Y |   |   | N | 2026-05-20T00:36:42Z |
| PS-2026-05 | cpettway@candlerpayroll.com | Production Accounting | Employee | 2026-05-19T14:36:14Z | Delivered | Y |   |   | N |   |
| PS-2026-05 | ctillman@candlerpayroll.com | Residuals &amp; Guild Compliance | Employee | 2026-05-19T14:30:53Z | Delivered | Y |   |   | N | 2026-05-19T16:27:53Z |
| PS-2026-05 | cwimberly@candlerpayroll.com | IT &amp; Security | Employee | 2026-05-19T14:01:51Z | Delivered | Y |   |   | N |   |
| PS-2026-05 | dchavez@candlerpayroll.com | Client Services | Employee | 2026-05-19T14:09:38Z | Delivered | Y | 2026-05-20T00:35:38Z | Browser | N | 2026-05-20T03:18:38Z |
| PS-2026-05 | dcochran@candlerpayroll.com | Tax &amp; Incentives | Employee | 2026-05-19T14:25:54Z | Delivered | Y |   |   | N | 2026-05-19T15:04:54Z |
| PS-2026-05 | ddubose@candlerpayroll.com | Product &amp; Development | Contractor | 2026-05-19T14:24:29Z | Delivered | N |   |   | N |   |
| PS-2026-05 | deubanks@candlerpayroll.com | Payroll Operations | Contractor | 2026-05-19T14:25:37Z | Delivered | Y |   |   | N |   |
| PS-2026-05 | dfulton@candlerpayroll.com | Payroll Operations | Employee | 2026-05-19T14:10:28Z | Delivered | Y |   |   | N | 2026-05-19T16:44:28Z |
| PS-2026-05 | dgoolsby@candlerpayroll.com | Client Services | Employee | 2026-05-19T14:01:28Z | Delivered | Y |   |   | N |   |
| PS-2026-05 | dgupta@candlerpayroll.com | Tax &amp; Incentives | Employee | 2026-05-19T14:14:27Z | Delivered | Y | 2026-05-19T14:14:30Z | Link scanner | N | 2026-05-20T11:30:27Z |
| PS-2026-05 | divey@candlerpayroll.com | Residuals &amp; Guild Compliance | Employee | 2026-05-19T14:17:28Z | Delivered | N |   |   | N |   |
| PS-2026-05 | djenkins@candlerpayroll.com | Payroll Operations | Employee | 2026-05-19T14:04:48Z | Delivered | N |   |   | N |   |
| PS-2026-05 | djernigan@candlerpayroll.com | Production Accounting | Employee | 2026-05-19T14:29:37Z | Delivered | Y |   |   | N |   |
| PS-2026-05 | dkendrick@candlerpayroll.com | Production Accounting | Employee | 2026-05-19T14:29:45Z | Delivered | Y |   |   | N | 2026-05-19T17:17:45Z |
| PS-2026-05 | dmercado@candlerpayroll.com | Residuals &amp; Guild Compliance | Employee | 2026-05-19T14:25:14Z | Delivered | Y |   |   | N |   |
| PS-2026-05 | dosborne@candlerpayroll.com | Residuals &amp; Guild Compliance | Employee | 2026-05-19T14:38:06Z | Delivered | Y |   |   | N | 2026-05-20T03:30:06Z |
| PS-2026-05 | dpham@candlerpayroll.com | Tax &amp; Incentives | Employee | 2026-05-19T14:38:10Z | Delivered | Y |   |   | N | 2026-05-19T23:39:10Z |
| PS-2026-05 | dtate@candlerpayroll.com | Client Services | Employee | 2026-05-19T14:22:19Z | Delivered | Y |   |   | N | 2026-05-20T02:11:19Z |
| PS-2026-05 | dtillman@candlerpayroll.com | Payroll Operations | Contractor | 2026-05-19T14:07:57Z | Delivered | Y |   |   | N | 2026-05-19T23:29:57Z |
| PS-2026-05 | dvargas@candlerpayroll.com | Payroll Operations | Employee | 2026-05-19T14:36:15Z | Delivered | Y |   |   | N | 2026-05-19T22:57:15Z |
| PS-2026-05 | dvickers@candlerpayroll.com | Payroll Operations | Employee | 2026-05-19T14:04:23Z | Delivered | Y |   |   | N | 2026-05-19T15:15:23Z |
| PS-2026-05 | ebennett@candlerpayroll.com | Production Accounting | Employee | 2026-05-19T14:14:59Z | Delivered | Y | 2026-05-19T18:51:59Z | Browser | Y |   |
| PS-2026-05 | edubose@candlerpayroll.com | Client Services | Employee | 2026-05-19T14:22:15Z | Delivered | Y |   |   | N | 2026-05-20T11:36:15Z |
| PS-2026-05 | efleming@candlerpayroll.com | Production Accounting | Employee | 2026-05-19T14:06:59Z | Delivered | Y |   |   | N | 2026-05-19T23:23:59Z |
| PS-2026-05 | ejenkins@candlerpayroll.com | Payroll Operations | Contractor | 2026-05-19T14:20:56Z | Delivered | N |   |   | N |   |

… (175 more rows in the original file)

## siem\_alerts\_2026-05.csv

[Open the file](inputs/siem_alerts_2026-05.csv) · CSV table, 40 KB

| alert\_id | created\_utc | severity | rule | source | entity | acknowledged\_utc | contained\_utc | closed\_utc | disposition | analyst | closure\_note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| AL-90418 | 2026-05-01T18:56:19Z | Medium | User-reported phishing message | Email | ebennett | 2026-05-01T19:47:35Z |   | 2026-05-01T20:46:19Z | False positive | mdr-tier1 | Marketing mail, not malicious |
| AL-90420 | 2026-05-01T21:26:21Z | High | Malicious file quarantined | EDR | CEP-L620MLR | 2026-05-01T21:35:30Z |   | 2026-05-02T04:08:08Z | False positive | jrussell | Installer flagged by heuristic, vendor signed |
| AL-90422 | 2026-05-01T21:43:09Z | Medium | Outbound connection to known-bad address | Firewall | CEP-LZ2HGNV | 2026-05-01T22:35:50Z |   | 2026-05-02T03:56:11Z | False positive | mdr-tier1 | Feed entry out of date |
| AL-90424 | 2026-05-01T22:41:21Z | Medium | User-reported phishing message | Email | bkaur | 2026-05-01T23:57:39Z | 2026-05-02T07:39:33Z | 2026-05-02T09:56:36Z | True positive | jrussell | Malicious, pulled from all mailboxes |
| AL-90426 | 2026-05-01T22:42:45Z | High | Malicious file quarantined | EDR | CEP-L1PB892 | 2026-05-01T22:52:21Z | 2026-05-02T00:34:15Z | 2026-05-02T06:14:11Z | True positive | jrussell | Malware confirmed, file removed, host scanned |
| AL-90428 | 2026-05-01T22:43:48Z | Medium | Outbound connection to known-bad address | Firewall | CEP-LSXJVD8 | 2026-05-01T23:07:54Z |   | 2026-05-02T11:14:06Z | False positive | jrussell | Feed entry out of date |
| AL-90430 | 2026-05-01T22:49:50Z | Critical | Bank detail change after new-device sign-in | Payroll app | plopez | 2026-05-01T22:51:45Z |   | 2026-05-02T01:52:15Z | False positive | jrussell | Crew member confirmed change by phone |
| AL-90431 | 2026-05-02T13:45:40Z | Medium | User-reported phishing message | Email | ikowalski | 2026-05-02T14:13:24Z | 2026-05-02T20:39:15Z | 2026-05-03T00:24:06Z | True positive | mdr-tier1 | Malicious, pulled from all mailboxes |
| AL-90433 | 2026-05-02T18:28:23Z | High | Repeated MFA denials | Identity | twimberly | 2026-05-02T18:44:22Z |   | 2026-05-03T03:35:41Z | False positive | jrussell | New phone, old prompts timing out |
| AL-90435 | 2026-05-03T02:37:13Z | High | Inbox forwarding rule to external address | Email | cmercado | 2026-05-03T02:46:47Z |   | 2026-05-03T06:42:01Z | Duplicate | mdr-tier1 | Merged into earlier alert |
| AL-90437 | 2026-05-03T03:22:07Z | Medium | Impossible travel sign-in | Identity | cjoyner | 2026-05-03T03:49:50Z |   | 2026-05-03T05:00:10Z | False positive | jrussell | Carrier egress, user confirmed by phone |
| AL-90438 | 2026-05-03T04:57:22Z | High | Malicious file quarantined | EDR | CEP-LTHVKTX | 2026-05-03T05:27:30Z | 2026-05-03T08:01:55Z | 2026-05-03T09:23:43Z | True positive | mdr-tier1 | Malware confirmed, file removed, host scanned |
| AL-90440 | 2026-05-03T10:03:02Z | Medium | User-reported phishing message | Email | ssatterfield | 2026-05-03T10:54:33Z | 2026-05-03T14:03:37Z | 2026-05-03T20:31:27Z | True positive | cford | Malicious, pulled from all mailboxes |
| AL-90441 | 2026-05-04T01:48:04Z | Medium | Large upload to personal cloud storage | Cloud | ryoungblood | 2026-05-04T02:33:16Z |   | 2026-05-04T06:25:34Z | False positive | mdr-tier1 | Upload to production Dropbox, approved |
| AL-90443 | 2026-05-04T01:51:37Z | High | Malicious file quarantined | EDR | CEP-LCRGYS3 | 2026-05-04T02:00:49Z | 2026-05-04T11:55:56Z | 2026-05-04T16:57:15Z | True positive | jrussell | Malware confirmed, file removed, host scanned |
| AL-90445 | 2026-05-04T10:50:04Z | High | Repeated MFA denials | Identity | cdorsey | 2026-05-04T11:04:06Z | 2026-05-04T14:26:15Z | 2026-05-04T15:32:34Z | True positive | jrussell | Password was compromised, reset |
| AL-90447 | 2026-05-04T12:29:48Z | High | Password spray against sign-in page | Identity | lzamora | 2026-05-04T12:39:05Z |   | 2026-05-04T14:29:29Z | False positive | jrussell | Expired password on a phone retrying |
| AL-90448 | 2026-05-04T13:48:03Z | Medium | Impossible travel sign-in | Identity | tsewell | 2026-05-04T15:06:33Z |   | 2026-05-04T17:09:18Z | False positive | mdr-tier1 | Carrier egress, user confirmed by phone |
| AL-90449 | 2026-05-04T15:06:01Z | Medium | User-reported phishing message | Email | cwimberly | 2026-05-04T15:21:20Z | 2026-05-04T16:45:55Z | 2026-05-04T19:03:40Z | True positive | mdr-tier1 | Malicious, pulled from all mailboxes |
| AL-90450 | 2026-05-04T16:48:44Z | Medium | Outbound connection to known-bad address | Firewall | CEP-LLG32MP | 2026-05-04T17:03:32Z |   | 2026-05-04T21:34:56Z | False positive | mdr-tier1 | Shared hosting address, site is benign |
| AL-90451 | 2026-05-04T17:22:49Z | Medium | Large upload to personal cloud storage | Cloud | dpham | 2026-05-04T18:10:22Z |   | 2026-05-05T02:56:12Z | False positive | cford | Studio-owned share, approved client transfer |
| AL-90452 | 2026-05-04T20:26:54Z | Critical | Bank detail change after new-device sign-in | Payroll app | bkaur | 2026-05-04T20:34:06Z |   | 2026-05-05T00:31:07Z | False positive | mdr-tier1 | New phone, change confirmed by payroll contact |
| AL-90453 | 2026-05-04T20:45:36Z | High | Privileged role assigned outside change window | Identity | pyoungblood | 2026-05-04T20:54:10Z |   | 2026-05-04T22:54:11Z | False positive | mdr-tier1 | Emergency change approved by A. Simmons |
| AL-90455 | 2026-05-05T03:28:50Z | Medium | User-reported phishing message | Email | mramirez | 2026-05-05T04:04:08Z | 2026-05-05T06:05:20Z | 2026-05-05T11:50:35Z | True positive | mdr-tier1 | Malicious, pulled from all mailboxes |
| AL-90457 | 2026-05-05T13:50:07Z | Medium | User-reported phishing message | Email | mlopez | 2026-05-05T14:19:53Z |   | 2026-05-05T19:35:47Z | False positive | cford | Legitimate vendor invoice |
| AL-90459 | 2026-05-05T14:46:38Z | Medium | Impossible travel sign-in | Identity | nhargrove | 2026-05-05T16:33:59Z |   | 2026-05-05T19:29:06Z | False positive | jrussell | Studio guest Wi-Fi routes through LA, user confirmed |
| AL-90461 | 2026-05-05T18:03:43Z | Critical | Bank detail change after new-device sign-in | Payroll app | meubanks | 2026-05-05T18:11:59Z |   | 2026-05-05T19:46:52Z | False positive | jrussell | New phone, change confirmed by payroll contact |
| AL-90462 | 2026-05-05T18:06:06Z | Medium | Impossible travel sign-in | Identity | tjernigan | 2026-05-05T18:29:59Z |   | 2026-05-05T21:44:35Z | False positive | jrussell | User on location, phone on carrier egress out of region |
| AL-90464 | 2026-05-05T19:35:13Z | High | Suspicious PowerShell execution | EDR | CEP-L8KPGCP | 2026-05-05T20:24:32Z |   | 2026-05-05T22:11:06Z | False positive | mdr-tier1 | Payroll Apps deployment script, known |
| AL-90465 | 2026-05-05T20:16:11Z | Medium | Impossible travel sign-in | Identity | pweatherly | 2026-05-05T23:10:02Z |   | 2026-05-06T04:59:18Z | False positive | jrussell | Studio guest Wi-Fi routes through LA, user confirmed |
| AL-90467 | 2026-05-05T21:02:19Z | Medium | Large upload to personal cloud storage | Cloud | sgoolsby | 2026-05-05T22:39:40Z | 2026-05-06T01:19:19Z | 2026-05-06T02:17:09Z | True positive | mdr-tier1 | Policy breach, files removed, manager told |
| AL-90469 | 2026-05-05T21:26:35Z | Medium | Outbound connection to known-bad address | Firewall | CEP-LJ3DPYF | 2026-05-05T23:23:50Z |   | 2026-05-06T05:21:07Z | False positive | jrussell | Feed entry out of date |
| AL-90470 | 2026-05-05T21:48:01Z | Medium | Outbound connection to known-bad address | Firewall | CEP-LZ60ST0 | 2026-05-05T22:39:28Z | 2026-05-06T04:04:29Z | 2026-05-06T07:49:40Z | True positive | cford | Destination blocked, host scanned |
| AL-90471 | 2026-05-06T00:58:34Z | Medium | Outbound connection to known-bad address | Firewall | CEP-LN9S95J | 2026-05-06T01:49:37Z |   | 2026-05-06T13:44:22Z | False positive | mdr-tier1 | Shared hosting address, site is benign |
| AL-90472 | 2026-05-06T02:00:51Z | High | Inbox forwarding rule to external address | Email | jhuynh | 2026-05-06T02:11:15Z | 2026-05-06T04:06:45Z | 2026-05-06T06:28:49Z | True positive | mdr-tier1 | Rule removed, password reset |
| AL-90474 | 2026-05-06T08:52:19Z | Medium | Impossible travel sign-in | Identity | pbrantley | 2026-05-06T09:25:05Z | 2026-05-06T14:02:38Z | 2026-05-06T14:49:32Z | True positive | mdr-tier1 | Session token stolen via phish, sessions revoked |
| AL-90475 | 2026-05-06T12:19:03Z | Medium | Large upload to personal cloud storage | Cloud | hwhitaker | 2026-05-06T12:43:04Z |   | 2026-05-06T17:35:36Z | False positive | jrussell | Upload to production Dropbox, approved |
| AL-90476 | 2026-05-06T13:46:30Z | High | Inbox forwarding rule to external address | Email | pokafor | 2026-05-06T13:53:18Z |   | 2026-05-06T16:30:46Z | False positive | mdr-tier1 | Forward to studio address approved by manager |
| AL-90478 | 2026-05-06T15:36:31Z | High | Password spray against sign-in page | Identity | tashford | 2026-05-06T15:40:13Z |   | 2026-05-07T01:12:32Z | False positive | jrussell | Expired password on a phone retrying |
| AL-90480 | 2026-05-06T15:43:31Z | Medium | Impossible travel sign-in | Identity | qthornton | 2026-05-06T16:53:13Z |   | 2026-05-06T20:10:47Z | False positive | mdr-tier1 | Studio guest Wi-Fi routes through LA, user confirmed |
| AL-90481 | 2026-05-06T15:47:03Z | Medium | User-reported phishing message | Email | jvaughn | 2026-05-06T17:07:02Z |   | 2026-05-07T08:11:22Z | False positive | jrussell | Genuine studio message |
| AL-90483 | 2026-05-06T16:23:36Z | Medium | Impossible travel sign-in | Identity | ptorres | 2026-05-06T16:54:00Z |   | 2026-05-06T18:20:45Z | False positive | cford | VPN exit in another state, user confirmed |
| AL-90484 | 2026-05-06T17:43:48Z | Medium | Impossible travel sign-in | Identity | alopez | 2026-05-06T18:52:52Z |   | 2026-05-06T20:18:05Z | False positive | jrussell | Carrier egress, user confirmed by phone |
| AL-90485 | 2026-05-06T18:49:57Z | High | Malicious file quarantined | EDR | CEP-L0QZ92C | 2026-05-06T19:09:00Z |   | 2026-05-07T02:09:33Z | False positive | mdr-tier1 | Guild rate table macro, known good |
| AL-90486 | 2026-05-06T19:15:54Z | High | Password spray against sign-in page | Identity | dtate | 2026-05-06T19:26:11Z |   | 2026-05-06T21:55:10Z | Duplicate | mdr-tier1 | Merged into earlier alert |
| AL-90488 | 2026-05-06T22:03:40Z | High | Repeated MFA denials | Identity | sgoolsby | 2026-05-06T22:10:38Z | 2026-05-06T23:17:06Z | 2026-05-07T03:26:58Z | True positive | jrussell | Password was compromised, reset |
| AL-90490 | 2026-05-06T22:59:51Z | Medium | Large upload to personal cloud storage | Cloud | tlattimore | 2026-05-07T01:36:13Z | 2026-05-07T04:17:50Z | 2026-05-07T17:19:44Z | True positive | mdr-tier1 | Policy breach, files removed, manager told |
| AL-90492 | 2026-05-06T23:04:52Z | Medium | Outbound connection to known-bad address | Firewall | CEP-DD0MMCK | 2026-05-07T01:35:43Z |   | 2026-05-07T07:01:27Z | False positive | jrussell | Ad network address, no payload |
| AL-90493 | 2026-05-07T05:01:22Z | Medium | Large upload to personal cloud storage | Cloud | opham | 2026-05-07T08:43:08Z |   | 2026-05-07T10:22:43Z | False positive | cford | Upload to production Dropbox, approved |
| AL-90495 | 2026-05-07T14:05:02Z | High | Suspicious PowerShell execution | EDR | CEP-L9X6P64 | 2026-05-07T14:18:37Z |   | 2026-05-07T15:29:30Z | False positive | cford | Admin script run by Infrastructure |
| AL-90496 | 2026-05-07T14:08:42Z | Medium | Impossible travel sign-in | Identity | mneal | 2026-05-07T14:55:55Z |   | 2026-05-07T16:37:48Z | False positive | jrussell | Studio guest Wi-Fi routes through LA, user confirmed |
| AL-90498 | 2026-05-07T17:58:55Z | High | Inbox forwarding rule to external address | Email | afoster | 2026-05-07T18:03:13Z | 2026-05-07T20:43:46Z | 2026-05-07T22:35:00Z | True positive | cford | Rule removed, password reset |
| AL-90500 | 2026-05-07T19:34:29Z | Medium | Large upload to personal cloud storage | Cloud | wsatterfield | 2026-05-07T20:09:13Z |   | 2026-05-07T23:19:48Z | False positive | jrussell | Upload to production Dropbox, approved |
| AL-90502 | 2026-05-08T00:59:43Z | Medium | Impossible travel sign-in | Identity | dchavez | 2026-05-08T01:56:40Z | 2026-05-08T08:38:46Z | 2026-05-08T15:54:54Z | True positive | jrussell | Session token stolen via phish, sessions revoked |
| AL-90503 | 2026-05-08T06:50:49Z | High | Suspicious PowerShell execution | EDR | CEP-KIOSK01 | 2026-05-08T08:25:35Z |   | 2026-05-08T12:45:29Z | False positive | cford | Admin script run by Infrastructure |
| AL-90505 | 2026-05-08T13:56:04Z | High | Inbox forwarding rule to external address | Email | twimberly | 2026-05-08T14:03:59Z |   | 2026-05-08T14:55:03Z | False positive | mdr-tier1 | Forward to studio address approved by manager |
| AL-90507 | 2026-05-08T16:38:10Z | High | Malicious file quarantined | EDR | CEP-LNJ2F7J | 2026-05-08T16:49:14Z | 2026-05-08T20:20:34Z | 2026-05-08T23:50:29Z | True positive | mdr-tier1 | Malware confirmed, file removed, host scanned |
| AL-90508 | 2026-05-08T18:48:24Z | Medium | Large upload to personal cloud storage | Cloud | pokafor | 2026-05-08T19:17:25Z |   | 2026-05-08T21:56:27Z | False positive | cford | Studio-owned share, approved client transfer |
| AL-90509 | 2026-05-08T21:49:55Z | Medium | User-reported phishing message | Email | oarnold | 2026-05-08T22:30:13Z | 2026-05-09T04:20:37Z | 2026-05-09T07:16:23Z | True positive | mdr-tier1 | Malicious, pulled from all mailboxes |

… (149 more rows in the original file)

## vuln\_findings\_2026-05.csv

[Open the file](inputs/vuln_findings_2026-05.csv) · CSV table, 65 KB

| finding\_id | hostname | plugin\_id | plugin\_name | severity | cvss | first\_seen | last\_seen | status | closed\_date | closed\_reason | exception\_id | exception\_start | exception\_expires |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F-48215 | CEP-DTSTCSB | 215505 | Zoom Workplace client: out of date | Medium | 6.1 | 2025-11-03 | 2026-05-31 | Open |   |   |   |   |   |
| F-48223 | CEP-LSLC20D | 215462 | Windows unquoted service path | Medium | 6.7 | 2025-11-03 | 2026-05-08 | Closed | 2026-05-09 | Remediated |   |   |   |
| F-48230 | CEP-UAT01 | 215462 | Windows unquoted service path | Medium | 6.7 | 2025-11-03 | 2026-05-06 | Closed | 2026-05-07 | Remediated |   |   |   |
| F-48236 | CEP-DD0MMCK | 215385 | VLC media player: out of date | Medium | 5.5 | 2025-11-05 | 2026-05-26 | Closed | 2026-05-27 | Remediated |   |   |   |
| F-48239 | CEP-DBRFSCC | 215238 | SSL certificate signed with weak key | Medium | 5.9 | 2025-11-07 | 2026-05-23 | Closed | 2026-05-24 | Remediated |   |   |   |
| F-48240 | CEP-LGSZTV2 | 215385 | VLC media player: out of date | Medium | 5.5 | 2025-11-07 | 2026-05-31 | Open |   |   |   |   |   |
| F-48241 | CEP-LZ2HGNV | 215176 | TLS 1.0/1.1 protocol enabled | Medium | 6.5 | 2025-11-07 | 2026-05-31 | Open |   |   |   |   |   |
| F-48243 | CEP-DC02 | 215462 | Windows unquoted service path | Medium | 6.7 | 2025-11-11 | 2026-05-31 | Open |   |   |   |   |   |
| F-48245 | CEP-L0XHFPV | 215467 | curl: out of date (Windows bundled) | Medium | 5.3 | 2025-11-11 | 2026-05-31 | Open |   |   |   |   |   |
| F-48250 | CEP-LCP7TXT | 215505 | Zoom Workplace client: out of date | Medium | 6.1 | 2025-11-11 | 2026-05-28 | Closed | 2026-05-29 | Remediated |   |   |   |
| F-48256 | CEP-LJ0ND1V | 215462 | Windows unquoted service path | Medium | 6.7 | 2025-11-11 | 2026-05-17 | Closed | 2026-05-18 | Remediated |   |   |   |
| F-48263 | CEP-L0DG6TZ | 215238 | SSL certificate signed with weak key | Medium | 5.9 | 2025-11-12 | 2026-05-31 | Open |   |   |   |   |   |
| F-48268 | CEP-LGTZ7M2 | 215462 | Windows unquoted service path | Medium | 6.7 | 2025-11-13 | 2026-05-31 | Open |   |   |   |   |   |
| F-48276 | CEP-LCP7TXT | 215462 | Windows unquoted service path | Medium | 6.7 | 2025-11-16 | 2026-05-31 | Open |   |   |   |   |   |
| F-48277 | CEP-LX85GYV | 215238 | SSL certificate signed with weak key | Medium | 5.9 | 2025-11-16 | 2026-05-31 | Open |   |   |   |   |   |
| F-48281 | CEP-L544N9K | 215176 | TLS 1.0/1.1 protocol enabled | Medium | 6.5 | 2025-11-18 | 2026-05-31 | Open |   |   |   |   |   |
| F-48286 | CEP-LG6R9HQ | 215238 | SSL certificate signed with weak key | Medium | 5.9 | 2025-11-18 | 2026-05-04 | Closed | 2026-05-05 | Remediated |   |   |   |
| F-48289 | CEP-LJWSJMZ | 215462 | Windows unquoted service path | Medium | 6.7 | 2025-11-18 | 2026-05-22 | Closed | 2026-05-23 | Remediated |   |   |   |
| F-48296 | CEP-LGGXW16 | 215341 | Notepad++: out of date | Medium | 5.5 | 2025-11-23 | 2026-05-31 | Open |   |   |   |   |   |
| F-48299 | CEP-LVMXWCM | 215341 | Notepad++: out of date | Medium | 5.5 | 2025-11-23 | 2026-05-31 | Open |   |   |   |   |   |
| F-48304 | CEP-DDW19TX | 215341 | Notepad++: out of date | Medium | 5.5 | 2025-11-24 | 2026-05-31 | Open |   |   |   |   |   |
| F-48309 | CEP-L4MC88W | 215462 | Windows unquoted service path | Medium | 6.7 | 2025-11-24 | 2026-05-24 | Closed | 2026-05-25 | Remediated |   |   |   |
| F-48314 | CEP-LT4PDBG | 215341 | Notepad++: out of date | Medium | 5.5 | 2025-11-24 | 2026-05-31 | Open |   |   |   |   |   |
| F-48318 | CEP-LC8MW8Y | 215462 | Windows unquoted service path | Medium | 6.7 | 2025-11-26 | 2026-05-31 | Open |   |   |   |   |   |
| F-48321 | CEP-LNJ2F7J | 215505 | Zoom Workplace client: out of date | Medium | 6.1 | 2025-11-26 | 2026-05-05 | Closed | 2026-05-06 | Remediated |   |   |   |
| F-48328 | CEP-L6LN69X | 215385 | VLC media player: out of date | Medium | 5.5 | 2025-11-27 | 2026-05-28 | Closed | 2026-05-29 | Remediated |   |   |   |
| F-48332 | CEP-LC41G9X | 215385 | VLC media player: out of date | Medium | 5.5 | 2025-11-28 | 2026-05-27 | Closed | 2026-05-28 | Remediated |   |   |   |
| F-48338 | CEP-LT4PDBG | 215467 | curl: out of date (Windows bundled) | Medium | 5.3 | 2025-11-28 | 2026-05-31 | Open |   |   |   |   |   |
| F-48340 | CEP-L3FYWBW | 215467 | curl: out of date (Windows bundled) | Medium | 5.3 | 2025-11-30 | 2026-05-20 | Closed | 2026-05-21 | Remediated |   |   |   |
| F-48348 | CEP-LBK043C | 215505 | Zoom Workplace client: out of date | Medium | 6.1 | 2025-11-30 | 2026-05-19 | Closed | 2026-05-20 | Remediated |   |   |   |
| F-48349 | CEP-LF3R1L5 | 215505 | Zoom Workplace client: out of date | Medium | 6.1 | 2025-11-30 | 2026-05-21 | Closed | 2026-05-22 | Remediated |   |   |   |
| F-48351 | CEP-LZ60ST0 | 215505 | Zoom Workplace client: out of date | Medium | 6.1 | 2025-11-30 | 2026-05-31 | Open |   |   |   |   |   |
| F-48353 | CEP-L83L3KQ | 215385 | VLC media player: out of date | Medium | 5.5 | 2025-12-02 | 2026-05-31 | Open |   |   |   |   |   |
| F-48357 | CEP-L8N91WW | 215341 | Notepad++: out of date | Medium | 5.5 | 2025-12-02 | 2026-05-31 | Open |   |   |   |   |   |
| F-48361 | CEP-LKX0P2W | 215238 | SSL certificate signed with weak key | Medium | 5.9 | 2025-12-03 | 2026-05-02 | Closed | 2026-05-03 | Remediated |   |   |   |
| F-48362 | CEP-LRT53R4 | 215467 | curl: out of date (Windows bundled) | Medium | 5.3 | 2025-12-03 | 2026-05-29 | Closed | 2026-05-30 | Remediated |   |   |   |
| F-48365 | CEP-DEV01 | 215341 | Notepad++: out of date | Medium | 5.5 | 2025-12-04 | 2026-05-11 | Closed | 2026-05-12 | Remediated |   |   |   |
| F-48373 | CEP-LFS7HR0 | 215238 | SSL certificate signed with weak key | Medium | 5.9 | 2025-12-04 | 2026-05-31 | Open |   |   |   |   |   |
| F-48379 | CEP-L7WRK20 | 215505 | Zoom Workplace client: out of date | Medium | 6.1 | 2025-12-06 | 2026-05-31 | Open |   |   |   |   |   |
| F-48385 | CEP-L8JKXH0 | 215341 | Notepad++: out of date | Medium | 5.5 | 2025-12-07 | 2026-05-13 | Closed | 2026-05-14 | Remediated |   |   |   |
| F-48387 | CEP-LW4PPRZ | 215238 | SSL certificate signed with weak key | Medium | 5.9 | 2025-12-08 | 2026-05-15 | Closed | 2026-05-16 | Remediated |   |   |   |
| F-48389 | CEP-LG5N30Y | 215462 | Windows unquoted service path | Medium | 6.7 | 2025-12-09 | 2026-05-31 | Open |   |   |   |   |   |
| F-48395 | CEP-LY7F5DJ | 215341 | Notepad++: out of date | Medium | 5.5 | 2025-12-09 | 2026-05-31 | Open |   |   |   |   |   |
| F-48400 | CEP-LZ2HGNV | 215467 | curl: out of date (Windows bundled) | Medium | 5.3 | 2025-12-11 | 2026-05-31 | Open |   |   |   |   |   |
| F-48403 | CEP-DNX14SB | 215238 | SSL certificate signed with weak key | Medium | 5.9 | 2025-12-13 | 2026-05-31 | Open |   |   |   |   |   |
| F-48407 | CEP-LXKCN0Q | 215505 | Zoom Workplace client: out of date | Medium | 6.1 | 2025-12-13 | 2026-05-07 | Closed | 2026-05-08 | Remediated |   |   |   |
| F-48408 | CEP-L4TLDKD | 215238 | SSL certificate signed with weak key | Medium | 5.9 | 2025-12-15 | 2026-05-12 | Closed | 2026-05-13 | Remediated |   |   |   |
| F-48415 | CEP-LCW47MG | 215467 | curl: out of date (Windows bundled) | Medium | 5.3 | 2025-12-16 | 2026-05-31 | Open |   |   |   |   |   |
| F-48417 | CEP-LVBXXG6 | 215341 | Notepad++: out of date | Medium | 5.5 | 2025-12-19 | 2026-05-31 | Open |   |   |   |   |   |
| F-48422 | CEP-DC02 | 215238 | SSL certificate signed with weak key | Medium | 5.9 | 2025-12-20 | 2026-05-18 | Closed | 2026-05-19 | Remediated |   |   |   |
| F-48423 | CEP-L7ZLB6P | 215385 | VLC media player: out of date | Medium | 5.5 | 2025-12-22 | 2026-05-31 | Open |   |   |   |   |   |
| F-48426 | CEP-LRXYZ5X | 215238 | SSL certificate signed with weak key | Medium | 5.9 | 2025-12-22 | 2026-05-31 | Open |   |   |   |   |   |
| F-48430 | CEP-LLWVVQ3 | 215505 | Zoom Workplace client: out of date | Medium | 6.1 | 2025-12-24 | 2026-05-31 | Open |   |   |   |   |   |
| F-48438 | CEP-L8JKXH0 | 215505 | Zoom Workplace client: out of date | Medium | 6.1 | 2025-12-25 | 2026-05-31 | Open |   |   |   |   |   |
| F-48443 | CEP-LDGZXN1 | 215341 | Notepad++: out of date | Medium | 5.5 | 2025-12-26 | 2026-05-31 | Open |   |   |   |   |   |
| F-48450 | CEP-LL06535 | 215341 | Notepad++: out of date | Medium | 5.5 | 2025-12-30 | 2026-05-31 | Open |   |   |   |   |   |
| F-48455 | CEP-LSLC20D | 215385 | VLC media player: out of date | Medium | 5.5 | 2025-12-30 | 2026-05-31 | Open |   |   |   |   |   |
| F-48458 | CEP-LXKCN0Q | 215341 | Notepad++: out of date | Medium | 5.5 | 2025-12-30 | 2026-05-09 | Closed | 2026-05-10 | Remediated |   |   |   |
| F-48466 | CEP-LKX0P2W | 215176 | TLS 1.0/1.1 protocol enabled | Medium | 6.5 | 2025-12-31 | 2026-05-27 | Closed | 2026-05-28 | Remediated |   |   |   |

… (445 more rows in the original file)
