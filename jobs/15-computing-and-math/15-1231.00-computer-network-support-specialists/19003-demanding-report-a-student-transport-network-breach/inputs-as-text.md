# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## INC0048213\_ticket\_record.pdf

[Open the file](inputs/INC0048213_ticket_record.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Stratfield Student Transportation, Inc.  |  Service Management  |  printed 2026-11-16 07:58  |  page 1
INC0048213 - Outbound beacon from HQ user subnet
State
Open - report outstanding
Severity
3
Opened
2026-11-10 09:41 Eastern
Opened by
SIEM integration / Henry Morgan
(e119871)
Category
Security / Malware
Assignment
group
Network Support
Status flag
Contained 2026-11-10 16:50
Carrier notified
No
Legal contact
Luz Foster (e102087)
Law enforcement
No
Affected user
Denise Valdez (e118204)
Configuration
item
BPT-LT-2231
Alert payload
rule        : NW-C2-07 Periodic beacon, low-reputation destination
event_time  : 2026-11-10T14:26:08Z
src         : 10.20.14.87
dst         : 192.0.2.201:443  (maps-tilecache.net)
dst_hits_24h: 49 (all sources)   periodicity: 0.93
asset       : BPT-LT-2231   owner: e118204 VALDEZ, DENISE   [enriched 2026-11-10 15:31 EST]
Work notes (oldest first, Eastern time)
Time
By
Note
11-10 09:41
System
Ticket created from alert NW-C2-07.
11-10 10:55
Henry Morgan
Checked the gateway for anything odd over the last two weeks. There is a large
password spray from 2 to 5 November, several thousand failures from hosting providers.
It got a hit: AUTH_OK for e109518 (Grace Silva, Payroll) on 4 November from an address
that is not hers. Treating that as the way in.
11-10 11:05
Henry Morgan
e109518 disabled. Called Grace. She says she had a phone prompt in the middle of the
night and refused it. She cannot work until this is cleared; payroll closes Thursday.
11-10 15:52
Henry Morgan
Traced the source. DHCP has 10.20.14.87 on BPT-LT-2231 at 14:26 today, which is
Denise Valdez's laptop. Agrees with the SIEM asset field. Denise says she has not
opened anything unusual.
11-10 16:05
Henry Morgan
BPT-LT-2231 unplugged and collected. It is in the service desk cage, powered off.
11-10 16:20
Henry Morgan
Recon: 10.10.5.25 made 1,937 connection attempts across the server subnets in the
early hours of 4 November, the same night as the Silva logon. Fits with the intruder
looking around.
11-10 16:38
Henry Morgan
Firewall dashboard, top talkers: BPT-APP14 sent 225.1 GB to 198.51.100.77 on 8
November. Blocked that address and 192.0.2.201 under CHG0031921.
11-10 16:50
Henry Morgan
User disabled, laptop pulled, both addresses blocked. No further alerts from the rule.
Marking contained. Severity 3.
11-12 09:14
Terry Padilla
(e107733) Unrelated? VPN logged me out a few times early last week and asked me to
sign in again. Fine since.
11-13 10:30
Luz Foster
I need to know how many people, in which states, what was taken as opposed to only
looked at, and the dates we are working to. Please do not give me a range unless you tell
me what is at each end of it.
11-13 16:25
Chidi Burns
Answers sent to Opal by email.

--- page 2 of 2 ---
Stratfield Student Transportation, Inc.  |  Service Management  |  printed 2026-11-16 07:58  |  page 2
Time
By
Note
11-14 15:12
Beatriz Wilson
Person index is in the case folder.
11-16 07:05
System
Log exports attached by Ngozi Holmes. All exports cut at 07:00 Eastern.
11-16 07:20
Henry Morgan
BPT-LT-2231 is booked for reimage on Tuesday 17 November at 10:00, then back to
Denise.
```

## SEC-014\_Security\_Incident\_Reporting\_Standard.docx

[Open the file](inputs/SEC-014_Security_Incident_Reporting_Standard.docx) · Word document, 39 KB

| Field      | Value                                                                        |
|------------|------------------------------------------------------------------------------|
| Owner      | Director, Network Operations and Security                                    |
| Approved   | 12 March 2026                                                                |
| Replaces   | Rev 5, 9 January 2025                                                        |
| Applies to | All network, server and endpoint incidents at headquarters and all terminals |

#### 1. Purpose

This standard sets what a security incident report contains, how facts are graded and counted, and who must be told. A report under this standard is the company's record of the incident. Legal, the insurance carrier and outside investigators will rely on it.

#### 2. Terms

| Term            | Meaning in a report                                                                                                            |
|-----------------|--------------------------------------------------------------------------------------------------------------------------------|
| Detection       | The time of the first alert or the first report by a person, whichever is earlier. Later confirmation does not move it.        |
| Confirmed       | Shown directly by a log record or an examined artifact. Cite it.                                                               |
| Probable        | The best explanation of the records, with at least two independent indicators and no record that contradicts it.               |
| Possible        | Consistent with the records but not distinguished from other explanations.                                                     |
| Attempt         | Hostile activity that did not result in access to a system, an account session or data.                                        |
| Contained       | No compromised host, account or session can still be used by the intruder, and no unauthorized traffic is leaving the network. |
| Restricted data | Social Security or taxpayer numbers, license numbers, bank account numbers, medical, drug or alcohol test records.             |

#### 3. Severity

| Level | Any one of these applies                                                                                                                                           |
|-------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1     | Compromise of directory-wide credentials or a domain administrator account; Restricted data on more than 500 people accessed or taken; or an intruder still active |
| 2     | Compromise of a server or of an account with administrative rights on more than one host; or Restricted data on 1 to 500 people accessed or taken                  |
| 3     | Compromise limited to one workstation or one ordinary user account, with no Restricted data involved                                                               |
| 4     | Attempt only                                                                                                                                                       |

#### 4. Evidence and hosts

- No host that is or may be compromised is reimaged, rebuilt, powered off or returned to its user until a disk image and, where the host is running, a memory capture have been taken and the Director has released it.

- Isolation is by switch port, firewall rule or agent. A Severity 1 host is isolated within one hour of being identified.

- Where isolating a host would interrupt pupil transport, the report proposes how service continues and the Director decides. The exposure is limited by other means until then.

#### 5. Report content

The report covers the following. Order and headings are for the author, except that the current status comes first.

- Current status and severity, with the decisions needed and from whom.

- How access was obtained, and how it was extended.

- A timeline of the events that matter.

- Systems, accounts and sessions involved, each graded Confirmed, Probable or Possible.

- Data accessed and data taken, stated separately, with volumes and the number of people.

- Attempts, and activity that was examined and found not to be part of the incident.

- Notifications (section 7).

- Actions in order, each with an owner role and a time.

- What the records cannot show, and what that does to the conclusions.

#### 6. Counting and citing

- Times are given in UTC and in Eastern time.

- Volumes are in decimal gigabytes (1 GB = 1,000,000,000 bytes) as measured on the wire, with the size at rest where it is known.

- A person is counted once however many files they appear in. Counts are broken down by state of residence. People with no address on file are a separate line.

- Every figure in the report can be traced to a file and a filter, row, sequence number or session number. Put the trace in the workbook.

- Employees other than the author and the owners of actions are identified by employee ID. No employee is described as responsible for an incident unless that is Confirmed.

#### 7. Notifications

| Who                                                                                             | When                                           | How the report deals with it                                                                                                                                                      |
|-------------------------------------------------------------------------------------------------|------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Cyber insurance carrier: Long Wharf Specialty, policy CY-44-208163, claims line on the intranet | Within 72 hours of Detection                   | State the deadline and whether it has been met                                                                                                                                    |
| Affected people, and state agencies                                                             | As the law of each state of residence requires | For each state: number of people, the latest date or standard the author understands to apply, what triggers it, and anything that must be offered to the people. Legal confirms. |
| School district customers                                                                       | Only where student records are involved        | State whether they are                                                                                                                                                            |
| Law enforcement                                                                                 | Decision of Legal                              | State what could be handed over                                                                                                                                                   |

#### 8. Revision history

| Rev | Date        | Change                                        |
|-----|-------------|-----------------------------------------------|
| 6   | 12 Mar 2026 | Severity table reworked. Volumes now decimal. |
| 5   | 9 Jan 2025  | Carrier changed.                              |
| 4   | 21 Aug 2023 | Evidence section added after INC0029977.      |

## burns\_servers\_INC0048213.eml

[Open the file](inputs/burns_servers_INC0048213.eml) · email, 2 KB

```
From: Chidi Burns <chidi.burns@stratfieldstudent.com>
To: Opal Sullivan <opal.sullivan@stratfieldstudent.com>
Cc: Luz Foster <luz.foster@stratfieldstudent.com>, Henry Morgan <henry.morgan@stratfieldstudent.com>
Date: Fri, 13 Nov 2026 16:22:41 -0500
Subject: RE: INC0048213 - FS03 and RoutePlan questions

Opal,

Answers to your four questions.

1. My own use of FS03. On Friday 6 November I ran the permission clean-up on the restricted shares (CHG0031902), from a bit after 6 to about 7 in the evening, with a-cburns. I opened a few of the Safety files to check inheritance. If a-cburns shows up on those shares that week, that was me.

2. Encryption. The FS03 data volume has been BitLocker encrypted (XTS-AES 256) since it was built, and the recovery keys are held in the vault. Luz, as I understand it encrypted data is exempt from the state notice laws, so this may come to nothing on your side.

3. RoutePlan (BPT-APP14). Operations will not accept an open-ended outage. It publishes route sheets to all 64 terminals at 04:15 and 12:45 on school days. A terminal that cannot reach it keeps the last sheets it received, and Operations treats those as good to the end of the next school day. After that dispatchers are working from paper. A clean rebuild from the vendor image plus a data reload takes about 14 hours, and the vendor image and the route database on SQL04 are both available. Schools are open every weekday until the Thanksgiving break starts on Thursday the 26th.

4. The route publishing only needs the terminals to reach APP14 on 443, APP14 to reach SQL04, and the map tile service once an hour.

I have not touched APP14, FS03 or the domain controllers since the ticket was opened. Nothing has been rebooted.

Chidi Burns
Senior Systems Administrator, ext. 4417
```

## dhcp\_audit\_BPT-DHCP01.log

[Open the file](inputs/dhcp_audit_BPT-DHCP01.log) · log, 131 KB

```
		Microsoft DHCP Service Activity Log (merged DhcpSrvLog-*.log, scopes 10.20.14.0/23 and 10.42.0.0/16)

Event ID  Meaning
10	A new IP address was leased to a client.
11	A lease was renewed by a client.
12	A lease was released by a client.
24	IP address cleanup operation has begun.
25	IP address cleanup statistics.

ID,Date,Time,Description,IP Address,Host Name,MAC Address,User Name, TransactionID, QResult
24,10/30/26,00:00:07,Database Cleanup Begin,,,,,0,0
25,10/30/26,00:00:09,Database Cleanup End,,,,,0,0
11,10/30/26,06:00:01,Renew,10.20.14.65,BPT-LT-1227.corp.stratfieldstudent.com,6E53FB17F885,,1229020905,0
11,10/30/26,06:00:54,Renew,10.20.14.148,BPT-WS-3150.corp.stratfieldstudent.com,B72FD72FD331,,2494335685,0
11,10/30/26,06:01:28,Renew,10.20.15.204,BPT-LT-2773.corp.stratfieldstudent.com,ADA54DCA4147,,874376480,0
11,10/30/26,06:02:14,Renew,10.20.15.121,BPT-WS-2956.corp.stratfieldstudent.com,F1A8D6E6A735,,418365436,0
11,10/30/26,06:03:26,Renew,10.20.15.182,BPT-WS-3613.corp.stratfieldstudent.com,3C8B435E9080,,274529452,0
11,10/30/26,06:03:26,Renew,10.20.15.51,BPT-WS-1343.corp.stratfieldstudent.com,B04C36288DD4,,2256532620,0
11,10/30/26,06:03:41,Renew,10.20.15.156,BPT-LT-3329.corp.stratfieldstudent.com,81A75D36EA4C,,2941521330,0
11,10/30/26,06:03:43,Renew,10.20.14.181,BPT-LT-2886.corp.stratfieldstudent.com,E97C09FF1F8C,,2342469898,0
11,10/30/26,06:05:01,Renew,10.20.15.111,BPT-LT-1838.corp.stratfieldstudent.com,437ECFDBE0E2,,1523354389,0
11,10/30/26,06:05:31,Renew,10.20.15.168,BPT-LT-2963.corp.stratfieldstudent.com,A0E36193FCC6,,3170245848,0
11,10/30/26,06:05:45,Renew,10.42.7.31,DBY-DISP-07.corp.stratfieldstudent.com,5A31DE5D575C,,1532906104,0
11,10/30/26,06:06:46,Renew,10.20.14.83,BPT-WS-3164.corp.stratfieldstudent.com,0C86D4C38920,,2359540760,0
11,10/30/26,06:07:06,Renew,10.20.15.225,BPT-WS-1334.corp.stratfieldstudent.com,26A758E2ADD9,,2964098792,0
11,10/30/26,06:07:27,Renew,10.20.15.170,BPT-WS-3801.corp.stratfieldstudent.com,7AAF21661456,,1583582141,0
11,10/30/26,06:08:57,Renew,10.20.15.134,BPT-WS-3787.corp.stratfieldstudent.com,377B80C2DE1F,,588016625,0
11,10/30/26,06:09:37,Renew,10.20.14.113,BPT-LT-1029.corp.stratfieldstudent.com,F5336E7DA58A,,693453676,0
11,10/30/26,06:11:03,Renew,10.20.14.170,BPT-LT-2587.corp.stratfieldstudent.com,4DE3AFBFD47E,,3901814957,0
11,10/30/26,06:12:34,Renew,10.20.14.244,BPT-LT-2599.corp.stratfieldstudent.com,4AAA2C4CCCDF,,1680955933,0
11,10/30/26,06:13:44,Renew,10.20.15.195,BPT-WS-1983.corp.stratfieldstudent.com,AF1487F7A84A,,2656414560,0
11,10/30/26,06:14:30,Renew,10.20.14.221,BPT-WS-2264.corp.stratfieldstudent.com,76B822A458BF,,2432566068,0
11,10/30/26,06:15:48,Renew,10.20.14.103,BPT-WS-3826.corp.stratfieldstudent.com,04CCDC05BB92,,3292016299,0
11,10/30/26,06:16:12,Renew,10.20.15.216,BPT-WS-1176.corp.stratfieldstudent.com,6716435A3496,,1955823449,0
11,10/30/26,06:16:56,Renew,10.20.14.170,BPT-LT-2587.corp.stratfieldstudent.com,4DE3AFBFD47E,,3388671323,0
11,10/30/26,06:17:19,Renew,10.20.15.38,BPT-WS-3928.corp.stratfieldstudent.com,B516CCCA562B,,1873567674,0
11,10/30/26,06:17:27,Renew,10.20.14.19,BPT-WS-3262.corp.stratfieldstudent.com,14CCE9B96648,,625341388,0
11,10/30/26,06:17:43,Renew,10.20.15.80,BPT-LT-2696.corp.stratfieldstudent.com,E961A104578B,,1223334753,0
11,10/30/26,06:17:49,Renew,10.20.15.191,BPT-LT-3547.corp.stratfieldstudent.com,E7AF43E4051B,,1293811297,0
11,10/30/26,06:18:10,Renew,10.42.8.41,MLF-DISP-08.corp.stratfieldstudent.com,EBB69137D623,,2700801702,0
11,10/30/26,06:18:13,Renew,10.20.15.238,BPT-WS-1346.corp.stratfieldstudent.com,8D43E23267D8,,3107945392,0
11,10/30/26,06:18:38,Renew,10.20.15.80,BPT-LT-2696.corp.stratfieldstudent.com,E961A104578B,,2663153653,0
11,10/30/26,06:19:10,Renew,10.20.14.220,BPT-LT-3201.corp.stratfieldstudent.com,6482FF84AE1A,,1238812403,0
11,10/30/26,06:19:20,Renew,10.20.14.247,BPT-LT-2344.corp.stratfieldstudent.com,A0441AF6BC01,,1513635968,0
11,10/30/26,06:19:27,Renew,10.20.15.200,BPT-WS-1593.corp.stratfieldstudent.com,8272E819B07C,,3330533628,0
11,10/30/26,06:19:40,Renew,10.20.14.140,BPT-LT-3968.corp.stratfieldstudent.com,CBFE23907BF6,,293556308,0
11,10/30/26,06:20:14,Renew,10.20.14.25,BPT-WS-1901.corp.stratfieldstudent.com,AC009755095C,,931220745,0
11,10/30/26,06:20:57,Renew,10.20.15.211,BPT-LT-2182.corp.stratfieldstudent.com,873B41CA406D,,2176608306,0
11,10/30/26,06:21:50,Renew,10.20.15.209,BPT-LT-2189.corp.stratfieldstudent.com,13838EA296BE,,1068837427,0
11,10/30/26,06:22:22,Renew,10.20.15.22,BPT-WS-3557.corp.stratfieldstudent.com,777B51CE091C,,3207777510,0
11,10/30/26,06:23:19,Renew,10.20.14.210,BPT-LT-3567.corp.stratfieldstudent.com,5C3A38EEF6DC,,190585337,0
11,10/30/26,06:23:26,Renew,10.20.14.247,BPT-LT-2344.corp.stratfieldstudent.com,A0441AF6BC01,,331516278,0
11,10/30/26,06:23:55,Renew,10.20.14.75,BPT-WS-2707.corp.stratfieldstudent.com,7D8CCCE9ED3D,,511349349,0
11,10/30/26,06:24:21,Renew,10.20.14.209,BPT-LT-2028.corp.stratfieldstudent.com,1D585BAFEB6B,,1768539078,0
11,10/30/26,06:24:25,Renew,10.20.15.162,BPT-WS-2563.corp.stratfieldstudent.com,760D01F22ACE,,2099370397,0
11,10/30/26,06:24:35,Renew,10.42.10.47,NHV-DISP-03.corp.stratfieldstudent.com,EA608324BCBC,,3993879498,0
11,10/30/26,06:25:14,Renew,10.20.14.101,BPT-LT-2911.corp.stratfieldstudent.com,F47D70C69835,,2177254440,0
11,10/30/26,06:25:51,Renew,10.20.15.28,BPT-LT-2255.corp.stratfieldstudent.com,8DFB08892F5E,,1739406451,0
11,10/30/26,06:26:16,Renew,10.20.15.201,BPT-LT-3330.corp.stratfieldstudent.com,0D0378D1EFAA,,1499638764,0
11,10/30/26,06:26:23,Renew,10.20.14.213,BPT-WS-2931.corp.stratfieldstudent.com,A2DB76B9BB57,,3401844378,0
11,10/30/26,06:26:33,Renew,10.20.15.221,BPT-LT-3463.corp.stratfieldstudent.com,5B6AA40D3CE4,,2889363132,0
11,10/30/26,06:27:15,Renew,10.20.14.72,BPT-WS-3136.corp.stratfieldstudent.com,858FABE78530,,652953091,0
11,10/30/26,06:27:26,Renew,10.20.15.193,BPT-WS-3107.corp.stratfieldstudent.com,F16A32B1C3C2,,2860161498,0
11,10/30/26,06:27:30,Renew,10.20.15.47,BPT-LT-1781.corp.stratfieldstudent.com,D8339C8402E4,,2899420918,0
11,10/30/26,06:28:29,Renew,10.20.14.191,BPT-WS-1027.corp.stratfieldstudent.com,8A0F2FEB07CB,,465550176,0
11,10/30/26,06:28:55,Renew,10.20.15.195,BPT-WS-1983.corp.stratfieldstudent.com,AF1487F7A84A,,2225259228,0
11,10/30/26,06:29:04,Renew,10.20.15.222,BPT-LT-2740.corp.stratfieldstudent.com,C58B70837733,,3676607842,0
11,10/30/26,06:29:11,Renew,10.20.15.218,BPT-WS-2739.corp.stratfieldstudent.com,6108E4392854,,832283496,0
11,10/30/26,06:29:24,Renew,10.20.14.123,BPT-LT-3002.corp.stratfieldstudent.com,542307725084,,3238183058,0
11,10/30/26,06:29:25,Renew,10.20.14.140,BPT-LT-3968.corp.stratfieldstudent.com,CBFE23907BF6,,2664120613,0
11,10/30/26,06:29:51,Renew,10.20.15.127,BPT-WS-2927.corp.stratfieldstudent.com,064FA0CAF88C,,753030972,0
11,10/30/26,06:30:11,Renew,10.20.15.147,BPT-LT-1932.corp.stratfieldstudent.com,9C2E23627D99,,673557373,0
11,10/30/26,06:30:16,Renew,10.20.14.150,BPT-WS-2391.corp.stratfieldstudent.com,FB46BF34B50F,,2462198513,0
11,10/30/26,06:30:16,Renew,10.20.14.236,BPT-LT-3061.corp.stratfieldstudent.com,5F62D2D968A0,,2727665009,0
11,10/30/26,06:30:41,Renew,10.20.14.128,BPT-LT-1341.corp.stratfieldstudent.com,3C8E11D367BB,,2392001415,0
11,10/30/26,06:30:56,Renew,10.20.15.77,BPT-LT-3194.corp.stratfieldstudent.com,E849F2AFAA41,,1352121742,0
11,10/30/26,06:31:06,Renew,10.42.17.20,PKP-DISP-11.corp.stratfieldstudent.com,7F80ED9B8550,,1706601739,0
11,10/30/26,06:31:26,Renew,10.20.15.165,BPT-LT-2164.corp.stratfieldstudent.com,A9164DD62397,,726890724,0
11,10/30/26,06:31:26,Renew,10.20.15.47,BPT-LT-1781.corp.stratfieldstudent.com,D8339C8402E4,,544602749,0
11,10/30/26,06:31:42,Renew,10.20.14.101,BPT-LT-2911.corp.stratfieldstudent.com,F47D70C69835,,3936761975,0
11,10/30/26,06:31:43,Renew,10.20.15.244,BPT-LT-3604.corp.stratfieldstudent.com,4697C05FC0E5,,1891857470,0
11,10/30/26,06:32:03,Renew,10.20.15.151,BPT-WS-2764.corp.stratfieldstudent.com,05C2B754C583,,1421666608,0
11,10/30/26,06:32:20,Renew,10.20.15.242,BPT-LT-1112.corp.stratfieldstudent.com,A3CF3691BA44,,490142194,0
11,10/30/26,06:32:34,Renew,10.20.14.88,BPT-LT-3524.corp.stratfieldstudent.com,60E3809A79A9,,1334849541,0
11,10/30/26,06:32:42,Renew,10.20.15.57,BPT-WS-1925.corp.stratfieldstudent.com,E31AC20A7B82,,2490069693,0
11,10/30/26,06:33:07,Renew,10.20.15.36,BPT-WS-1226.corp.stratfieldstudent.com,E70BE487EA05,,2803406184,0
11,10/30/26,06:33:12,Renew,10.20.14.234,BPT-WS-3551.corp.stratfieldstudent.com,4A24E19CAEBA,,1346957892,0
11,10/30/26,06:33:21,Renew,10.20.15.220,BPT-WS-3028.corp.stratfieldstudent.com,494FF2461C87,,2313500996,0
11,10/30/26,06:33:22,Renew,10.20.15.38,BPT-WS-3928.corp.stratfieldstudent.com,B516CCCA562B,,1104907199,0
11,10/30/26,06:33:30,Renew,10.20.15.71,BPT-WS-3963.corp.stratfieldstudent.com,1499BF4FE487,,301670513,0
11,10/30/26,06:33:41,Renew,10.20.15.46,BPT-LT-2275.corp.stratfieldstudent.com,32626DEA3FF7,,1492633248,0
11,10/30/26,06:34:33,Renew,10.20.15.110,BPT-WS-1489.corp.stratfieldstudent.com,5EF655747C15,,2138825923,0
11,10/30/26,06:34:56,Renew,10.20.15.86,BPT-LT-2595.corp.stratfieldstudent.com,330BF98C020D,,1706578154,0
11,10/30/26,06:35:11,Renew,10.20.14.228,BPT-LT-1363.corp.stratfieldstudent.com,BEA0B7812772,,2007277337,0
11,10/30/26,06:35:31,Renew,10.20.14.119,BPT-LT-3385.corp.stratfieldstudent.com,94600A86F2BE,,2788051394,0
11,10/30/26,06:36:19,Renew,10.20.14.145,BPT-LT-3711.corp.stratfieldstudent.com,FA10DFD24681,,324452474,0
11,10/30/26,06:36:29,Renew,10.20.15.156,BPT-LT-3329.corp.stratfieldstudent.com,81A75D36EA4C,,3587385418,0
11,10/30/26,06:36:37,Renew,10.20.14.47,BPT-WS-1072.corp.stratfieldstudent.com,8FEA0A5BA12F,,3823430659,0
11,10/30/26,06:36:57,Renew,10.20.14.123,BPT-LT-3002.corp.stratfieldstudent.com,542307725084,,2422058344,0
11,10/30/26,06:37:11,Renew,10.20.14.44,BPT-WS-1438.corp.stratfieldstudent.com,B92E315096D3,,2961701661,0
11,10/30/26,06:37:46,Renew,10.20.14.209,BPT-LT-2028.corp.stratfieldstudent.com,1D585BAFEB6B,,1541886125,0
11,10/30/26,06:37:53,Renew,10.20.14.56,BPT-LT-1418.corp.stratfieldstudent.com,DD0F32818B45,,1159704336,0
11,10/30/26,06:38:11,Renew,10.20.14.82,BPT-WS-1345.corp.stratfieldstudent.com,5F4153865287,,3778333355,0
11,10/30/26,06:38:20,Renew,10.20.15.129,BPT-WS-3629.corp.stratfieldstudent.com,22529DF72645,,2752754876,0
11,10/30/26,06:38:59,Renew,10.20.14.133,BPT-LT-1526.corp.stratfieldstudent.com,A83E1C565F16,,2230821894,0
11,10/30/26,06:39:19,Renew,10.20.14.223,BPT-LT-3308.corp.stratfieldstudent.com,D5D70B28E088,,1625768945,0
11,10/30/26,06:39:37,Renew,10.20.14.30,BPT-WS-3166.corp.stratfieldstudent.com,4BB42FD89C48,,2264059970,0
11,10/30/26,06:39:59,Renew,10.20.14.152,BPT-WS-2614.corp.stratfieldstudent.com,654F85B291AD,,3868292275,0
11,10/30/26,06:40:09,Renew,10.20.14.95,BPT-LT-1814.corp.stratfieldstudent.com,B1FC18729D0C,,2272488281,0
11,10/30/26,06:40:29,Renew,10.20.15.106,BPT-WS-2169.corp.stratfieldstudent.com,A10AFB8AAB74,,3511430586,0
11,10/30/26,06:41:09,Renew,10.20.15.41,BPT-WS-3306.corp.stratfieldstudent.com,DA73827FAA47,,1468567909,0
11,10/30/26,06:41:31,Renew,10.20.14.28,BPT-WS-1876.corp.stratfieldstudent.com,D80D4AF92451,,2839327926,0
11,10/30/26,06:41:43,Renew,10.20.14.244,BPT-LT-2599.corp.stratfieldstudent.com,4AAA2C4CCCDF,,1028377540,0
11,10/30/26,06:41:44,Renew,10.20.14.43,BPT-LT-3344.corp.stratfieldstudent.com,A211FD21D5E9,,832105443,0
11,10/30/26,06:42:04,Renew,10.20.15.13,BPT-LT-2311.corp.stratfieldstudent.com,7FDF595EC9CF,,932128157,0
11,10/30/26,06:43:12,Renew,10.20.14.16,BPT-WS-2487.corp.stratfieldstudent.com,72F888614991,,1285242130,0
11,10/30/26,06:43:18,Renew,10.20.15.75,BPT-WS-3351.corp.stratfieldstudent.com,1672BC51C04A,,779023344,0
11,10/30/26,06:43:30,Renew,10.20.14.187,BPT-LT-1911.corp.stratfieldstudent.com,8617ECEEF1B5,,3893449554,0
11,10/30/26,06:43:42,Renew,10.20.14.33,BPT-LT-3943.corp.stratfieldstudent.com,A3D19D89C45B,,749362390,0

… (the rest is in the original file)
```

## edr\_telemetry.jsonl

[Open the file](inputs/edr_telemetry.jsonl) · JSON data, 355 KB

```
{"ts": "2026-10-30T04:13:33.304Z", "host": "BPT-APP12", "type": "process", "user": "SYSTEM", "image": "C:\\Windows\\System32\\schtasks.exe", "original_name": "schtasks.exe", "cmdline": "schtasks.exe /query /fo csv", "parent": "ccmexec.exe", "sha256_24": "656fa3bf653f8fd71c09bf7d", "pid": 6237}
{"ts": "2026-10-30T04:35:01.799Z", "host": "BPT-APP17", "type": "process", "user": "SYSTEM", "image": "C:\\Program Files\\StratConnect\\upd.exe", "original_name": "upd.exe", "cmdline": "upd.exe /check /silent", "parent": "services.exe", "sha256_24": "64b7a011e831ae6299b06422", "pid": 18856}
{"ts": "2026-10-30T04:49:40.572Z", "host": "BPT-RDS01", "type": "process", "user": "SYSTEM", "image": "C:\\Windows\\System32\\wevtutil.exe", "original_name": "wevtutil.exe", "cmdline": "wevtutil.exe epl System D:\\evt\\sys.evtx", "parent": "taskeng.exe", "sha256_24": "5497644b27f5728767d2dc04", "pid": 5909}
{"ts": "2026-10-30T05:30:04.213Z", "host": "BPT-APP14", "type": "process", "user": "svc_routeplan", "image": "C:\\Program Files\\7-Zip\\7z.exe", "original_name": "7z.exe", "cmdline": "7z.exe a -mx1 D:\\Backup\\rp_nightly_1030.7z D:\\RoutePlan\\data", "parent": "taskeng.exe", "sha256_24": "7a7cc82e8bf67559e4a8d5df", "pid": 1218}
{"ts": "2026-10-30T05:41:44.329Z", "host": "BPT-APP14", "type": "file_close", "user": "svc_routeplan", "path": "D:\\Backup\\rp_nightly_1030.7z", "size": 659454791}
{"ts": "2026-10-30T05:56:35.876Z", "host": "BPT-RDS03", "type": "process", "user": "SYSTEM", "image": "C:\\Windows\\System32\\wevtutil.exe", "original_name": "wevtutil.exe", "cmdline": "wevtutil.exe epl System D:\\evt\\sys.evtx", "parent": "taskeng.exe", "sha256_24": "5497644b27f5728767d2dc04", "pid": 17234}
{"ts": "2026-10-30T06:00:04.471Z", "host": "BPT-APP14", "type": "process", "user": "svc_routeplan", "image": "C:\\Program Files\\RoutePlan\\tilecache.exe", "original_name": "tilecache.exe", "cmdline": "tilecache.exe --nightly --src tiles.routetiles.com", "parent": "taskeng.exe", "sha256_24": "714b80d12b5fa4a7d92d8303", "pid": 16095}
{"ts": "2026-10-30T06:42:45.270Z", "host": "BPT-APP14", "type": "process", "user": "SYSTEM", "image": "C:\\Windows\\System32\\WindowsPowerShell\\v1.0\\powershell.exe", "original_name": "powershell.exe", "cmdline": "powershell.exe -NoProfile -ExecutionPolicy Bypass -File C:\\Windows\\CCM\\inv.ps1", "parent": "ccmexec.exe", "sha256_24": "b49ee8efd57e125f03658fc7", "pid": 5440}
{"ts": "2026-10-30T07:10:10.916Z", "host": "BPT-APP12", "type": "process", "user": "SYSTEM", "image": "C:\\Windows\\System32\\WindowsPowerShell\\v1.0\\powershell.exe", "original_name": "powershell.exe", "cmdline": "powershell.exe -NoProfile -ExecutionPolicy Bypass -File C:\\Windows\\CCM\\inv.ps1", "parent": "ccmexec.exe", "sha256_24": "b49ee8efd57e125f03658fc7", "pid": 17670}
{"ts": "2026-10-30T07:12:00.482Z", "host": "BPT-RDS03", "type": "process", "user": "SYSTEM", "image": "C:\\Windows\\System32\\svchost.exe", "original_name": "svchost.exe", "cmdline": "svchost.exe -k netsvcs -p", "parent": "services.exe", "sha256_24": "e802a33cc59e1f0e24f6c1c1", "pid": 8560}
{"ts": "2026-10-30T07:12:03.341Z", "host": "BPT-APP14", "type": "process", "user": "SYSTEM", "image": "C:\\Windows\\System32\\WindowsPowerShell\\v1.0\\powershell.exe", "original_name": "powershell.exe", "cmdline": "powershell.exe -NoProfile -ExecutionPolicy Bypass -File C:\\Windows\\CCM\\inv.ps1", "parent": "ccmexec.exe", "sha256_24": "b49ee8efd57e125f03658fc7", "pid": 5707}
{"ts": "2026-10-30T07:35:07.981Z", "host": "BPT-APP11", "type": "process", "user": "SYSTEM", "image": "C:\\Windows\\System32\\wevtutil.exe", "original_name": "wevtutil.exe", "cmdline": "wevtutil.exe epl System D:\\evt\\sys.evtx", "parent": "taskeng.exe", "sha256_24": "5497644b27f5728767d2dc04", "pid": 1707}
{"ts": "2026-10-30T08:02:15.098Z", "host": "BPT-APP17", "type": "process", "user": "SYSTEM", "image": "C:\\Windows\\System32\\svchost.exe", "original_name": "svchost.exe", "cmdline": "svchost.exe -k netsvcs -p", "parent": "services.exe", "sha256_24": "e802a33cc59e1f0e24f6c1c1", "pid": 12013}
{"ts": "2026-10-30T08:15:03.349Z", "host": "BPT-APP14", "type": "process", "user": "svc_routeplan", "image": "C:\\Program Files\\RoutePlan\\publish.exe", "original_name": "publish.exe", "cmdline": "publish.exe --sheets --targets terminals.csv", "parent": "taskeng.exe", "sha256_24": "380c34fdeff6909d3d692560", "pid": 7572}
{"ts": "2026-10-30T08:40:51.480Z", "host": "BPT-APP11", "type": "process", "user": "SYSTEM", "image": "C:\\Windows\\System32\\svchost.exe", "original_name": "svchost.exe", "cmdline": "svchost.exe -k netsvcs -p", "parent": "services.exe", "sha256_24": "e802a33cc59e1f0e24f6c1c1", "pid": 8307}
{"ts": "2026-10-30T08:48:45.163Z", "host": "BPT-APP11", "type": "process", "user": "SYSTEM", "image": "C:\\Program Files\\StratConnect\\upd.exe", "original_name": "upd.exe", "cmdline": "upd.exe /check /silent", "parent": "services.exe", "sha256_24": "64b7a011e831ae6299b06422", "pid": 16545}
{"ts": "2026-10-30T10:15:57.761Z", "host": "BPT-RDS02", "type": "process", "user": "SYSTEM", "image": "C:\\Windows\\System32\\WindowsPowerShell\\v1.0\\powershell.exe", "original_name": "powershell.exe", "cmdline": "powershell.exe -NoProfile -ExecutionPolicy Bypass -File C:\\Windows\\CCM\\inv.ps1", "parent": "ccmexec.exe", "sha256_24": "b49ee8efd57e125f03658fc7", "pid": 8288}
{"ts": "2026-10-30T10:16:00.150Z", "host": "BPT-RDS01", "type": "process", "user": "e120522", "image": "C:\\Program Files\\Office16\\OUTLOOK.EXE", "original_name": "OUTLOOK.EXE", "cmdline": "OUTLOOK.EXE", "parent": "explorer.exe", "sha256_24": "b82c03be6aa8621cdc3e77f8", "pid": 10705}
{"ts": "2026-10-30T10:33:04.885Z", "host": "BPT-RDS03", "type": "process", "user": "e102542", "image": "C:\\Program Files\\Office16\\EXCEL.EXE", "original_name": "EXCEL.EXE", "cmdline": "EXCEL.EXE /dde", "parent": "explorer.exe", "sha256_24": "11c17afd8e35d5220ff2e85a", "pid": 9750}
{"ts": "2026-10-30T10:42:35.990Z", "host": "BPT-RDS01", "type": "process", "user": "SYSTEM", "image": "C:\\Program Files\\StratConnect\\upd.exe", "original_name": "upd.exe", "cmdline": "upd.exe /check /silent", "parent": "services.exe", "sha256_24": "64b7a011e831ae6299b06422", "pid": 901}
{"ts": "2026-10-30T10:51:51.656Z", "host": "BPT-APP12", "type": "process", "user": "SYSTEM", "image": "C:\\Windows\\System32\\svchost.exe", "original_name": "svchost.exe", "cmdline": "svchost.exe -k netsvcs -p", "parent": "services.exe", "sha256_24": "e802a33cc59e1f0e24f6c1c1", "pid": 4708}
{"ts": "2026-10-30T11:07:02.252Z", "host": "BPT-RDS01", "type": "process", "user": "e108855", "image": "C:\\Program Files\\Office16\\OUTLOOK.EXE", "original_name": "OUTLOOK.EXE", "cmdline": "OUTLOOK.EXE", "parent": "explorer.exe", "sha256_24": "b82c03be6aa8621cdc3e77f8", "pid": 4610}
{"ts": "2026-10-30T11:12:59.326Z", "host": "BPT-APP12", "type": "process", "user": "SYSTEM", "image": "C:\\Windows\\System32\\WindowsPowerShell\\v1.0\\powershell.exe", "original_name": "powershell.exe", "cmdline": "powershell.exe -NoProfile -ExecutionPolicy Bypass -File C:\\Windows\\CCM\\inv.ps1", "parent": "ccmexec.exe", "sha256_24": "b49ee8efd57e125f03658fc7", "pid": 1036}
{"ts": "2026-10-30T11:28:04.787Z", "host": "BPT-RDS03", "type": "process", "user": "e119247", "image": "C:\\Program Files\\Office16\\OUTLOOK.EXE", "original_name": "OUTLOOK.EXE", "cmdline": "OUTLOOK.EXE", "parent": "explorer.exe", "sha256_24": "b82c03be6aa8621cdc3e77f8", "pid": 1383}
{"ts": "2026-10-30T11:29:03.122Z", "host": "BPT-RDS01", "type": "process", "user": "SYSTEM", "image": "C:\\Windows\\System32\\schtasks.exe", "original_name": "schtasks.exe", "cmdline": "schtasks.exe /query /fo csv", "parent": "ccmexec.exe", "sha256_24": "656fa3bf653f8fd71c09bf7d", "pid": 11864}
{"ts": "2026-10-30T12:00:29.396Z", "host": "BPT-RDS01", "type": "process", "user": "e104680", "image": "C:\\Program Files\\Office16\\EXCEL.EXE", "original_name": "EXCEL.EXE", "cmdline": "EXCEL.EXE /dde", "parent": "explorer.exe", "sha256_24": "11c17afd8e35d5220ff2e85a", "pid": 10944}
{"ts": "2026-10-30T12:08:20.028Z", "host": "BPT-APP12", "type": "process", "user": "SYSTEM", "image": "C:\\Windows\\System32\\schtasks.exe", "original_name": "schtasks.exe", "cmdline": "schtasks.exe /query /fo csv", "parent": "ccmexec.exe", "sha256_24": "656fa3bf653f8fd71c09bf7d", "pid": 2323}
{"ts": "2026-10-30T12:12:36.684Z", "host": "BPT-RDS01", "type": "process", "user": "SYSTEM", "image": "C:\\Windows\\System32\\schtasks.exe", "original_name": "schtasks.exe", "cmdline": "schtasks.exe /query /fo csv", "parent": "ccmexec.exe", "sha256_24": "656fa3bf653f8fd71c09bf7d", "pid": 5304}
{"ts": "2026-10-30T12:21:28.496Z", "host": "BPT-APP12", "type": "process", "user": "SYSTEM", "image": "C:\\Windows\\System32\\svchost.exe", "original_name": "svchost.exe", "cmdline": "svchost.exe -k netsvcs -p", "parent": "services.exe", "sha256_24": "e802a33cc59e1f0e24f6c1c1", "pid": 8836}
{"ts": "2026-10-30T12:25:38.918Z", "host": "BPT-RDS01", "type": "process", "user": "e117090", "image": "C:\\Program Files\\FleetSync\\fsconsole.exe", "original_name": "fsconsole.exe", "cmdline": "fsconsole.exe", "parent": "explorer.exe", "sha256_24": "202baed38e5fd35c76a4f273", "pid": 1703}
{"ts": "2026-10-30T12:39:49.262Z", "host": "BPT-RDS02", "type": "process", "user": "e103903", "image": "C:\\Program Files\\Office16\\OUTLOOK.EXE", "original_name": "OUTLOOK.EXE", "cmdline": "OUTLOOK.EXE", "parent": "explorer.exe", "sha256_24": "b82c03be6aa8621cdc3e77f8", "pid": 6839}
{"ts": "2026-10-30T12:42:26.400Z", "host": "BPT-RDS01", "type": "process", "user": "e106844", "image": "C:\\Program Files\\FleetSync\\fsconsole.exe", "original_name": "fsconsole.exe", "cmdline": "fsconsole.exe", "parent": "explorer.exe", "sha256_24": "202baed38e5fd35c76a4f273", "pid": 7950}
{"ts": "2026-10-30T12:48:22.184Z", "host": "BPT-APP11", "type": "process", "user": "SYSTEM", "image": "C:\\Windows\\System32\\svchost.exe", "original_name": "svchost.exe", "cmdline": "svchost.exe -k netsvcs -p", "parent": "services.exe", "sha256_24": "e802a33cc59e1f0e24f6c1c1", "pid": 6078}
{"ts": "2026-10-30T12:53:22.384Z", "host": "BPT-RDS01", "type": "process", "user": "SYSTEM", "image": "C:\\Windows\\System32\\schtasks.exe", "original_name": "schtasks.exe", "cmdline": "schtasks.exe /query /fo csv", "parent": "ccmexec.exe", "sha256_24": "656fa3bf653f8fd71c09bf7d", "pid": 9621}
{"ts": "2026-10-30T13:05:15.659Z", "host": "BPT-RDS01", "type": "process", "user": "e121224", "image": "C:\\Program Files\\FleetSync\\fsconsole.exe", "original_name": "fsconsole.exe", "cmdline": "fsconsole.exe", "parent": "explorer.exe", "sha256_24": "202baed38e5fd35c76a4f273", "pid": 13050}
{"ts": "2026-10-30T13:23:43.797Z", "host": "BPT-APP14", "type": "process", "user": "SYSTEM", "image": "C:\\Windows\\System32\\schtasks.exe", "original_name": "schtasks.exe", "cmdline": "schtasks.exe /query /fo csv", "parent": "ccmexec.exe", "sha256_24": "656fa3bf653f8fd71c09bf7d", "pid": 18284}
{"ts": "2026-10-30T13:24:16.987Z", "host": "BPT-RDS03", "type": "process", "user": "SYSTEM", "image": "C:\\Windows\\System32\\svchost.exe", "original_name": "svchost.exe", "cmdline": "svchost.exe -k netsvcs -p", "parent": "services.exe", "sha256_24": "e802a33cc59e1f0e24f6c1c1", "pid": 7445}
{"ts": "2026-10-30T13:32:30.561Z", "host": "BPT-RDS02", "type": "process", "user": "e119674", "image": "C:\\Program Files\\Office16\\OUTLOOK.EXE", "original_name": "OUTLOOK.EXE", "cmdline": "OUTLOOK.EXE", "parent": "explorer.exe", "sha256_24": "b82c03be6aa8621cdc3e77f8", "pid": 6512}
{"ts": "2026-10-30T13:32:38.942Z", "host": "BPT-RDS02", "type": "process", "user": "SYSTEM", "image": "C:\\Program Files\\StratConnect\\upd.exe", "original_name": "upd.exe", "cmdline": "upd.exe /check /silent", "parent": "services.exe", "sha256_24": "64b7a011e831ae6299b06422", "pid": 6898}

… (the rest is in the original file)
```

## fs03\_person\_index.xlsx

[Open the file](inputs/fs03_person_index.xlsx) · Excel workbook, 286 KB

**Sheet: Files**

| file\_id | share | path | size\_mb | last\_modified | index\_status | elements\_found | distinct\_persons |
|---|---|---|---|---|---|---|---|
| F01 | \\\\BPT-FS03\\Payroll\$ | W2\\W2\_2025\_employee\_copies.pdf | 702 | 2025-06-07 | INDEXED | SSN | 7226 |
| F02 | \\\\BPT-FS03\\Payroll\$ | W2\\W2\_2024\_employee\_copies.pdf | 688 | 2025-02-10 | INDEXED | SSN | 6558 |
| F03 | \\\\BPT-FS03\\Payroll\$ | W2\\W2\_2023\_employee\_copies.pdf | 671 | 2025-04-05 | INDEXED | SSN | 5670 |
| F04 | \\\\BPT-FS03\\Payroll\$ | Archive\\W2\_2022\_employee\_copies.pdf | 655 | 2025-01-28 | INDEXED | SSN | 4773 |
| F05 | \\\\BPT-FS03\\Payroll\$ | Archive\\W2\_2021\_employee\_copies.pdf | 640 | 2025-08-06 | INDEXED | SSN | 3920 |
| F06 | \\\\BPT-FS03\\Payroll\$ | Archive\\W2\_2020\_employee\_copies.pdf | 588 | 2025-04-17 | INDEXED | SSN | 3333 |
| F07 | \\\\BPT-FS03\\Payroll\$ | DirectDeposit\\DD\_enrollment\_current.xlsx | 96 | 2026-10-06 | INDEXED | BANK | 6719 |
| F08 | \\\\BPT-FS03\\Payroll\$ | DirectDeposit\\DD\_forms\_scanned\_2025.pdf | 611 | 2025-02-03 | INDEXED | BANK | 1517 |
| F09 | \\\\BPT-FS03\\Payroll\$ | Contractors\\1099\_2025.xlsx | 14 | 2025-05-18 | INDEXED | TIN | 186 |
| F10 | \\\\BPT-FS03\\Payroll\$ | Garnishments\\garnish\_register\_2026.xlsx | 6 | 2026-10-07 | INDEXED | SSN | 285 |
| F11 | \\\\BPT-FS03\\Payroll\$ | Schedules\\pay\_calendar\_2027.xlsx | 1 | 2025-02-03 | INDEXED | NONE | 0 |
| F12 | \\\\BPT-FS03\\Payroll\$ | UnionDues\\dues\_remit\_2026.xlsx | 9 | 2026-09-23 | INDEXED | NAME | 4863 |
| F13 | \\\\BPT-FS03\\DriverQual\$ | Active\\DQ\_master\_active.accdb | 412 | 2026-10-20 | INDEXED | SSN; DL | 4863 |
| F14 | \\\\BPT-FS03\\DriverQual\$ | Active\\DQ\_files\_A-F.pdf | 1480 | 2026-09-04 | INDEXED | SSN; DL | 1290 |
| F15 | \\\\BPT-FS03\\DriverQual\$ | Active\\DQ\_files\_G-L.pdf | 1390 | 2026-09-24 | INDEXED | SSN; DL | 1190 |
| F16 | \\\\BPT-FS03\\DriverQual\$ | Active\\DQ\_files\_M-R.pdf | 1322 | 2026-10-28 | INDEXED | SSN; DL | 1220 |
| F17 | \\\\BPT-FS03\\DriverQual\$ | Active\\DQ\_files\_S-Z.pdf | 1207 | 2026-09-04 | INDEXED | SSN; DL | 1163 |
| F18 | \\\\BPT-FS03\\DriverQual\$ | Active\\Roster\_by\_terminal.xlsx | 3 | 2026-10-27 | INDEXED | NAME | 5195 |
| F19 | \\\\BPT-FS03\\DriverQual\$ | MedCert\\MedCert\_log\_2026.xlsx | 25 | 2026-09-26 | INDEXED | DL; MED | 4863 |
| F20 | \\\\BPT-FS03\\DriverQual\$ | MedCert\\MedCert\_log\_2025.xlsx | 22 | 2025-02-09 | INDEXED | DL; MED | 4992 |
| F21 | \\\\BPT-FS03\\DriverQual\$ | MedCert\\MedCert\_log\_2024.xlsx | 21 | 2025-02-12 | INDEXED | DL; MED | 4536 |
| F22 | \\\\BPT-FS03\\DriverQual\$ | MedCert\\scan\_batch\_2026Q3.zip | 318 | 2026-09-27 | NOT INDEXED |   |   |
| F23 | \\\\BPT-FS03\\DriverQual\$ | Terminated\\DQ\_term\_2021-2023.pdf | 1610 | 2025-07-25 | INDEXED | SSN; DL | 987 |
| F24 | \\\\BPT-FS03\\DriverQual\$ | Terminated\\DQ\_term\_2024-2026.pdf | 1350 | 2026-09-08 | INDEXED | SSN; DL | 1141 |
| F25 | \\\\BPT-FS03\\DriverQual\$ | Terminated\\DQ\_term\_2017-2020.pdf | 1488 | 2025-07-24 | INDEXED | SSN; DL | 924 |
| F26 | \\\\BPT-FS03\\DriverQual\$ | DrugAlcohol\\DA\_results\_2023.xlsx | 31 | 2026-07-01 | INDEXED | SSN; MED | 1664 |
| F27 | \\\\BPT-FS03\\DriverQual\$ | DrugAlcohol\\DA\_results\_2024.xlsx | 32 | 2025-01-02 | INDEXED | SSN; MED | 1859 |
| F28 | \\\\BPT-FS03\\DriverQual\$ | DrugAlcohol\\DA\_results\_2025.xlsx | 33 | 2025-01-24 | INDEXED | SSN; MED | 2196 |
| F29 | \\\\BPT-FS03\\DriverQual\$ | DrugAlcohol\\DA\_results\_2026.xlsx | 35 | 2026-10-25 | INDEXED | SSN; MED | 1822 |
| F30 | \\\\BPT-FS03\\DriverQual\$ | DrugAlcohol\\DA\_followup\_SAP.xlsx | 4 | 2025-02-09 | INDEXED | SSN; MED | 99 |
| F31 | \\\\BPT-FS03\\DriverQual\$ | DrugAlcohol\\COC\_scans\_2026.pdf | 540 | 2026-10-02 | INDEXED | SSN | 1822 |
| F32 | \\\\BPT-FS03\\DriverQual\$ | MVR\\MVR\_batch\_2026.xlsx | 94 | 2026-10-27 | INDEXED | DL | 4863 |
| F33 | \\\\BPT-FS03\\DriverQual\$ | MVR\\MVR\_batch\_2025.xlsx | 88 | 2025-02-05 | INDEXED | DL | 4992 |
| F34 | \\\\BPT-FS03\\DriverQual\$ | MVR\\MVR\_applicants\_2026.xlsx | 30 | 2026-10-17 | INDEXED | DL | 640 |
| F35 | \\\\BPT-FS03\\DriverQual\$ | MVR\\MVR\_batch\_2024.xlsx | 81 | 2026-08-12 | INDEXED | DL | 4536 |
| F36 | \\\\BPT-FS03\\DriverQual\$ | Applications\\App\_packets\_2026.pdf | 760 | 2026-10-19 | INDEXED | SSN; DL | 640 |
| F37 | \\\\BPT-FS03\\DriverQual\$ | Applications\\App\_packets\_2025.pdf | 905 | 2026-08-05 | INDEXED | SSN; DL | 630 |
| F38 | \\\\BPT-FS03\\Safety\$ | Claims\\WC\_claims\_2022-2026.xlsx | 58 | 2026-09-23 | INDEXED | SSN; MED | 1075 |
| F39 | \\\\BPT-FS03\\Safety\$ | Accidents\\Accident\_register\_2026.xlsx | 17 | 2026-09-08 | INDEXED | DL | 340 |
| F40 | \\\\BPT-FS03\\Safety\$ | Training\\training\_status\_2026.xlsx | 7 | 2026-09-22 | INDEXED | NAME | 7148 |
| F41 | \\\\BPT-FS03\\Safety\$ | Training\\trainer\_certs.xlsx | 2 | 2025-02-28 | INDEXED | DL | 97 |
| F42 | \\\\BPT-FS03\\HRBenefits\$ | Enrollment\\enrollment\_2026.xlsx | 44 | 2026-10-16 | INDEXED | SSN; MED | 5075 |
| F43 | \\\\BPT-FS03\\HRBenefits\$ | Enrollment\\enrollment\_2025.xlsx | 43 | 2026-03-08 | INDEXED | SSN; MED | 4985 |
| F44 | \\\\BPT-FS03\\HRBenefits\$ | COBRA\\cobra\_2024-2026.xlsx | 12 | 2026-10-07 | INDEXED | SSN | 463 |
| F45 | \\\\BPT-FS03\\HRBenefits\$ | Leave\\fmla\_2026.xlsx | 8 | 2026-09-06 | INDEXED | MED | 357 |
| F46 | \\\\BPT-FS03\\Legal\$ | Matters\\claimants\_open.xlsx | 4 | 2026-01-02 | INDEXED | SSN; MED | 74 |
| F47 | \\\\BPT-FS03\\Legal\$ | Matters\\subpoena\_log.xlsx | 1 | 2025-04-22 | INDEXED | NONE | 0 |

**Sheet: Persons**

| person\_token | residence\_state | file\_ids |
|---|---|---|
| P-000274EC | CT | F01; F02; F03; F04; F05; F06; F07; F12; F13; F16; F18; F19; F20; F21; F26; F27; F29; F31; F32; F33; F35; F40; F42; F43 |
| P-0002F3A2 | NY | F01; F02; F03; F04; F05; F06; F12; F13; F16; F18; F19; F20; F21; F28; F29; F31; F32; F33; F35; F40; F41; F42; F43 |
| P-00036D90 | CT | F25 |
| P-00069532 | CT | F01; F02; F20; F21; F24; F33; F35; F38 |
| P-001288F7 | CT | F01; F02; F03; F04; F07; F12; F13; F16; F18; F19; F20; F21; F26; F29; F31; F32; F33; F35; F40; F42; F43 |
| P-00190C20 | CT | F25 |
| P-001B2402 | NY | F03; F04; F05; F23 |
| P-001C5705 | CT | F01; F02; F03; F04; F05; F06; F07; F12; F13; F15; F18; F19; F20; F21; F26; F28; F32; F33; F35; F40; F42 |
| P-0020C8FB | NY | F01; F02; F07; F12; F13; F15; F18; F19; F20; F21; F29; F31; F32; F33; F35; F40; F43 |
| P-0021E475 | NY | F01; F02; F03; F07; F08; F40; F42; F43 |
| P-00229BB3 | CT | F01; F02; F03; F04; F05; F07; F12; F13; F16; F18; F19; F20; F21; F26; F29; F31; F32; F33; F35; F40; F42; F43 |
| P-0026FA09 | CT | F01; F02; F03; F04; F07; F08; F40; F42; F43 |
| P-002B16DD | NY | F01; F02; F03; F04; F05; F06; F07; F40; F43 |
| P-0031B585 | CT | F01; F20; F24; F28; F33; F43 |
| P-0032D180 | MA | F04; F05; F23 |
| P-003AC14B | CT | F01; F02; F03; F04; F07; F12; F13; F17; F18; F19; F20; F21; F32; F33; F35; F40; F43 |
| P-003C56D8 | CT | F01; F08; F44 |
| P-0041A5CC | CT | F03; F04; F05; F23; F38 |
| P-0042AB8C | NJ | F01; F07; F12; F13; F15; F18; F19; F20; F29; F31; F32; F33; F40; F42; F43 |
| P-00458F03 | CT | F01; F02; F03; F04; F05; F06; F07; F12; F13; F14; F18; F19; F20; F21; F27; F29; F31; F32; F33; F35; F40; F42 |
| P-00465C18 | CT | F37 |
| P-0054AD2D | MA | F07; F12; F13; F16; F18; F19; F29; F31; F32; F40; F42 |
| P-00550E60 | NY | F01; F02; F07; F12; F13; F15; F18; F19; F20; F21; F28; F29; F31; F32; F33; F35; F40; F42; F43 |
| P-006C8CE3 | NY | F01; F02; F03; F04; F05; F06; F07; F08; F12; F13; F16; F18; F19; F20; F21; F26; F27; F28; F32; F33; F35; F40; F42 |
| P-006DDC37 | CT | F01; F02; F03; F04; F05; F06; F07; F12; F13; F15; F18; F19; F20; F21; F27; F28; F32; F33; F35; F40; F42; F43 |
| P-00716E37 | NY | F01; F02; F03; F04; F07; F12; F13; F16; F18; F19; F20; F21; F26; F29; F31; F32; F33; F35; F40; F42; F43 |
| P-0077A885 | CT | F02; F21; F24; F27; F35 |
| P-007CC52A | CT | F07; F12; F13; F14; F18; F19; F29; F31; F32; F40; F42 |
| P-007F04A2 | NY | F01; F02; F03; F04; F05; F20; F21; F24; F26; F27; F28; F33; F35; F44 |
| P-00835122 | CT | F03; F04; F23 |
| P-008889BF | MA | F01; F02; F03; F20; F21; F24; F26; F28; F33; F35; F43 |
| P-008A7626 | NY | F34; F36; F37 |
| P-0098258E | NY | F37 |
| P-009A6058 | CT | F01; F02; F03; F04; F05; F07; F12; F13; F15; F18; F19; F20; F21; F26; F32; F33; F35; F40 |
| P-009B1366 | NY | F01; F02; F03; F04; F05; F06; F07; F08; F12; F13; F15; F18; F19; F20; F21; F28; F32; F33; F35; F40; F45 |
| P-00A031E5 | CT | F01; F02; F03; F04; F05; F06; F07; F12; F13; F16; F18; F19; F20; F21; F27; F28; F29; F31; F32; F33; F35; F40; F42; F43 |
| P-00A034B6 | CT | F01; F02; F07; F12; F13; F17; F18; F19; F20; F21; F27; F28; F32; F33; F35; F38; F40; F42; F43 |
| P-00A595FF | CT | F01; F07; F40; F42; F43 |
| P-00ABA329 | CT | F01; F02; F03; F04; F05; F06; F07; F08; F12; F13; F14; F18; F19; F20; F21; F26; F27; F32; F33; F35; F40 |
| P-00AFBBA2 | CT | F06 |
| P-00B14C12 |   | F01; F07; F08; F12; F13; F17; F18; F19; F20; F28; F29; F31; F32; F33; F39; F40; F42; F43 |
| P-00B93351 | NJ | F07; F40; F42 |
| P-00BA2F55 | CT | F05; F23 |
| P-00BBD2B0 | CT | F25 |
| P-00C6C2BA | MA | F06; F25 |
| P-00D009A6 | CT | F07; F40; F42 |
| P-00D0FC55 | CT | F01; F02; F07; F12; F13; F14; F18; F19; F20; F21; F27; F32; F33; F35; F40; F42 |
| P-00D2B4C7 | CT | F07; F12; F13; F17; F18; F19; F32; F40 |
| P-00D3B29C | CT | F01; F02; F03; F04; F05; F06; F07; F12; F13; F17; F18; F19; F20; F21; F32; F33; F35; F40; F42 |
| P-00D7CBDE | NJ | F25 |
| P-00D8676E | CT | F01; F02; F03; F04; F05; F06; F07; F12; F13; F15; F18; F19; F20; F21; F26; F28; F32; F33; F35; F40; F42; F43 |
| P-00D89A1E | NY | F01; F02; F03; F04; F07; F12; F13; F16; F18; F19; F20; F21; F27; F28; F32; F33; F35; F40; F42; F43 |
| P-00DE68DB | CT | F01; F02; F03; F04; F05; F06; F07; F12; F13; F15; F18; F19; F20; F21; F26; F29; F31; F32; F33; F35; F40; F43 |
| P-00EC6709 | NY | F01; F02; F03; F04; F05; F20; F21; F24; F26; F27; F28; F33; F35; F43 |
| P-00F39049 | NJ | F01; F02; F03; F04; F07; F08; F40; F42; F43 |
| P-00F70824 | NJ | F01; F02; F03; F04; F05; F06; F07; F40; F42; F43 |
| P-00FD4979 | NY | F03; F04; F23; F26 |
| P-01007CB5 | NY | F07; F12; F13; F14; F18; F19; F32; F40; F42 |
| P-010BEBBA | CT | F01; F02; F03; F07; F40; F42; F43 |

… (12,432 more rows in the original file)

**Sheet: Codes**

| code | meaning |
|---|---|
| SSN | Social Security number with name |
| TIN | Taxpayer identification number with name (1099 payees; individuals only) |
| DL | Driver's license / CDL number with name |
| BANK | Bank routing and account number with name |
| MED | Medical, health plan or drug/alcohol test information with name |
| NAME | Name, employee ID and work location only |
| NONE | No person data |
| person\_token | One token per real person across all files; built from SSN, license and employee ID cross-match, run 14 Nov 2026 |
| residence\_state | Most recent address held by HR or Recruiting. Empty = no current address on file |
| NOT INDEXED | Archive of scanned images; text could not be extracted |

## fw\_traffic\_export.csv

[Open the file](inputs/fw_traffic_export.csv) · CSV table, 1.4 MB

| time\_utc | logid | sessionid | action | srcip | srcport | dstip | dstport | proto | service | hostname | duration | sentbyte | rcvdbyte | policyid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-10-30T04:00:04Z | 0000000013 | 88200436 | close | 10.10.30.14 | 51798 | 198.18.210.5 | 443 | tcp | HTTPS | tiles.routetiles.com | 4 | 21497 | 6487226 | 20 |
| 2026-10-30T04:04:16Z | 0000000013 | 88200447 | close | 10.20.14.49 | 51807 | 198.18.220.106 | 443 | tcp | HTTPS | news.shoreline-daily.com | 121 | 31569 | 665953 | 20 |
| 2026-10-30T04:11:21Z | 0000000013 | 88200452 | close | 10.20.14.186 | 64093 | 198.18.217.195 | 443 | tcp | HTTPS | time.netclock.org | 216 | 8724 | 2872138 | 20 |
| 2026-10-30T04:17:58Z | 0000000013 | 88200467 | close | 10.10.40.11 | 51043 | 198.18.218.84 | 443 | tcp | HTTPS | api.roadrestrictions.org | 57 | 39907 | 604466 | 20 |
| 2026-10-30T05:00:53Z | 0000000013 | 88200488 | close | 10.10.30.14 | 56865 | 198.18.210.5 | 443 | tcp | HTTPS | tiles.routetiles.com | 40 | 21185 | 27895305 | 20 |
| 2026-10-30T05:05:27Z | 0000000013 | 88200523 | close | 10.10.40.21 | 56025 | 198.18.221.9 | 443 | tcp | HTTPS | update.camviewdvr.com | 48 | 49015 | 648837 | 20 |
| 2026-10-30T05:54:54Z | 0000000013 | 88200575 | close | 10.10.10.11 | 53797 | 198.18.216.244 | 443 | tcp | HTTPS | img.bidboardnews.com | 17 | 6407 | 374744 | 20 |
| 2026-10-30T06:00:29Z | 0000000013 | 88200629 | close | 10.10.30.14 | 63413 | 198.18.210.5 | 443 | tcp | HTTPS | tiles.routetiles.com | 11 | 8912 | 27565870 | 20 |
| 2026-10-30T06:03:34Z | 0000000013 | 88200644 | close | 10.10.40.12 | 55639 | 198.18.229.93 | 443 | tcp | HTTPS | sync.tiretrackpro.com | 17 | 20768 | 374356 | 20 |
| 2026-10-30T06:28:06Z | 0000000013 | 88200646 | close | 10.42.8.59 | 51734 | 198.18.215.167 | 443 | tcp | HTTPS | content.safetyshorts.tv | 59 | 83562 | 2729078 | 20 |
| 2026-10-30T07:00:24Z | 0000000013 | 88200666 | close | 10.10.30.14 | 61089 | 198.18.210.5 | 443 | tcp | HTTPS | tiles.routetiles.com | 14 | 4982 | 24703023 | 20 |
| 2026-10-30T07:08:27Z | 0000000013 | 88200717 | close | 10.42.7.50 | 61594 | 198.18.221.214 | 443 | tcp | HTTPS | portal.ctfuelcoop.com | 29 | 1371920 | 3930866 | 20 |
| 2026-10-30T07:40:43Z | 0000000013 | 88200753 | close | 10.20.14.221 | 60087 | 198.18.221.9 | 443 | tcp | HTTPS | update.camviewdvr.com | 182 | 74835 | 2509159 | 20 |
| 2026-10-30T07:54:13Z | 0000000013 | 88200762 | close | 10.10.30.19 | 57019 | 198.18.217.237 | 443 | tcp | HTTPS | status.clockpunchhr.com | 33 | 36180 | 19460 | 20 |
| 2026-10-30T08:00:39Z | 0000000013 | 88200821 | close | 10.10.30.14 | 61831 | 198.18.210.5 | 443 | tcp | HTTPS | tiles.routetiles.com | 23 | 23526 | 2947627 | 20 |
| 2026-10-30T08:01:48Z | 0000000013 | 88200863 | close | 10.42.13.60 | 57215 | 198.18.212.11 | 443 | tcp | HTTPS | api.fleetsync.com | 16 | 4528076 | 393104 | 20 |
| 2026-10-30T08:15:53Z | 0000000013 | 88200884 | close | 10.20.14.220 | 61701 | 198.18.214.167 | 443 | tcp | HTTPS | dl.labelworks.com | 215 | 73479 | 2785750 | 20 |
| 2026-10-30T08:15:56Z | 0000000013 | 88200907 | close | 10.10.20.31 | 49713 | 198.18.217.237 | 443 | tcp | HTTPS | status.clockpunchhr.com | 34 | 16985 | 849336 | 20 |
| 2026-10-30T08:22:25Z | 0000000013 | 88200967 | close | 10.42.13.58 | 63205 | 198.18.212.10 | 443 | tcp | HTTPS | api.fleetsync.com | 14 | 4746040 | 330136 | 20 |
| 2026-10-30T08:25:13Z | 0000000013 | 88200969 | close | 10.42.8.41 | 59574 | 198.18.212.11 | 443 | tcp | HTTPS | upload.fleetsync.com | 50 | 3202068 | 280466 | 20 |
| 2026-10-30T08:30:25Z | 0000000013 | 88201023 | close | 10.20.14.213 | 52623 | 198.18.228.104 | 443 | tcp | HTTPS | images.yardsaleboard.com | 143 | 48558 | 3168349 | 20 |
| 2026-10-30T08:31:37Z | 0000000013 | 88201032 | close | 10.42.18.28 | 62333 | 198.18.212.10 | 443 | tcp | HTTPS | api.fleetsync.com | 71 | 3918112 | 157255 | 20 |
| 2026-10-30T08:49:37Z | 0000000013 | 88201050 | close | 10.10.20.32 | 60570 | 198.18.218.84 | 443 | tcp | HTTPS | api.roadrestrictions.org | 20 | 20171 | 853874 | 20 |
| 2026-10-30T08:49:56Z | 0000000013 | 88201073 | close | 10.42.16.21 | 64038 | 198.18.212.10 | 443 | tcp | HTTPS | upload.fleetsync.com | 6 | 4638765 | 392751 | 20 |
| 2026-10-30T08:50:29Z | 0000000013 | 88201130 | close | 10.10.10.11 | 63255 | 198.18.222.62 | 443 | tcp | HTTPS | track.parcelbridge.com | 21 | 24772 | 783702 | 20 |
| 2026-10-30T08:52:56Z | 0000000013 | 88201179 | close | 10.42.13.60 | 51126 | 198.18.212.10 | 443 | tcp | HTTPS | api.fleetsync.com | 44 | 3748378 | 63824 | 20 |
| 2026-10-30T08:56:18Z | 0000000013 | 88201218 | close | 10.42.18.28 | 56752 | 198.18.212.10 | 443 | tcp | HTTPS | upload.fleetsync.com | 68 | 3740904 | 786718 | 20 |
| 2026-10-30T09:00:27Z | 0000000013 | 88201243 | close | 10.10.30.14 | 63428 | 198.18.210.5 | 443 | tcp | HTTPS | tiles.routetiles.com | 19 | 10678 | 12740896 | 20 |
| 2026-10-30T09:20:25Z | 0000000013 | 88201248 | close | 10.42.11.41 | 56187 | 198.18.212.11 | 443 | tcp | HTTPS | api.fleetsync.com | 80 | 2964352 | 592695 | 20 |
| 2026-10-30T09:26:54Z | 0000000013 | 88201319 | close | 10.20.15.238 | 65023 | 198.18.217.195 | 443 | tcp | HTTPS | time.netclock.org | 107 | 7707 | 504329 | 20 |
| 2026-10-30T09:27:03Z | 0000000013 | 88201294 | close | 10.42.15.57 | 63726 | 198.18.230.23 | 443 | tcp | HTTPS | cdn.schoolcalendarhub.org | 203 | 6263 | 1256410 | 20 |
| 2026-10-30T09:35:56Z | 0000000013 | 88201332 | close | 10.42.14.47 | 63886 | 198.18.212.10 | 443 | tcp | HTTPS | upload.fleetsync.com | 61 | 935548 | 822091 | 20 |
| 2026-10-30T09:37:06Z | 0000000013 | 88201376 | close | 10.42.7.58 | 62389 | 198.18.212.11 | 443 | tcp | HTTPS | api.fleetsync.com | 13 | 4383249 | 139546 | 20 |
| 2026-10-30T09:37:18Z | 0000000013 | 88201374 | close | 10.42.11.57 | 60212 | 198.18.212.10 | 443 | tcp | HTTPS | api.fleetsync.com | 29 | 1971313 | 156071 | 20 |
| 2026-10-30T09:49:48Z | 0000000013 | 88201391 | close | 10.42.16.44 | 60559 | 198.18.212.10 | 443 | tcp | HTTPS | upload.fleetsync.com | 61 | 1395152 | 569022 | 20 |
| 2026-10-30T09:52:19Z | 0000000013 | 88201377 | close | 10.20.14.210 | 53010 | 198.18.221.9 | 443 | tcp | HTTPS | update.camviewdvr.com | 236 | 64418 | 1685698 | 20 |
| 2026-10-30T09:53:38Z | 0000000013 | 88201395 | close | 10.10.40.13 | 53702 | 198.18.218.246 | 443 | tcp | HTTPS | files.sharepoint-mirror.org | 6 | 15905 | 817085 | 20 |
| 2026-10-30T09:54:35Z | 0000000013 | 88201410 | close | 10.10.20.31 | 51657 | 198.18.222.62 | 443 | tcp | HTTPS | track.parcelbridge.com | 7 | 50141 | 21332 | 20 |
| 2026-10-30T09:55:45Z | 0000000013 | 88201419 | close | 10.10.20.33 | 49597 | 198.18.221.9 | 443 | tcp | HTTPS | update.camviewdvr.com | 37 | 40620 | 631660 | 20 |
| 2026-10-30T09:59:59Z | 0000000013 | 88201489 | close | 10.42.8.59 | 50339 | 198.18.212.10 | 443 | tcp | HTTPS | api.fleetsync.com | 17 | 297602 | 364796 | 20 |
| 2026-10-30T10:00:10Z | 0000000013 | 88201528 | close | 10.42.17.46 | 57796 | 198.18.212.11 | 443 | tcp | HTTPS | api.fleetsync.com | 21 | 4762424 | 522229 | 20 |
| 2026-10-30T10:00:22Z | 0000000013 | 88201533 | close | 10.10.30.14 | 58364 | 198.18.210.5 | 443 | tcp | HTTPS | tiles.routetiles.com | 32 | 4342 | 14244231 | 20 |
| 2026-10-30T10:01:24Z | 0000000013 | 88201472 | close | 10.20.15.242 | 54372 | 198.18.221.39 | 443 | tcp | HTTPS | cdn.trainwellcourses.com | 159 | 42129 | 1314282 | 20 |
| 2026-10-30T10:14:41Z | 0000000013 | 88201588 | close | 10.60.8.97 | 62254 | 10.10.30.12 | 443 | tcp | HTTPS |   | 578 | 453496 | 698854 | 42 |
| 2026-10-30T10:15:10Z | 0000000013 | 88201650 | close | 10.42.13.58 | 64797 | 198.18.212.11 | 443 | tcp | HTTPS | api.fleetsync.com | 59 | 2596818 | 558569 | 20 |
| 2026-10-30T10:15:46Z | 0000000013 | 88201695 | close | 10.20.14.25 | 53805 | 198.18.225.154 | 443 | tcp | HTTPS | updates.printfleetmgr.com | 11 | 63048 | 2326806 | 20 |
| 2026-10-30T10:17:58Z | 0000000013 | 88201628 | close | 10.60.8.97 | 53532 | 10.10.20.31 | 3389 | tcp | RDP |   | 546 | 580828 | 9883086 | 42 |
| 2026-10-30T10:18:59Z | 0000000013 | 88201737 | close | 10.60.9.140 | 53512 | 10.10.20.32 | 3389 | tcp | RDP |   | 153 | 418642 | 7436677 | 42 |
| 2026-10-30T10:25:01Z | 0000000013 | 88201789 | close | 10.42.11.57 | 53644 | 198.18.229.34 | 443 | tcp | HTTPS | lic.cadviewer.net | 123 | 1253345 | 1225255 | 20 |
| 2026-10-30T10:26:02Z | 0000000013 | 88201903 | close | 10.42.12.53 | 54394 | 198.18.212.11 | 443 | tcp | HTTPS | api.fleetsync.com | 7 | 3553215 | 456911 | 20 |
| 2026-10-30T10:26:39Z | 0000000013 | 88201809 | close | 10.20.15.18 | 65041 | 198.18.221.39 | 443 | tcp | HTTPS | cdn.trainwellcourses.com | 188 | 74373 | 1568124 | 20 |
| 2026-10-30T10:29:57Z | 0000000013 | 88201931 | close | 10.10.20.33 | 64786 | 198.18.221.214 | 443 | tcp | HTTPS | portal.ctfuelcoop.com | 18 | 11269 | 310773 | 20 |
| 2026-10-30T10:30:50Z | 0000000013 | 88201844 | close | 10.60.8.66 | 57468 | 10.10.20.32 | 3389 | tcp | RDP |   | 342 | 578038 | 13586881 | 42 |
| 2026-10-30T10:31:05Z | 0000000013 | 88201981 | close | 10.20.14.140 | 65237 | 198.18.217.195 | 443 | tcp | HTTPS | time.netclock.org | 58 | 83971 | 1969086 | 20 |
| 2026-10-30T10:32:32Z | 0000000013 | 88201920 | close | 10.60.8.66 | 50854 | 10.10.20.31 | 3389 | tcp | RDP |   | 252 | 759254 | 13991142 | 42 |
| 2026-10-30T10:35:01Z | 0000000013 | 88202040 | close | 10.42.15.28 | 60236 | 198.18.212.11 | 443 | tcp | HTTPS | api.fleetsync.com | 33 | 581917 | 24146 | 20 |
| 2026-10-30T10:35:08Z | 0000000013 | 88202046 | close | 10.42.15.57 | 50173 | 198.18.212.10 | 443 | tcp | HTTPS | upload.fleetsync.com | 26 | 4267039 | 620085 | 20 |
| 2026-10-30T10:44:47Z | 0000000013 | 88202064 | close | 10.60.8.66 | 52901 | 10.10.20.32 | 3389 | tcp | RDP |   | 375 | 801008 | 6513701 | 42 |
| 2026-10-30T10:48:49Z | 0000000013 | 88202107 | close | 10.20.15.47 | 49773 | 198.18.225.154 | 443 | tcp | HTTPS | updates.printfleetmgr.com | 78 | 74676 | 962415 | 20 |

… (11,526 more rows in the original file)

## network\_register.xlsx

[Open the file](inputs/network_register.xlsx) · Excel workbook, 45 KB

**Sheet: Log sources**

| export | source | clock | coverage | content and filter |
|---|---|---|---|---|
| ra-gw01\_session.log | RA-GW01 remote access gateway, session daemon | Device local time (Eastern, follows daylight saving). No offset is written. | 30 Oct 00:00 local to export | Every authentication, session and tunnel event. seq is a continuous counter. |
| ra-gw01\_http.log | RA-GW01 web front end | Device local time (Eastern, follows daylight saving) | 30 Oct 00:00 local to export | Pre-login pages only. req and resp are bytes. The authentication POSTs are in the session log, not here. |
| fw\_traffic\_export.csv | BPT-FW01/02 core firewall pair | UTC | 30 Oct 04:00Z to export | Filtered: all traffic from the VPN pool, all server-to-server, server-to-user and terminal-to-server traffic, all denies, and all internet traffic except categories on the approved SaaS list. HQ user to server sessions were left out for volume. All terminals reach the internet through Bridgeport. … |
| winsec\_events.csv | Windows event collector BPT-WEC01 | UTC | 30 Oct 04:00Z to export | Servers: 4624, 4625, 4662, 4769, 5145 (FS03 only), 7036, 7045, 1102. Workstations: 4624 and 7045 only. Other event IDs are not collected. |
| dhcp\_audit\_BPT-DHCP01.log | BPT-DHCP01 | Server local time (Eastern) | 30 Oct to export | HQ user scope 10.20.14.0/23 and terminal dispatch scopes under 10.42.0.0/16. |
| edr\_telemetry.jsonl | Endpoint agent, process and file-close events | UTC | 30 Oct 04:00Z to export | Hosts with an agent only; see Hosts sheet. Application servers run in audit (no blocking) mode. |

**Sheet: Subnets**

| subnet | use |
|---|---|
| 10.10.5.0/24 | Management |
| 10.10.10.0/24 | Domain controllers, directory |
| 10.10.20.0/24 | Published desktops |
| 10.10.30.0/24 | Application and database |
| 10.10.40.0/24 | File and print |
| 10.20.14.0/23 | HQ users, 945 Lafayette Blvd (DHCP) |
| 10.42.7.0/24 | Danbury terminal (DHCP) |
| 10.42.8.0/24 | Milford terminal (DHCP) |
| 10.42.9.0/24 | Stamford terminal (DHCP) |
| 10.42.10.0/24 | New Haven terminal (DHCP) |
| 10.42.11.0/24 | Waterbury terminal (DHCP) |
| 10.42.12.0/24 | Hartford terminal (DHCP) |
| 10.42.13.0/24 | New London terminal (DHCP) |
| 10.42.14.0/24 | White Plains terminal (DHCP) |
| 10.42.15.0/24 | Yonkers terminal (DHCP) |
| 10.42.16.0/24 | Hempstead terminal (DHCP) |
| 10.42.17.0/24 | Poughkeepsie terminal (DHCP) |
| 10.42.18.0/24 | Springfield terminal (DHCP) |
| 10.60.8.0/23 | Remote access tunnel pool; address returns to the pool at TUNNEL\_DOWN or SESSION\_END |

**Sheet: Hosts**

| host | address | role | endpoint agent | location |
|---|---|---|---|---|
| BPT-DC01 | 10.10.10.11 | Domain controller | No | Bridgeport data center |
| BPT-DC02 | 10.10.10.12 | Domain controller | No | Bridgeport data center |
| BPT-AADC01 | 10.10.10.15 | Cloud identity sync | No | Bridgeport data center |
| BPT-RDS01 | 10.10.20.31 | Published desktops | Yes | Bridgeport data center |
| BPT-RDS02 | 10.10.20.32 | Published desktops | Yes | Bridgeport data center |
| BPT-RDS03 | 10.10.20.33 | Published desktops | Yes | Bridgeport data center |
| BPT-APP11 | 10.10.30.11 | Intranet, timekeeping web | Yes | Bridgeport data center |
| BPT-APP12 | 10.10.30.12 | Maintenance planning | Yes | Bridgeport data center |
| BPT-APP14 | 10.10.30.14 | RoutePlan server: builds and publishes route sheets to 64 terminals. Vehicle, stop and road data only. Rider records stay in the districts' own hosted systems. | Yes | Bridgeport data center |
| BPT-APP17 | 10.10.30.17 | Fuel island controller (2009 application) | Yes | Bridgeport data center |
| BPT-APP19 | 10.10.30.19 | Software distribution | No | Bridgeport data center |
| BPT-FS01 | 10.10.40.11 | General file shares | No | Bridgeport data center |
| BPT-FS02 | 10.10.40.12 | Department file shares; offsite backup source | No | Bridgeport data center |
| BPT-FS03 | 10.10.40.13 | Restricted shares: Payroll\$, DriverQual\$, Safety\$, HRBenefits\$, Legal\$ | No | Bridgeport data center |
| BPT-PRT02 | 10.10.40.21 | Print | No | Bridgeport data center |
| BPT-SQL04 | 10.10.30.24 | RoutePlan and fleet databases | No | Bridgeport data center |
| BPT-SCAN01 | 10.10.5.25 | Vulnerability scanner | No | Bridgeport data center |
| BPT-MON01 | 10.10.5.30 | Availability monitoring | No | Bridgeport data center |
| BPT-PAW-04 | 10.10.5.41 | Privileged admin workstation, C. Burns (e111206) | No | HQ 3rd floor |
| RA-GW01 | vpn.stratfieldstudent.com | Remote access gateway, software 11.4.2 build 3106. Publishes full tunnel and single sign-on to the RDS farm. Maximum session life 72 hours. | n/a | Bridgeport DMZ |
| BPT-DHCP01 | 10.10.10.21 | DHCP | No | Bridgeport data center |
| BPT-LT-2231 | DHCP | Laptop, D. Valdez (e118204) | No | HQ 2nd floor |
| BPT-WS-3306 | DHCP | Shared desktop, payroll print and scan room | No | HQ 2nd floor |
| DBY-DISP-07 | DHCP | Dispatch desk 7, always on | No | Danbury terminal |
| DBY-DISP-01 | DHCP | Dispatch desk | No | Danbury terminal |
| DBY-DISP-02 | DHCP | Dispatch desk | No | Danbury terminal |
| DBY-DISP-08 | DHCP | Dispatch desk | No | Danbury terminal |
| HFD-DISP-08 | DHCP | Dispatch desk | No | Hartford terminal |
| HFD-DISP-10 | DHCP | Dispatch desk | No | Hartford terminal |
| HFD-DISP-11 | DHCP | Dispatch desk | No | Hartford terminal |
| HMP-DISP-03 | DHCP | Dispatch desk | No | Hempstead terminal |
| HMP-DISP-05 | DHCP | Dispatch desk | No | Hempstead terminal |
| HMP-DISP-10 | DHCP | Dispatch desk | No | Hempstead terminal |
| MLF-DISP-02 | DHCP | Dispatch desk | No | Milford terminal |
| MLF-DISP-05 | DHCP | Dispatch desk | No | Milford terminal |
| MLF-DISP-08 | DHCP | Dispatch desk | No | Milford terminal |
| NHV-DISP-03 | DHCP | Dispatch desk | No | New Haven terminal |
| NHV-DISP-07 | DHCP | Dispatch desk | No | New Haven terminal |
| NHV-DISP-10 | DHCP | Dispatch desk | No | New Haven terminal |
| NLN-DISP-03 | DHCP | Dispatch desk | No | New London terminal |
| NLN-DISP-11 | DHCP | Dispatch desk | No | New London terminal |
| PKP-DISP-07 | DHCP | Dispatch desk | No | Poughkeepsie terminal |
| PKP-DISP-11 | DHCP | Dispatch desk | No | Poughkeepsie terminal |
| PKP-DISP-12 | DHCP | Dispatch desk | No | Poughkeepsie terminal |
| SPR-DISP-01 | DHCP | Dispatch desk | No | Springfield terminal |
| SPR-DISP-02 | DHCP | Dispatch desk | No | Springfield terminal |
| SPR-DISP-04 | DHCP | Dispatch desk | No | Springfield terminal |
| STM-DISP-05 | DHCP | Dispatch desk | No | Stamford terminal |
| STM-DISP-06 | DHCP | Dispatch desk | No | Stamford terminal |
| STM-DISP-10 | DHCP | Dispatch desk | No | Stamford terminal |
| WPL-DISP-03 | DHCP | Dispatch desk | No | White Plains terminal |
| WPL-DISP-09 | DHCP | Dispatch desk | No | White Plains terminal |
| WPL-DISP-11 | DHCP | Dispatch desk | No | White Plains terminal |
| WTB-DISP-03 | DHCP | Dispatch desk | No | Waterbury terminal |
| WTB-DISP-05 | DHCP | Dispatch desk | No | Waterbury terminal |
| WTB-DISP-12 | DHCP | Dispatch desk | No | Waterbury terminal |
| YNK-DISP-05 | DHCP | Dispatch desk | No | Yonkers terminal |
| YNK-DISP-11 | DHCP | Dispatch desk | No | Yonkers terminal |
| YNK-DISP-12 | DHCP | Dispatch desk | No | Yonkers terminal |

**Sheet: Service and admin accounts**

| account | use | normal host | group membership | password last set |
|---|---|---|---|---|
| svc\_routeplan | RoutePlan services and scheduled tasks | BPT-APP14 | Domain Admins (installer requirement, never removed); local admin APP14, SQL04 | 2017-08-14 |
| svc\_fuelmaster | Fuel island controller | BPT-APP17 |   | 2012-03-02 |
| svc\_sql\_hr | HR SQL instance | BPT-SQL02 |   | 2021-06-18 |
| svc\_sql\_fleet | Fleet SQL instance | BPT-SQL04 |   | 2021-06-18 |
| svc\_backupexec | Backup | BPT-FS02 | Backup Operators | 2022-10-05 |
| svc\_print | Print queues | BPT-PRT02 |   | 2019-01-22 |
| svc\_timeclock | Timekeeping web | BPT-APP11 |   | 2023-02-11 |
| svc\_sharepoint | Intranet | BPT-APP11 |   | 2022-04-27 |
| svc\_badge | Door access | BPT-SEC01 |   | 2018-11-30 |
| svc\_dispatchq | Dispatch queue | BPT-APP12 |   | 2023-09-08 |
| svc\_crystal | Report server | BPT-APP12 |   | 2016-05-19 |
| svc\_faxgw | Fax gateway | BPT-PRT02 |   | 2015-07-07 |
| svc\_wsus | Software distribution | BPT-APP19 | Local admin, all workstations | 2023-03-15 |
| svc\_gpsarchive | GPS archive loader | BPT-SQL04 |   | 2020-12-01 |
| svc\_monitor | Availability checks | BPT-MON01 | Event Log Readers | 2025-05-06 |
| gmsa\_web01\$ | Intranet app pool (managed account) | BPT-APP11 |   | auto |
| gmsa\_etl\$ | Fleet ETL (managed account) | BPT-SQL04 |   | auto |
| MSOL\_4c1f09be2d71 | Directory synchronization connector | BPT-AADC01 | Created by the sync installer | 2024-01-09 |
| a-cburns | Privileged account of C. Burns (e111206) | BPT-PAW-04 | Domain Admins | 2026-09-02 |

**Sheet: Remote access users**

| employee\_id | title | department | home\_location | second\_factor |
|---|---|---|---|---|
| e100412 | Director, Network Operations and Security | IT | Bridgeport HQ | Push |
| e101219 | Regional Operations Director | Operations | Hartford | Push |
| e101248 | Dispatch Supervisor | Terminals | New Haven | Push |
| e101285 | Route Planner | Routing | New London | Push |
| e101332 | Payroll Analyst | Payroll | Bridgeport HQ | TOTP |
| e101398 | Trainer | Safety | Yonkers | Push |
| e101457 | Contract Manager | Customer Accounts | Bridgeport HQ | FIDO2 key |
| e101460 | Systems Administrator | IT | Bridgeport HQ | Push |
| e101552 | Contract Manager | Customer Accounts | Bridgeport HQ | Push |
| e101662 | Claims Coordinator | Risk | Bridgeport HQ | Push |
| e101665 | HR Generalist | Human Resources | Bridgeport HQ | Push |
| e101706 | Payroll Analyst | Payroll | Bridgeport HQ | Push |
| e101729 | Contract Manager | Customer Accounts | Bridgeport HQ | TOTP |
| e101741 | Regional Operations Director | Operations | Waterbury | Push |
| e101793 | Claims Coordinator | Risk | Bridgeport HQ | Push |
| e101829 | Fleet Maintenance Planner | Maintenance | Bridgeport HQ | Push |
| e101831 | Systems Administrator | IT | Bridgeport HQ | TOTP |
| e101958 | Systems Administrator | IT | Bridgeport HQ | Push |
| e102087 | Associate General Counsel | Legal | Bridgeport HQ | Push |
| e102181 | Terminal Manager | Terminals | Milford | Push |
| e102213 | Dispatch Supervisor | Terminals | Danbury | Push |
| e102282 | Recruiter | Human Resources | Bridgeport HQ | Push |
| e102404 | Dispatch Supervisor | Terminals | White Plains | FIDO2 key |
| e102432 | Claims Coordinator | Risk | Bridgeport HQ | Push |
| e102468 | Fleet Maintenance Planner | Maintenance | Yonkers | TOTP |
| e102542 | Dispatch Supervisor | Terminals | Worcester | Push |
| e102557 | Trainer | Safety | Bridgeport HQ | Push |
| e102566 | Route Planner | Routing | White Plains | Push |
| e102580 | Payroll Analyst | Payroll | Bridgeport HQ | TOTP |
| e102630 | Recruiter | Human Resources | Bridgeport HQ | Push |
| e102713 | Fleet Maintenance Planner | Maintenance | Springfield | Push |
| e102794 | Dispatch Supervisor | Terminals | Newark | Push |
| e102838 | Contract Manager | Customer Accounts | Bridgeport HQ | Push |
| e102867 | Trainer | Safety | White Plains | Push |
| e102920 | Terminal Manager | Terminals | Bridgeport HQ | TOTP |
| e102930 | Recruiter | Human Resources | Bridgeport HQ | Push |
| e102940 | Regional Operations Director | Operations | New Haven | Push |
| e102974 | Dispatch Supervisor | Terminals | White Plains | TOTP |
| e103100 | Recruiter | Human Resources | Bridgeport HQ | Push |
| e103162 | Trainer | Safety | Milford | Push |
| e103223 | Fleet Maintenance Planner | Maintenance | Waterbury | Push |
| e103224 | Contract Manager | Customer Accounts | Bridgeport HQ | Push |
| e103256 | Payroll Analyst | Payroll | Bridgeport HQ | Push |
| e103335 | Payroll Analyst | Payroll | Bridgeport HQ | Push |
| e103395 | Dispatch Supervisor | Terminals | Danbury | Push |
| e103446 | Fleet Maintenance Planner | Maintenance | Worcester | Push |
| e103456 | HR Generalist | Human Resources | Bridgeport HQ | Push |
| e103459 | Accounts Payable Specialist | Finance | Bridgeport HQ | Push |
| e103512 | Claims Coordinator | Risk | Bridgeport HQ | FIDO2 key |
| e103516 | Recruiter | Human Resources | Bridgeport HQ | FIDO2 key |
| e103520 | Regional Operations Director | Operations | Stamford | FIDO2 key |
| e103561 | Recruiter | Human Resources | Bridgeport HQ | Push |
| e103601 | Systems Administrator | IT | Bridgeport HQ | Push |
| e103658 | Recruiter | Human Resources | Bridgeport HQ | Push |
| e103674 | Route Planner | Routing | White Plains | Push |
| e103685 | Terminal Manager | Terminals | Hempstead | Push |
| e103715 | Trainer | Safety | Milford | Push |
| e103781 | Payroll Analyst | Payroll | Bridgeport HQ | Push |
| e103795 | Systems Administrator | IT | Bridgeport HQ | Push |

… (353 more rows in the original file)

**Sheet: Contracted services**

| domain | vendor | use | agreement |
|---|---|---|---|
| routetiles.com | RouteTiles map service | RoutePlan map tiles, hourly from BPT-APP14 | PO 771204 |
| fleetsync.com | FleetSync telematics | Dispatch desks at every terminal | MSA 2023-118 |
| northeastoffsite.com | Northeast Offsite | Nightly encrypted backup copy from BPT-FS02 | MSA 2021-042 |
| bentonbenefits.com | Benton Benefits | Benefits portal |   |
| clockpunchhr.com | ClockPunch | Timekeeping |   |
| drivercertonline.com | DriverCert Online | Training |   |
| ctfuelcoop.com | Connecticut Fuel Cooperative | Fuel orders |   |
| printfleetmgr.com | PrintFleet | Printer monitoring |   |

**Sheet: Public address lookup**

| address | network | type | country |
|---|---|---|---|
| 192.0.2.144 | Cascadia Virtual Servers | Hosting / VPS | US |
| 192.0.2.201 | Cascadia Virtual Servers | Hosting / VPS | US |
| 198.18.40.4 | Hudson Valley Cable | Residential ISP | US |
| 198.18.40.24 | Northeast Cable Broadband | Residential ISP | US |
| 198.18.40.25 | Sound Fiber Internet | Residential ISP | US |
| 198.18.40.65 | Keystone Broadband | Residential ISP | US |
| 198.18.40.91 | Hudson Valley Cable | Residential ISP | US |
| 198.18.40.106 | Hudson Valley Cable | Residential ISP | US |
| 198.18.40.139 | Keystone Broadband | Residential ISP | US |
| 198.18.40.141 | Northeast Cable Broadband | Residential ISP | US |
| 198.18.40.150 | Sound Fiber Internet | Residential ISP | US |
| 198.18.40.182 | Keystone Broadband | Residential ISP | US |
| 198.18.40.203 | Hudson Valley Cable | Residential ISP | US |
| 198.18.40.208 | Keystone Broadband | Residential ISP | US |
| 198.18.40.212 | Sound Fiber Internet | Residential ISP | US |
| 198.18.40.216 | Sound Fiber Internet | Residential ISP | US |
| 198.18.40.227 | Sound Fiber Internet | Residential ISP | US |
| 198.18.41.10 | Hudson Valley Cable | Residential ISP | US |
| 198.18.41.18 | Northeast Cable Broadband | Residential ISP | US |
| 198.18.41.26 | Hudson Valley Cable | Residential ISP | US |
| 198.18.41.30 | Sound Fiber Internet | Residential ISP | US |
| 198.18.41.34 | Sound Fiber Internet | Residential ISP | US |
| 198.18.41.45 | Keystone Broadband | Residential ISP | US |
| 198.18.41.46 | Keystone Broadband | Residential ISP | US |
| 198.18.41.48 | Keystone Broadband | Residential ISP | US |
| 198.18.41.54 | Sound Fiber Internet | Residential ISP | US |
| 198.18.41.67 | Northeast Cable Broadband | Residential ISP | US |
| 198.18.41.76 | Hudson Valley Cable | Residential ISP | US |
| 198.18.41.82 | Northeast Cable Broadband | Residential ISP | US |
| 198.18.41.83 | Sound Fiber Internet | Residential ISP | US |
| 198.18.41.98 | Hudson Valley Cable | Residential ISP | US |
| 198.18.41.115 | Northeast Cable Broadband | Residential ISP | US |
| 198.18.41.127 | Keystone Broadband | Residential ISP | US |
| 198.18.41.174 | Keystone Broadband | Residential ISP | US |
| 198.18.41.187 | Hudson Valley Cable | Residential ISP | US |
| 198.18.41.190 | Sound Fiber Internet | Residential ISP | US |
| 198.18.41.194 | Keystone Broadband | Residential ISP | US |
| 198.18.41.199 | Hudson Valley Cable | Residential ISP | US |
| 198.18.41.208 | Hudson Valley Cable | Residential ISP | US |
| 198.18.41.221 | Hudson Valley Cable | Residential ISP | US |
| 198.18.41.223 | Northeast Cable Broadband | Residential ISP | US |
| 198.18.41.237 | Keystone Broadband | Residential ISP | US |
| 198.18.41.241 | Keystone Broadband | Residential ISP | US |
| 198.18.41.247 | Hudson Valley Cable | Residential ISP | US |
| 198.18.42.4 | Sound Fiber Internet | Residential ISP | US |
| 198.18.42.5 | Keystone Broadband | Residential ISP | US |
| 198.18.42.6 | Northeast Cable Broadband | Residential ISP | US |
| 198.18.42.12 | Sound Fiber Internet | Residential ISP | US |
| 198.18.42.16 | Hudson Valley Cable | Residential ISP | US |
| 198.18.42.18 | Hudson Valley Cable | Residential ISP | US |
| 198.18.42.40 | Keystone Broadband | Residential ISP | US |
| 198.18.42.43 | Keystone Broadband | Residential ISP | US |
| 198.18.42.49 | Sound Fiber Internet | Residential ISP | US |
| 198.18.42.57 | Northeast Cable Broadband | Residential ISP | US |
| 198.18.42.83 | Sound Fiber Internet | Residential ISP | US |
| 198.18.42.93 | Sound Fiber Internet | Residential ISP | US |
| 198.18.42.108 | Keystone Broadband | Residential ISP | US |
| 198.18.42.147 | Keystone Broadband | Residential ISP | US |
| 198.18.42.154 | Sound Fiber Internet | Residential ISP | US |

… (887 more rows in the original file)

**Sheet: Changes**

| change | description | start (Eastern) | end (Eastern) | owner | state |
|---|---|---|---|---|---|
| CHG0031820 | Gateway restart, certificate renewal. All sessions cleared. | 2026-10-29 23:00 | 2026-10-29 23:55 | N. Holmes | Closed |
| CHG0031846 | RoutePlan winter timetable load | 2026-11-01 13:00 | 2026-11-01 16:00 | Routing | Closed |
| CHG0031877 | Quarterly authenticated scan, server subnets, from BPT-SCAN01 | 2026-11-03 22:00 | 2026-11-04 04:00 | N. Holmes | Closed |
| CHG0031902 | Permission clean-up, restricted shares on BPT-FS03, from BPT-PAW-04 | 2026-11-06 18:00 | 2026-11-06 20:00 | C. Burns | Closed |
| CHG0031915 | HQ 2nd floor switch replacement; desks re-patched in groups | 2026-11-10 08:30 | 2026-11-10 12:30 | Network Operations | Closed |
| CHG0031921 | Emergency: block 192.0.2.201 and 198.51.100.77 at BPT-FW01/02 (rule 97) | 2026-11-10 16:38 | 2026-11-10 16:45 | H. Morgan | Closed |
| CHG0031940 | Quarterly UPS battery test, Danbury and Waterbury | 2026-11-19 19:00 | 2026-11-19 21:00 | Facilities | Scheduled |

## ra-gw01\_http.log

[Open the file](inputs/ra-gw01_http.log) · log, 278 KB

```
2026-10-30 00:36:44 198.18.80.177 "GET /.env HTTP/1.1" 404 req=175 resp=215 ua="Mozilla/5.0"
2026-10-30 01:38:51 198.18.80.209 "GET /vpn/idp/discovery HTTP/1.1" 200 req=101 resp=1153 ua="Mozilla/5.0"
2026-10-30 01:47:00 198.18.80.157 "GET /favicon.ico HTTP/1.1" 200 req=274 resp=4293 ua="curl/8.4"
2026-10-30 04:29:50 198.18.81.69 "GET /robots.txt HTTP/1.1" 404 req=147 resp=222 ua="-"
2026-10-30 05:10:26 198.18.46.9 "GET /vpn/login HTTP/1.1" 200 req=457 resp=8226 ua="StratConnect/5.7.9 (Windows NT 10.0)"
2026-10-30 05:10:27 198.18.46.9 "GET /vpn/idp/discovery HTTP/1.1" 200 req=429 resp=1148 ua="StratConnect/5.7.9 (Windows NT 10.0)"
2026-10-30 06:02:05 198.18.60.64 "GET /vpn/login HTTP/1.1" 200 req=433 resp=8222 ua="StratConnect/5.8.1 (Windows NT 10.0)"
2026-10-30 06:02:06 198.18.60.64 "GET /vpn/idp/discovery HTTP/1.1" 200 req=462 resp=1158 ua="StratConnect/5.8.1 (Windows NT 10.0)"
2026-10-30 06:06:32 198.18.65.173 "GET /vpn/login HTTP/1.1" 200 req=398 resp=8223 ua="StratConnect/5.8.1 (macOS 15)"
2026-10-30 06:06:33 198.18.65.173 "GET /vpn/idp/discovery HTTP/1.1" 200 req=426 resp=1151 ua="StratConnect/5.8.1 (macOS 15)"
2026-10-30 06:06:52 198.18.80.243 "GET /.env HTTP/1.1" 404 req=158 resp=215 ua="-"
2026-10-30 06:12:23 198.18.63.99 "GET /vpn/login HTTP/1.1" 200 req=441 resp=8233 ua="StratConnect/5.8.1 (macOS 15)"
2026-10-30 06:12:24 198.18.63.99 "GET /vpn/idp/discovery HTTP/1.1" 200 req=424 resp=1150 ua="StratConnect/5.8.1 (macOS 15)"
2026-10-30 06:12:33 198.18.80.117 "GET /owa/ HTTP/1.1" 404 req=285 resp=223 ua="-"
2026-10-30 06:18:33 198.18.54.55 "GET /vpn/login HTTP/1.1" 200 req=413 resp=8240 ua="StratConnect/5.8.1 (Windows NT 10.0)"
2026-10-30 06:18:34 198.18.54.55 "GET /vpn/idp/discovery HTTP/1.1" 200 req=410 resp=1151 ua="StratConnect/5.8.1 (Windows NT 10.0)"
2026-10-30 06:21:04 198.18.64.193 "GET /vpn/login HTTP/1.1" 200 req=388 resp=8238 ua="StratConnect/5.8.1 (Windows NT 10.0)"
2026-10-30 06:21:05 198.18.64.193 "GET /vpn/idp/discovery HTTP/1.1" 200 req=407 resp=1154 ua="StratConnect/5.8.1 (Windows NT 10.0)"
2026-10-30 06:36:23 198.18.54.237 "GET /vpn/login HTTP/1.1" 200 req=458 resp=8211 ua="StratConnect/5.8.1 (Windows NT 10.0)"
2026-10-30 06:36:24 198.18.54.237 "GET /vpn/idp/discovery HTTP/1.1" 200 req=431 resp=1162 ua="StratConnect/5.8.1 (Windows NT 10.0)"
2026-10-30 06:53:56 198.18.46.139 "GET /vpn/login HTTP/1.1" 200 req=438 resp=8216 ua="StratConnect/5.8.1 (macOS 15)"
2026-10-30 06:53:57 198.18.46.139 "GET /vpn/idp/discovery HTTP/1.1" 200 req=407 resp=1151 ua="StratConnect/5.8.1 (macOS 15)"
2026-10-30 07:10:48 198.18.47.143 "GET /vpn/login HTTP/1.1" 200 req=389 resp=8238 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 07:10:49 198.18.47.143 "GET /vpn/idp/discovery HTTP/1.1" 200 req=418 resp=1156 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 07:11:13 198.18.52.63 "GET /vpn/login HTTP/1.1" 200 req=426 resp=8221 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 07:11:14 198.18.52.63 "GET /vpn/idp/discovery HTTP/1.1" 200 req=462 resp=1150 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 07:15:34 198.18.50.79 "GET /vpn/login HTTP/1.1" 200 req=417 resp=8231 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 07:15:35 198.18.50.79 "GET /vpn/idp/discovery HTTP/1.1" 200 req=435 resp=1160 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 07:15:41 198.18.61.22 "GET /vpn/login HTTP/1.1" 200 req=415 resp=8217 ua="StratConnect-Mobile/5.8.0 (iOS 19)"
2026-10-30 07:15:42 198.18.61.22 "GET /vpn/idp/discovery HTTP/1.1" 200 req=428 resp=1163 ua="StratConnect-Mobile/5.8.0 (iOS 19)"
2026-10-30 07:23:10 198.18.47.80 "GET /vpn/login HTTP/1.1" 200 req=406 resp=8236 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 07:23:11 198.18.47.80 "GET /vpn/idp/discovery HTTP/1.1" 200 req=411 resp=1155 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 07:26:26 198.18.61.243 "GET /vpn/login HTTP/1.1" 200 req=446 resp=8223 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 07:26:27 198.18.61.243 "GET /vpn/idp/discovery HTTP/1.1" 200 req=422 resp=1149 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 08:04:28 198.18.51.238 "GET /vpn/login HTTP/1.1" 200 req=427 resp=8228 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 08:04:29 198.18.51.238 "GET /vpn/idp/discovery HTTP/1.1" 200 req=409 resp=1150 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 08:09:11 198.18.40.216 "GET /vpn/login HTTP/1.1" 200 req=418 resp=8238 ua="StratConnect/5.8.1 (Windows NT 10.0)"
2026-10-30 08:09:12 198.18.40.216 "GET /vpn/idp/discovery HTTP/1.1" 200 req=412 resp=1147 ua="StratConnect/5.8.1 (Windows NT 10.0)"
2026-10-30 08:10:05 198.18.44.194 "GET /vpn/login HTTP/1.1" 200 req=437 resp=8215 ua="StratConnect/5.8.1 (macOS 15)"
2026-10-30 08:10:06 198.18.44.194 "GET /vpn/idp/discovery HTTP/1.1" 200 req=449 resp=1146 ua="StratConnect/5.8.1 (macOS 15)"
2026-10-30 08:17:52 198.18.80.9 "GET /vpn/login HTTP/1.1" 200 req=155 resp=8223 ua="Mozilla/5.0"
2026-10-30 08:26:13 198.18.81.69 "GET /.env HTTP/1.1" 404 req=151 resp=220 ua="curl/8.4"
2026-10-30 08:51:27 198.18.55.184 "GET /vpn/login HTTP/1.1" 200 req=452 resp=8217 ua="StratConnect/5.8.1 (Windows NT 10.0)"
2026-10-30 08:51:28 198.18.55.184 "GET /vpn/idp/discovery HTTP/1.1" 200 req=419 resp=1159 ua="StratConnect/5.8.1 (Windows NT 10.0)"
2026-10-30 09:01:44 198.18.41.26 "GET /vpn/login HTTP/1.1" 200 req=449 resp=8232 ua="StratConnect/5.8.1 (macOS 15)"
2026-10-30 09:01:45 198.18.41.26 "GET /vpn/idp/discovery HTTP/1.1" 200 req=403 resp=1152 ua="StratConnect/5.8.1 (macOS 15)"
2026-10-30 09:06:27 198.18.50.29 "GET /vpn/login HTTP/1.1" 200 req=420 resp=8231 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 09:06:28 198.18.50.29 "GET /vpn/idp/discovery HTTP/1.1" 200 req=424 resp=1147 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 09:06:29 198.18.65.197 "GET /vpn/login HTTP/1.1" 200 req=399 resp=8211 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 09:06:30 198.18.65.197 "GET /vpn/idp/discovery HTTP/1.1" 200 req=447 resp=1155 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 09:10:26 198.18.43.228 "GET /vpn/login HTTP/1.1" 200 req=399 resp=8237 ua="StratConnect/5.8.1 (Windows NT 10.0)"
2026-10-30 09:10:27 198.18.43.228 "GET /vpn/idp/discovery HTTP/1.1" 200 req=435 resp=1151 ua="StratConnect/5.8.1 (Windows NT 10.0)"
2026-10-30 09:18:52 198.18.81.21 "GET /vpn/idp/discovery HTTP/1.1" 200 req=118 resp=1158 ua="Mozilla/5.0"
2026-10-30 09:24:52 198.18.80.249 "GET /.env HTTP/1.1" 404 req=295 resp=219 ua="curl/8.4"
2026-10-30 09:32:52 198.18.52.253 "GET /vpn/login HTTP/1.1" 200 req=408 resp=8211 ua="StratConnect/5.8.1 (Windows NT 10.0)"
2026-10-30 09:32:53 198.18.52.253 "GET /vpn/idp/discovery HTTP/1.1" 200 req=463 resp=1156 ua="StratConnect/5.8.1 (Windows NT 10.0)"
2026-10-30 09:36:53 198.18.80.117 "GET /favicon.ico HTTP/1.1" 200 req=130 resp=4286 ua="curl/8.4"
2026-10-30 09:40:35 198.18.53.188 "GET /vpn/login HTTP/1.1" 200 req=425 resp=8215 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 09:40:36 198.18.53.188 "GET /vpn/idp/discovery HTTP/1.1" 200 req=433 resp=1145 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 09:42:40 198.18.50.55 "GET /vpn/login HTTP/1.1" 200 req=388 resp=8229 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 09:42:41 198.18.50.55 "GET /vpn/idp/discovery HTTP/1.1" 200 req=412 resp=1158 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 09:42:41 198.18.80.177 "GET /robots.txt HTTP/1.1" 404 req=214 resp=219 ua="curl/8.4"
2026-10-30 09:50:58 198.18.58.243 "GET /vpn/login HTTP/1.1" 200 req=419 resp=8212 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 09:50:59 198.18.58.243 "GET /vpn/idp/discovery HTTP/1.1" 200 req=433 resp=1151 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 10:17:51 198.18.81.132 "GET /vpn/login HTTP/1.1" 200 req=239 resp=8221 ua="python-requests/2.31"
2026-10-30 10:32:00 198.18.80.247 "GET /vpn/idp/discovery HTTP/1.1" 200 req=250 resp=1159 ua="python-requests/2.31"
2026-10-30 10:40:19 198.18.81.205 "GET /owa/ HTTP/1.1" 404 req=144 resp=216 ua="curl/8.4"
2026-10-30 10:52:16 198.18.80.252 "GET /favicon.ico HTTP/1.1" 200 req=206 resp=4292 ua="-"
2026-10-30 11:32:52 198.18.80.9 "GET /wp-login.php HTTP/1.1" 404 req=157 resp=215 ua="curl/8.4"
2026-10-30 11:35:26 198.18.81.49 "GET /robots.txt HTTP/1.1" 404 req=212 resp=221 ua="python-requests/2.31"
2026-10-30 11:39:45 198.18.80.243 "GET /wp-login.php HTTP/1.1" 404 req=163 resp=220 ua="python-requests/2.31"
2026-10-30 11:56:50 198.18.80.177 "GET /.env HTTP/1.1" 404 req=119 resp=220 ua="curl/8.4"
2026-10-30 12:20:43 198.18.53.200 "GET /vpn/login HTTP/1.1" 200 req=454 resp=8226 ua="StratConnect/5.8.1 (Windows NT 10.0)"
2026-10-30 12:20:44 198.18.53.200 "GET /vpn/idp/discovery HTTP/1.1" 200 req=414 resp=1149 ua="StratConnect/5.8.1 (Windows NT 10.0)"
2026-10-30 12:26:17 198.18.81.153 "GET /robots.txt HTTP/1.1" 404 req=199 resp=214 ua="curl/8.4"
2026-10-30 12:41:51 198.18.56.96 "GET /vpn/login HTTP/1.1" 200 req=396 resp=8238 ua="StratConnect/5.8.1 (Windows NT 10.0)"
2026-10-30 12:41:52 198.18.56.96 "GET /vpn/idp/discovery HTTP/1.1" 200 req=430 resp=1161 ua="StratConnect/5.8.1 (Windows NT 10.0)"
2026-10-30 12:51:37 198.18.81.246 "GET / HTTP/1.1" 200 req=214 resp=329 ua="-"
2026-10-30 13:03:39 198.18.46.119 "GET /vpn/login HTTP/1.1" 200 req=457 resp=8231 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 13:03:40 198.18.46.119 "GET /vpn/idp/discovery HTTP/1.1" 200 req=435 resp=1159 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 13:07:57 198.18.81.232 "GET /favicon.ico HTTP/1.1" 200 req=144 resp=4291 ua="Mozilla/5.0"
2026-10-30 13:20:14 198.18.43.73 "GET /vpn/login HTTP/1.1" 200 req=399 resp=8217 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 13:20:15 198.18.43.73 "GET /vpn/idp/discovery HTTP/1.1" 200 req=447 resp=1145 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 15:58:44 198.18.81.16 "GET /admin HTTP/1.1" 404 req=90 resp=219 ua="Mozilla/5.0"
2026-10-30 16:05:02 198.18.45.237 "GET /vpn/login HTTP/1.1" 200 req=415 resp=8234 ua="StratConnect/5.7.9 (Windows NT 10.0)"
2026-10-30 16:05:03 198.18.45.237 "GET /vpn/idp/discovery HTTP/1.1" 200 req=418 resp=1144 ua="StratConnect/5.7.9 (Windows NT 10.0)"
2026-10-30 16:23:09 198.18.52.148 "GET /vpn/login HTTP/1.1" 200 req=403 resp=8236 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 16:23:10 198.18.52.148 "GET /vpn/idp/discovery HTTP/1.1" 200 req=403 resp=1146 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 16:24:17 198.18.65.32 "GET /vpn/login HTTP/1.1" 200 req=411 resp=8239 ua="StratConnect/5.8.1 (macOS 15)"
2026-10-30 16:24:18 198.18.65.32 "GET /vpn/idp/discovery HTTP/1.1" 200 req=419 resp=1149 ua="StratConnect/5.8.1 (macOS 15)"
2026-10-30 16:27:06 198.18.81.153 "GET /robots.txt HTTP/1.1" 404 req=260 resp=221 ua="-"
2026-10-30 16:28:26 198.18.60.192 "GET /vpn/login HTTP/1.1" 200 req=418 resp=8235 ua="StratConnect/5.7.9 (Windows NT 10.0)"
2026-10-30 16:28:27 198.18.60.192 "GET /vpn/idp/discovery HTTP/1.1" 200 req=411 resp=1161 ua="StratConnect/5.7.9 (Windows NT 10.0)"
2026-10-30 16:44:35 198.18.64.143 "GET /vpn/login HTTP/1.1" 200 req=420 resp=8213 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 16:44:36 198.18.64.143 "GET /vpn/idp/discovery HTTP/1.1" 200 req=451 resp=1150 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 16:54:33 198.18.80.172 "GET /wp-login.php HTTP/1.1" 404 req=182 resp=223 ua="Mozilla/5.0"
2026-10-30 16:59:30 198.18.52.51 "GET /vpn/login HTTP/1.1" 200 req=447 resp=8219 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 16:59:31 198.18.52.51 "GET /vpn/idp/discovery HTTP/1.1" 200 req=450 resp=1148 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 17:02:48 198.18.57.220 "GET /vpn/login HTTP/1.1" 200 req=439 resp=8233 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 17:02:49 198.18.57.220 "GET /vpn/idp/discovery HTTP/1.1" 200 req=423 resp=1157 ua="StratConnect/5.8.1 (Windows NT 11.0)"
2026-10-30 17:09:42 198.18.80.117 "GET /vpn/idp/discovery HTTP/1.1" 200 req=198 resp=1155 ua="-"

… (the rest is in the original file)
```

## ra-gw01\_session.log

[Open the file](inputs/ra-gw01_session.log) · log, 1.0 MB

```
Oct 30 05:11:02 ra-gw01 sslvpnd[2211]: seq=1180342 evt=AUTH_OK user=e120472 src=198.18.46.9 dev=D-062240a105
Oct 30 05:11:18 ra-gw01 sslvpnd[2211]: seq=1180343 evt=MFA_OK user=e120472 src=198.18.46.9 method=PUSH
Oct 30 05:11:34 ra-gw01 sslvpnd[2211]: seq=1180344 evt=SESSION_START user=e120472 sid=e74b0fb63571509b1e9e src=198.18.46.9 dev=D-062240a105 tun=10.60.8.97 client="StratConnect/5.7.9 (Windows NT 10.0)"
Oct 30 06:02:24 ra-gw01 sslvpnd[2211]: seq=1180345 evt=AUTH_OK user=e116677 src=198.18.60.64 dev=D-be4de89ae0
Oct 30 06:02:30 ra-gw01 sslvpnd[2211]: seq=1180346 evt=MFA_OK user=e116677 src=198.18.60.64 method=PUSH
Oct 30 06:03:08 ra-gw01 sslvpnd[2211]: seq=1180347 evt=SESSION_START user=e116677 sid=4a359fee9857102d078f src=198.18.60.64 dev=D-be4de89ae0 tun=10.60.9.140 client="StratConnect/5.8.1 (Windows NT 10.0)"
Oct 30 06:07:06 ra-gw01 sslvpnd[2211]: seq=1180348 evt=AUTH_OK user=e106739 src=198.18.65.173 dev=D-60249e4550
Oct 30 06:07:14 ra-gw01 sslvpnd[2211]: seq=1180349 evt=MFA_OK user=e106739 src=198.18.65.173 method=TOTP
Oct 30 06:07:44 ra-gw01 sslvpnd[2211]: seq=1180350 evt=SESSION_START user=e106739 sid=36c5784cc1dd6437c0ff src=198.18.65.173 dev=D-60249e4550 tun=10.60.8.66 client="StratConnect/5.8.1 (macOS 15)"
Oct 30 06:12:49 ra-gw01 sslvpnd[2211]: seq=1180351 evt=AUTH_OK user=e106784 src=198.18.63.99 dev=D-eee374ceb6
Oct 30 06:13:05 ra-gw01 sslvpnd[2211]: seq=1180352 evt=MFA_OK user=e106784 src=198.18.63.99 method=PUSH
Oct 30 06:13:35 ra-gw01 sslvpnd[2211]: seq=1180353 evt=SESSION_START user=e106784 sid=269228c66992cd8de9b7 src=198.18.63.99 dev=D-eee374ceb6 tun=10.60.8.147 client="StratConnect/5.8.1 (macOS 15)"
Oct 30 06:18:44 ra-gw01 sslvpnd[2211]: seq=1180354 evt=AUTH_OK user=e105497 src=198.18.54.55 dev=D-94ac6e43ee
Oct 30 06:19:01 ra-gw01 sslvpnd[2211]: seq=1180355 evt=MFA_OK user=e105497 src=198.18.54.55 method=PUSH
Oct 30 06:19:31 ra-gw01 sslvpnd[2211]: seq=1180356 evt=SESSION_START user=e105497 sid=23efe43295608294f47b src=198.18.54.55 dev=D-94ac6e43ee tun=10.60.9.95 client="StratConnect/5.8.1 (Windows NT 10.0)"
Oct 30 06:20:25 ra-gw01 sslvpnd[2211]: seq=1180357 evt=TUNNEL_DOWN user=e120472 sid=e74b0fb63571509b1e9e src=198.18.46.9 tun=10.60.8.97 reason=CLIENT_DISCONNECT
Oct 30 06:21:36 ra-gw01 sslvpnd[2211]: seq=1180358 evt=AUTH_OK user=e116297 src=198.18.64.193 dev=D-afde1163e0
Oct 30 06:21:46 ra-gw01 sslvpnd[2211]: seq=1180359 evt=MFA_OK user=e116297 src=198.18.64.193 method=PUSH
Oct 30 06:22:14 ra-gw01 sslvpnd[2211]: seq=1180360 evt=SESSION_START user=e116297 sid=4fe3f76c872c4f048db6 src=198.18.64.193 dev=D-afde1163e0 tun=10.60.9.199 client="StratConnect/5.8.1 (Windows NT 10.0)"
Oct 30 06:36:52 ra-gw01 sslvpnd[2211]: seq=1180361 evt=AUTH_OK user=e111943 src=198.18.54.237 dev=D-223b695f38
Oct 30 06:37:12 ra-gw01 sslvpnd[2211]: seq=1180362 evt=MFA_OK user=e111943 src=198.18.54.237 method=PUSH
Oct 30 06:37:34 ra-gw01 sslvpnd[2211]: seq=1180363 evt=SESSION_START user=e111943 sid=15ead5d1d5b63bcdf3e5 src=198.18.54.237 dev=D-223b695f38 tun=10.60.9.180 client="StratConnect/5.8.1 (Windows NT 10.0)"
Oct 30 06:50:02 ra-gw01 sslvpnd[2211]: seq=1180364 evt=TUNNEL_DOWN user=e106739 sid=36c5784cc1dd6437c0ff src=198.18.65.173 tun=10.60.8.66 reason=CLIENT_DISCONNECT
Oct 30 06:50:04 ra-gw01 sslvpnd[2211]: seq=1180365 evt=SESSION_END user=e106739 sid=36c5784cc1dd6437c0ff reason=LOGOUT
Oct 30 06:54:13 ra-gw01 sslvpnd[2211]: seq=1180366 evt=AUTH_OK user=e114524 src=198.18.46.139 dev=D-899ad3258b
Oct 30 06:54:28 ra-gw01 sslvpnd[2211]: seq=1180367 evt=MFA_OK user=e114524 src=198.18.46.139 method=PUSH
Oct 30 06:54:57 ra-gw01 sslvpnd[2211]: seq=1180368 evt=SESSION_START user=e114524 sid=343ea5a818fc3dfd4371 src=198.18.46.139 dev=D-899ad3258b tun=10.60.9.40 client="StratConnect/5.8.1 (macOS 15)"
Oct 30 06:56:11 ra-gw01 sslvpnd[2211]: seq=1180369 evt=AUTH_FAIL user=e102580 src=198.18.42.93 reason=BAD_PASSWORD
Oct 30 06:56:25 ra-gw01 sslvpnd[2211]: seq=1180370 evt=AUTH_FAIL user=e102580 src=198.18.42.93 reason=BAD_PASSWORD
Oct 30 06:56:39 ra-gw01 sslvpnd[2211]: seq=1180371 evt=AUTH_FAIL user=e102580 src=198.18.42.93 reason=BAD_PASSWORD
Oct 30 07:11:27 ra-gw01 sslvpnd[2211]: seq=1180372 evt=AUTH_OK user=e103256 src=198.18.52.63 dev=D-3e6484bd09
Oct 30 07:11:29 ra-gw01 sslvpnd[2211]: seq=1180373 evt=AUTH_OK user=e117224 src=198.18.47.143 dev=D-29547509ab
Oct 30 07:11:38 ra-gw01 sslvpnd[2211]: seq=1180374 evt=MFA_OK user=e103256 src=198.18.52.63 method=PUSH
Oct 30 07:11:48 ra-gw01 sslvpnd[2211]: seq=1180375 evt=MFA_OK user=e117224 src=198.18.47.143 method=TOTP
Oct 30 07:11:52 ra-gw01 sslvpnd[2211]: seq=1180376 evt=SESSION_START user=e117224 sid=bc7d9f25688a530c476b src=198.18.47.143 dev=D-29547509ab tun=10.60.8.33 client="StratConnect/5.8.1 (Windows NT 11.0)"
Oct 30 07:12:17 ra-gw01 sslvpnd[2211]: seq=1180377 evt=SESSION_START user=e103256 sid=f0bf5b054faa5770901d src=198.18.52.63 dev=D-3e6484bd09 tun=10.60.8.234 client="StratConnect/5.8.1 (Windows NT 11.0)"
Oct 30 07:16:13 ra-gw01 sslvpnd[2211]: seq=1180378 evt=AUTH_OK user=e105318 src=198.18.61.22 dev=D-03670ef4d4
Oct 30 07:16:20 ra-gw01 sslvpnd[2211]: seq=1180379 evt=MFA_OK user=e105318 src=198.18.61.22 method=TOTP
Oct 30 07:16:24 ra-gw01 sslvpnd[2211]: seq=1180380 evt=AUTH_OK user=e122098 src=198.18.50.79 dev=D-126e790aef
Oct 30 07:16:32 ra-gw01 sslvpnd[2211]: seq=1180381 evt=MFA_OK user=e122098 src=198.18.50.79 method=TOTP
Oct 30 07:16:41 ra-gw01 sslvpnd[2211]: seq=1180382 evt=SESSION_START user=e105318 sid=61921eefa41f7c171e9e src=198.18.61.22 dev=D-03670ef4d4 tun=10.60.8.32 client="StratConnect-Mobile/5.8.0 (iOS 19)"
Oct 30 07:16:50 ra-gw01 sslvpnd[2211]: seq=1180383 evt=SESSION_START user=e122098 sid=432331113e4a5e8a780c src=198.18.50.79 dev=D-126e790aef tun=10.60.8.180 client="StratConnect/5.8.1 (Windows NT 11.0)"
Oct 30 07:23:20 ra-gw01 sslvpnd[2211]: seq=1180384 evt=AUTH_OK user=e115072 src=198.18.47.80 dev=D-87d80d12c7
Oct 30 07:23:39 ra-gw01 sslvpnd[2211]: seq=1180385 evt=MFA_OK user=e115072 src=198.18.47.80 method=PUSH
Oct 30 07:24:12 ra-gw01 sslvpnd[2211]: seq=1180386 evt=SESSION_START user=e115072 sid=f596934efeabbf6f49d0 src=198.18.47.80 dev=D-87d80d12c7 tun=10.60.9.86 client="StratConnect/5.8.1 (Windows NT 11.0)"
Oct 30 07:27:07 ra-gw01 sslvpnd[2211]: seq=1180387 evt=AUTH_OK user=e117081 src=198.18.61.243 dev=D-0ea74c97c7
Oct 30 07:27:20 ra-gw01 sslvpnd[2211]: seq=1180388 evt=MFA_OK user=e117081 src=198.18.61.243 method=PUSH
Oct 30 07:27:35 ra-gw01 sslvpnd[2211]: seq=1180389 evt=SESSION_START user=e117081 sid=4bd767777e406931b5a7 src=198.18.61.243 dev=D-0ea74c97c7 tun=10.60.8.75 client="StratConnect/5.8.1 (Windows NT 11.0)"
Oct 30 08:05:04 ra-gw01 sslvpnd[2211]: seq=1180390 evt=AUTH_OK user=e113871 src=198.18.51.238 dev=D-d8ef1d52b6
Oct 30 08:05:25 ra-gw01 sslvpnd[2211]: seq=1180391 evt=MFA_OK user=e113871 src=198.18.51.238 method=PUSH
Oct 30 08:05:32 ra-gw01 sslvpnd[2211]: seq=1180392 evt=SESSION_START user=e113871 sid=028ce707b7bade1f95c7 src=198.18.51.238 dev=D-d8ef1d52b6 tun=10.60.9.44 client="StratConnect/5.8.1 (Windows NT 11.0)"
Oct 30 08:09:51 ra-gw01 sslvpnd[2211]: seq=1180393 evt=AUTH_OK user=e113762 src=198.18.40.216 dev=D-37254d2ddd
Oct 30 08:10:00 ra-gw01 sslvpnd[2211]: seq=1180394 evt=MFA_OK user=e113762 src=198.18.40.216 method=PUSH
Oct 30 08:10:18 ra-gw01 sslvpnd[2211]: seq=1180395 evt=SESSION_START user=e113762 sid=893f2c7f9b96d2e81a7c src=198.18.40.216 dev=D-37254d2ddd tun=10.60.8.157 client="StratConnect/5.8.1 (Windows NT 10.0)"
Oct 30 08:10:33 ra-gw01 sslvpnd[2211]: seq=1180396 evt=AUTH_OK user=e119588 src=198.18.44.194 dev=D-7e12590b48
Oct 30 08:10:49 ra-gw01 sslvpnd[2211]: seq=1180397 evt=MFA_OK user=e119588 src=198.18.44.194 method=FIDO2
Oct 30 08:11:04 ra-gw01 sslvpnd[2211]: seq=1180398 evt=SESSION_START user=e119588 sid=9358110892f9b6df2a4e src=198.18.44.194 dev=D-7e12590b48 tun=10.60.8.82 client="StratConnect/5.8.1 (macOS 15)"
Oct 30 08:17:19 ra-gw01 sslvpnd[2211]: seq=1180399 evt=AUTH_FAIL user=e119719 src=198.18.56.90 reason=BAD_PASSWORD
Oct 30 08:46:51 ra-gw01 sslvpnd[2211]: seq=1180400 evt=TUNNEL_DOWN user=e117224 sid=bc7d9f25688a530c476b src=198.18.47.143 tun=10.60.8.33 reason=DPD_TIMEOUT
Oct 30 08:46:53 ra-gw01 sslvpnd[2211]: seq=1180401 evt=SESSION_END user=e117224 sid=bc7d9f25688a530c476b reason=LOGOUT
Oct 30 08:51:52 ra-gw01 sslvpnd[2211]: seq=1180402 evt=AUTH_OK user=e122349 src=198.18.55.184 dev=D-4949d5fade
Oct 30 08:52:08 ra-gw01 sslvpnd[2211]: seq=1180403 evt=MFA_OK user=e122349 src=198.18.55.184 method=PUSH
Oct 30 08:52:33 ra-gw01 sslvpnd[2211]: seq=1180404 evt=SESSION_START user=e122349 sid=84f84fcc24f792f308be src=198.18.55.184 dev=D-4949d5fade tun=10.60.8.198 client="StratConnect/5.8.1 (Windows NT 10.0)"
Oct 30 09:01:17 ra-gw01 sslvpnd[2211]: seq=1180405 evt=AUTH_FAIL user=e101457 src=198.18.41.187 reason=BAD_PASSWORD
Oct 30 09:01:31 ra-gw01 sslvpnd[2211]: seq=1180406 evt=AUTH_FAIL user=e101457 src=198.18.41.187 reason=BAD_PASSWORD
Oct 30 09:01:45 ra-gw01 sslvpnd[2211]: seq=1180407 evt=AUTH_FAIL user=e101457 src=198.18.41.187 reason=BAD_PASSWORD
Oct 30 09:02:05 ra-gw01 sslvpnd[2211]: seq=1180408 evt=AUTH_OK user=e101662 src=198.18.41.26 dev=D-07d73ac8d8
Oct 30 09:02:25 ra-gw01 sslvpnd[2211]: seq=1180409 evt=MFA_OK user=e101662 src=198.18.41.26 method=PUSH
Oct 30 09:02:50 ra-gw01 sslvpnd[2211]: seq=1180410 evt=SESSION_START user=e101662 sid=b5ac6d38b6f9dfd7f231 src=198.18.41.26 dev=D-07d73ac8d8 tun=10.60.9.241 client="StratConnect/5.8.1 (macOS 15)"
Oct 30 09:03:23 ra-gw01 sslvpnd[2211]: seq=1180411 evt=TUNNEL_DOWN user=e115072 sid=f596934efeabbf6f49d0 src=198.18.47.80 tun=10.60.9.86 reason=CLIENT_DISCONNECT
Oct 30 09:03:25 ra-gw01 sslvpnd[2211]: seq=1180412 evt=SESSION_END user=e115072 sid=f596934efeabbf6f49d0 reason=LOGOUT
Oct 30 09:07:04 ra-gw01 sslvpnd[2211]: seq=1180413 evt=AUTH_OK user=e120792 src=198.18.65.197 dev=D-de0c112516
Oct 30 09:07:04 ra-gw01 sslvpnd[2211]: seq=1180414 evt=AUTH_OK user=e107831 src=198.18.50.29 dev=D-309e13471b
Oct 30 09:07:12 ra-gw01 sslvpnd[2211]: seq=1180415 evt=MFA_OK user=e107831 src=198.18.50.29 method=PUSH
Oct 30 09:07:24 ra-gw01 sslvpnd[2211]: seq=1180416 evt=MFA_OK user=e120792 src=198.18.65.197 method=PUSH
Oct 30 09:07:38 ra-gw01 sslvpnd[2211]: seq=1180417 evt=SESSION_START user=e107831 sid=8b4299ceabce9700425e src=198.18.50.29 dev=D-309e13471b tun=10.60.8.193 client="StratConnect/5.8.1 (Windows NT 11.0)"
Oct 30 09:07:44 ra-gw01 sslvpnd[2211]: seq=1180418 evt=SESSION_START user=e120792 sid=3dfee0b9cb5310d39a78 src=198.18.65.197 dev=D-de0c112516 tun=10.60.9.106 client="StratConnect/5.8.1 (Windows NT 11.0)"
Oct 30 09:08:28 ra-gw01 sslvpnd[2211]: seq=1180419 evt=TUNNEL_DOWN user=e113871 sid=028ce707b7bade1f95c7 src=198.18.51.238 tun=10.60.9.44 reason=CLIENT_DISCONNECT
Oct 30 09:09:04 ra-gw01 sslvpnd[2211]: seq=1180420 evt=TUNNEL_DOWN user=e122098 sid=432331113e4a5e8a780c src=198.18.50.79 tun=10.60.8.180 reason=DPD_TIMEOUT
Oct 30 09:09:06 ra-gw01 sslvpnd[2211]: seq=1180421 evt=SESSION_END user=e122098 sid=432331113e4a5e8a780c reason=LOGOUT
Oct 30 09:09:45 ra-gw01 sslvpnd[2211]: seq=1180422 evt=SESSION_RESUME user=e113871 sid=028ce707b7bade1f95c7 src=198.18.64.122 dev=D-d8ef1d52b6 tun=10.60.8.50 client="StratConnect/5.8.1 (Windows NT 11.0)"
Oct 30 09:11:01 ra-gw01 sslvpnd[2211]: seq=1180423 evt=AUTH_OK user=e111238 src=198.18.43.228 dev=D-1ad7d23981
Oct 30 09:11:17 ra-gw01 sslvpnd[2211]: seq=1180424 evt=MFA_OK user=e111238 src=198.18.43.228 method=TOTP
Oct 30 09:11:39 ra-gw01 sslvpnd[2211]: seq=1180425 evt=SESSION_START user=e111238 sid=dac0bd2cd75f94634721 src=198.18.43.228 dev=D-1ad7d23981 tun=10.60.9.123 client="StratConnect/5.8.1 (Windows NT 10.0)"
Oct 30 09:33:29 ra-gw01 sslvpnd[2211]: seq=1180426 evt=AUTH_OK user=e118082 src=198.18.52.253 dev=D-78a8fde08c
Oct 30 09:33:42 ra-gw01 sslvpnd[2211]: seq=1180427 evt=MFA_OK user=e118082 src=198.18.52.253 method=PUSH

… (the rest is in the original file)
```

## wilson\_person\_index\_INC0048213.eml

[Open the file](inputs/wilson_person_index_INC0048213.eml) · email, 1 KB

```
From: Beatriz Wilson <beatriz.wilson@stratfieldstudent.com>
To: Opal Sullivan <opal.sullivan@stratfieldstudent.com>
Cc: Luz Foster <luz.foster@stratfieldstudent.com>
Date: Sat, 14 Nov 2026 15:10:07 -0500
Subject: INC0048213 - person index for FS03

Opal,

The person index for FS03 is in the case folder (fs03_person_index.xlsx). My team ran it this morning against all five restricted shares.

How to read it: the Files sheet has one line for each file. The Persons sheet has one line for each real person, with the files they appear in. We matched on SSN, license number and employee ID, so a person who is in six files is still one line. State is the last address we hold. Where the cell is empty we have no good address.

One file would not index. scan_batch_2026Q3.zip in MedCert is the third-quarter medical examiner certificates, about 1,140 scanned pages. They are all images. The people in it should be drivers we hired or recertified in July through September, but I cannot give you a list without somebody opening them one at a time.

Applicants are in there too. If somebody applied and was never hired we still ran their motor vehicle record, so they appear under MVR and Applications but not in payroll.

There are no student records on FS03.

Please do not send the index outside Legal and your team.

Beatriz Wilson
Manager, Driver Qualification and HR Records
```

## winsec\_events.csv

[Open the file](inputs/winsec_events.csv) · CSV table, 634 KB

| time\_utc | computer | event\_id | account | logon\_id | ip\_address | logon\_type | auth\_package | object\_name | access\_mask | ticket\_enc | detail |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-10-30T04:02:20Z | BPT-FS03 | 4624 | svc\_monitor | 0xc297790 | 10.10.5.30 | 3 | Kerberos |   |   |   |   |
| 2026-10-30T04:06:52Z | BPT-DC01 | 4624 | MSOL\_4c1f09be2d71 | 0xc651473 | 10.10.10.15 | 3 | Kerberos |   |   |   |   |
| 2026-10-30T04:06:53Z | BPT-DC01 | 4662 | MSOL\_4c1f09be2d71 | 0xc651473 |   |   |   | DC=corp,DC=stratfieldstudent,DC=com | 0x100 |   | {1131f6aa-9c07-11d1-f79f-00c04fc2dcd2} |
| 2026-10-30T04:06:53Z | BPT-DC01 | 4662 | MSOL\_4c1f09be2d71 | 0xc651473 |   |   |   | DC=corp,DC=stratfieldstudent,DC=com | 0x100 |   | {1131f6ad-9c07-11d1-f79f-00c04fc2dcd2} |
| 2026-10-30T04:07:03Z | BPT-DC02 | 4624 | svc\_monitor | 0x9cab0fa | 10.10.5.30 | 3 | Kerberos |   |   |   |   |
| 2026-10-30T04:08:18Z | BPT-RDS02 | 4624 | svc\_monitor | 0x5891c27 | 10.10.5.30 | 3 | Kerberos |   |   |   |   |
| 2026-10-30T04:08:45Z | BPT-APP14 | 4624 | svc\_monitor | 0xf965aa5 | 10.10.5.30 | 3 | Kerberos |   |   |   |   |
| 2026-10-30T04:13:02Z | BPT-DC01 | 4624 | svc\_monitor | 0xa27f408 | 10.10.5.30 | 3 | Kerberos |   |   |   |   |
| 2026-10-30T04:15:00Z | BPT-DC01 | 4769 | BPT-APP17\$ |   | 10.10.30.17 |   |   | svc\_fuelmaster |   | 0x17 |   |
| 2026-10-30T04:32:20Z | BPT-FS03 | 4624 | svc\_monitor | 0x45044ff | 10.10.5.30 | 3 | Kerberos |   |   |   |   |
| 2026-10-30T05:02:20Z | BPT-FS03 | 4624 | svc\_monitor | 0x9837d7c | 10.10.5.30 | 3 | Kerberos |   |   |   |   |
| 2026-10-30T05:32:20Z | BPT-FS03 | 4624 | svc\_monitor | 0x65b336a | 10.10.5.30 | 3 | Kerberos |   |   |   |   |
| 2026-10-30T06:02:20Z | BPT-FS03 | 4624 | svc\_monitor | 0x09317ec | 10.10.5.30 | 3 | Kerberos |   |   |   |   |
| 2026-10-30T06:06:53Z | BPT-DC01 | 4624 | MSOL\_4c1f09be2d71 | 0x6b3ea44 | 10.10.10.15 | 3 | Kerberos |   |   |   |   |
| 2026-10-30T06:06:54Z | BPT-DC01 | 4662 | MSOL\_4c1f09be2d71 | 0x6b3ea44 |   |   |   | DC=corp,DC=stratfieldstudent,DC=com | 0x100 |   | {1131f6aa-9c07-11d1-f79f-00c04fc2dcd2} |
| 2026-10-30T06:06:54Z | BPT-DC01 | 4662 | MSOL\_4c1f09be2d71 | 0x6b3ea44 |   |   |   | DC=corp,DC=stratfieldstudent,DC=com | 0x100 |   | {1131f6ad-9c07-11d1-f79f-00c04fc2dcd2} |
| 2026-10-30T06:32:20Z | BPT-FS03 | 4624 | svc\_monitor | 0x03de732 | 10.10.5.30 | 3 | Kerberos |   |   |   |   |
| 2026-10-30T07:02:20Z | BPT-FS03 | 4624 | svc\_monitor | 0x5ec4452 | 10.10.5.30 | 3 | Kerberos |   |   |   |   |
| 2026-10-30T07:32:20Z | BPT-FS03 | 4624 | svc\_monitor | 0xd5c7817 | 10.10.5.30 | 3 | Kerberos |   |   |   |   |
| 2026-10-30T07:37:00Z | BPT-DC01 | 4662 | BPT-DC02\$ | 0x1713991 |   |   |   | DC=corp,DC=stratfieldstudent,DC=com | 0x100 |   | {1131f6aa-9c07-11d1-f79f-00c04fc2dcd2} |
| 2026-10-30T07:37:00Z | BPT-DC01 | 4662 | BPT-DC02\$ | 0x1713991 |   |   |   | DC=corp,DC=stratfieldstudent,DC=com | 0x100 |   | {1131f6ad-9c07-11d1-f79f-00c04fc2dcd2} |
| 2026-10-30T08:00:12Z | BPT-APP14 | 4624 | svc\_routeplan | 0xea19003 | 127.0.0.1 | 5 | Negotiate |   |   |   |   |
| 2026-10-30T08:00:52Z | BPT-SQL04 | 4624 | svc\_routeplan | 0x928e4f5 | 10.10.30.14 | 3 | Kerberos |   |   |   |   |
| 2026-10-30T08:02:20Z | BPT-FS03 | 4624 | svc\_monitor | 0x2ad7673 | 10.10.5.30 | 3 | Kerberos |   |   |   |   |
| 2026-10-30T08:06:53Z | BPT-DC01 | 4624 | MSOL\_4c1f09be2d71 | 0x5091111 | 10.10.10.15 | 3 | Kerberos |   |   |   |   |
| 2026-10-30T08:06:54Z | BPT-DC01 | 4662 | MSOL\_4c1f09be2d71 | 0x5091111 |   |   |   | DC=corp,DC=stratfieldstudent,DC=com | 0x100 |   | {1131f6aa-9c07-11d1-f79f-00c04fc2dcd2} |
| 2026-10-30T08:06:54Z | BPT-DC01 | 4662 | MSOL\_4c1f09be2d71 | 0x5091111 |   |   |   | DC=corp,DC=stratfieldstudent,DC=com | 0x100 |   | {1131f6ad-9c07-11d1-f79f-00c04fc2dcd2} |
| 2026-10-30T08:07:03Z | BPT-DC02 | 4624 | svc\_monitor | 0xb4b456e | 10.10.5.30 | 3 | Kerberos |   |   |   |   |
| 2026-10-30T08:08:18Z | BPT-RDS02 | 4624 | svc\_monitor | 0x62e5145 | 10.10.5.30 | 3 | Kerberos |   |   |   |   |
| 2026-10-30T08:08:45Z | BPT-APP14 | 4624 | svc\_monitor | 0x972063f | 10.10.5.30 | 3 | Kerberos |   |   |   |   |
| 2026-10-30T08:13:02Z | BPT-DC01 | 4624 | svc\_monitor | 0x6f076ad | 10.10.5.30 | 3 | Kerberos |   |   |   |   |
| 2026-10-30T08:15:21Z | BPT-DC01 | 4769 | BPT-APP17\$ |   | 10.10.30.17 |   |   | svc\_fuelmaster |   | 0x17 |   |
| 2026-10-30T08:32:20Z | BPT-FS03 | 4624 | svc\_monitor | 0x986ed54 | 10.10.5.30 | 3 | Kerberos |   |   |   |   |
| 2026-10-30T08:41:00Z | BPT-DC02 | 4662 | BPT-DC01\$ | 0x48331c3 |   |   |   | DC=corp,DC=stratfieldstudent,DC=com | 0x100 |   | {1131f6aa-9c07-11d1-f79f-00c04fc2dcd2} |
| 2026-10-30T08:41:00Z | BPT-DC02 | 4662 | BPT-DC01\$ | 0x48331c3 |   |   |   | DC=corp,DC=stratfieldstudent,DC=com | 0x100 |   | {1131f6ad-9c07-11d1-f79f-00c04fc2dcd2} |
| 2026-10-30T08:59:00Z | BPT-DC01 | 4662 | BPT-DC02\$ | 0x53120d2 |   |   |   | DC=corp,DC=stratfieldstudent,DC=com | 0x100 |   | {1131f6aa-9c07-11d1-f79f-00c04fc2dcd2} |
| 2026-10-30T08:59:00Z | BPT-DC01 | 4662 | BPT-DC02\$ | 0x53120d2 |   |   |   | DC=corp,DC=stratfieldstudent,DC=com | 0x100 |   | {1131f6ad-9c07-11d1-f79f-00c04fc2dcd2} |
| 2026-10-30T09:02:20Z | BPT-FS03 | 4624 | svc\_monitor | 0x8f68bde | 10.10.5.30 | 3 | Kerberos |   |   |   |   |
| 2026-10-30T09:07:54Z | BPT-DC02 | 4769 | svc\_dispatchq |   | 10.20.14.191 |   |   | BPT-FS03\$ |   | 0x12 |   |
| 2026-10-30T09:17:52Z | BPT-DC02 | 4769 | e103781 |   | 10.20.14.244 |   |   | BPT-PRT02\$ |   | 0x12 |   |
| 2026-10-30T09:32:20Z | BPT-FS03 | 4624 | svc\_monitor | 0x208c394 | 10.10.5.30 | 3 | Kerberos |   |   |   |   |
| 2026-10-30T09:35:09Z | BPT-FS03 | 5145 | e104772 | 0x20f48a5 | 10.20.14.25 |   |   | \\\\BPT-FS03\\DriverQual\$\\DrugAlcohol\\DA\_followup\_SAP.xlsx | 0x120089 |   |   |
| 2026-10-30T09:46:40Z | BPT-DC02 | 4769 | svc\_dispatchq |   | 10.20.15.110 |   |   | svc\_timeclock |   | 0x12 |   |
| 2026-10-30T10:02:20Z | BPT-FS03 | 4624 | svc\_monitor | 0x12da83a | 10.10.5.30 | 3 | Kerberos |   |   |   |   |
| 2026-10-30T10:06:54Z | BPT-DC01 | 4624 | MSOL\_4c1f09be2d71 | 0xa03ad94 | 10.10.10.15 | 3 | Kerberos |   |   |   |   |
| 2026-10-30T10:06:55Z | BPT-DC01 | 4662 | MSOL\_4c1f09be2d71 | 0xa03ad94 |   |   |   | DC=corp,DC=stratfieldstudent,DC=com | 0x100 |   | {1131f6aa-9c07-11d1-f79f-00c04fc2dcd2} |
| 2026-10-30T10:06:55Z | BPT-DC01 | 4662 | MSOL\_4c1f09be2d71 | 0xa03ad94 |   |   |   | DC=corp,DC=stratfieldstudent,DC=com | 0x100 |   | {1131f6ad-9c07-11d1-f79f-00c04fc2dcd2} |
| 2026-10-30T10:06:57Z | BPT-DC01 | 4769 | e106392 |   | 10.20.14.103 |   |   | BPT-FS02\$ |   | 0x12 |   |
| 2026-10-30T10:07:40Z | BPT-DC01 | 4769 | e101741 |   | 10.20.14.247 |   |   | svc\_sharepoint |   | 0x12 |   |
| 2026-10-30T10:14:50Z | BPT-RDS03 | 4624 | e106739 | 0x29afc24 | 10.60.8.66 | 10 | Negotiate |   |   |   |   |
| 2026-10-30T10:17:15Z | BPT-DC02 | 4769 | e105827 |   | 10.20.15.242 |   |   | svc\_sql\_hr |   | 0x12 |   |
| 2026-10-30T10:24:41Z | BPT-DC02 | 4769 | e103781 |   | 10.20.14.56 |   |   | BPT-RDS01\$ |   | 0x12 |   |
| 2026-10-30T10:24:45Z | BPT-RDS03 | 4624 | e105497 | 0x46ffe10 | 10.60.9.95 | 10 | Negotiate |   |   |   |   |
| 2026-10-30T10:29:54Z | BPT-FS03 | 5145 | e109217 | 0xb2abee2 | 10.20.14.30 |   |   | \\\\BPT-FS03\\DriverQual\$\\Applications\\App\_packets\_2025.pdf | 0x12019f |   |   |
| 2026-10-30T10:32:20Z | BPT-FS03 | 4624 | svc\_monitor | 0x97aff28 | 10.10.5.30 | 3 | Kerberos |   |   |   |   |
| 2026-10-30T10:38:04Z | BPT-FS03 | 5145 | e113275 | 0xb9f41da | 10.20.14.213 |   |   | \\\\BPT-FS03\\DriverQual\$\\Active\\DQ\_files\_G-L.pdf | 0x120089 |   |   |
| 2026-10-30T10:43:08Z | BPT-DC01 | 4769 | e110242 |   | 10.20.15.204 |   |   | svc\_timeclock |   | 0x12 |   |
| 2026-10-30T10:43:13Z | BPT-FS03 | 5145 | e101665 | 0x58e1afe | 10.20.15.221 |   |   | \\\\BPT-FS03\\HRBenefits\$\\Enrollment\\enrollment\_2025.xlsx | 0x120089 |   |   |
| 2026-10-30T10:48:14Z | BPT-DC02 | 4769 | e120606 |   | 10.20.14.100 |   |   | BPT-FS01\$ |   | 0x12 |   |

… (6,443 more rows in the original file)
