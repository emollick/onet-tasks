# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Portal\_Runbook\_v3.4.docx

[Open the file](inputs/Portal_Runbook_v3.4.docx) · Word document, 108 KB

orders.kawpointvetsupply.com is where veterinary clinics order stock, pull invoices and keep their licenses on file. About 650 clinic accounts are active. Laravel/PHP 8.3 on nginx, two web servers behind two web application firewall (WAF) nodes. This document is for the web team and whoever is on call.

#### 1. How a request gets in

(picture)

DNS hands out waf-1 and waf-2 in turn. The WAF terminates TLS, inspects the request, serves static files and unknown paths itself, and passes known application routes to web-1 or web-2, request by request. Either web server can serve any session. One web server carries a normal weekday on its own; we do this during patching by draining the other at the WAF. The WAF also has a maintenance page switch that takes the whole portal offline, and a route deny list that is checked before anything is passed on.

WAF settings in force (edge.conf, reviewed 9/22):

> client_ip_source header:X-Forwarded-For  
> client_ip_position first  
> forwarded_for append  
> login_limit 5 per 10m, key client_ip  
> admin_allow 74.202.118.30/32, match client_ip  
> inspect_timeout_ms 75  
> on_timeout pass  
> workers 4 \# waf-1  
> workers 2 \# waf-2, from template

#### 2. Logs

| **Log**                            | **Written by**                       | **Clock**                   | **Notes**                                                                                                                                                                                                                                |
|------------------------------------|--------------------------------------|-----------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| web-1_access.log, web-2_access.log | nginx on each web server             | Server's own clock, Central | First field is the WAF node that passed the request. xff is the X-Forwarded-For header as it reached the web server. sid is the session cookie on the request. rid is the request ID, set by the WAF and carried through. rt is seconds. |
| portal_auth.log                    | Application, from the database       | Database clock, UTC         | Sign-ins, MFA, password changes. ip is the client_ip passed down by the WAF. sid is the session issued.                                                                                                                                  |
| waf_events.csv                     | WAF nodes                            | WAF clock, UTC              | Rule matches only. block means it stopped at the WAF; log means it went through. Repeats of the same request pattern are rolled into hits.                                                                                               |
| waf_health.csv                     | WAF nodes                            | WAF clock, UTC              | Counters for each 5 minutes: requests received, inspected, blocked and forwarded.                                                                                                                                                        |
| fim_changes.csv                    | File integrity agent on web-1, web-2 | Server's own clock, Central | Watches /var/www/portal only. change_window is Y when the time falls in an approved window on the change calendar.                                                                                                                       |
| agent_heartbeats.log               | Log server                           | Log server clock, UTC       | One line per agent each half hour. The first time is when the log server received it; agent_time is what the agent reported.                                                                                                             |

When Jorge pulls access logs for review the script leaves out static files, health checks, catalog browsing and search. Sign-in, account, cart, order, invoice, admin and upload requests are all kept.

The log agents ship access logs and file changes to the SIEM. Alerts use the same times and addresses as the log they came from.

On the servers, logs rotate at midnight Central: daily, rotate 7, no archive. The WAF nodes keep the same. The SIEM keeps what it receives for 13 months.

#### 3. Signing in

Clinic users sign in with a user name and password. MFA is optional for clinics and about a third have turned it on. Clinic sessions last 12 hours from last use. Staff use the same sign-in page and must use MFA. Staff sessions last 14 days from last use. Sessions are held in Redis and shared by both web servers.

Staff pages are under /admin and are limited to the office address, 74.202.118.30. Remote staff come in through the office VPN and show the same address. The account list shows clinic name, contact, phone, email and city. An account export is a CSV with contacts, state license and DEA registration numbers, ship-to addresses and 24 months of orders.

#### 4. License uploads

Clinics upload licenses at /account/documents/upload. The file is saved as lic\_\<account\>\_\<random\>.\<original extension\> in /var/www/portal/uploads/licenses on whichever web server took the request, and is viewable by direct link. At 3:00 am each server copies over anything in uploads the other one has and it does not. Nothing is removed by the sync.

#### 5. Orders

Business days are Monday to Friday except New Year's Day, Memorial Day, July 4, Labor Day, Thanksgiving and Christmas. An order confirmed before 3:00 pm goes out that business day; after that, the next one. General stock leaves on the 6:15 pm carrier. Controlled items are picked in the cage from 4:00 pm and leave on the 5:30 pm courier. Ingrid Jordan runs the cage and controlled substance compliance and can stop any order there up to the moment it is handed to the courier. After that it is the courier's.

For controlled items the ship-to must match the registered address on file, and the portal refuses the order (409) if it does not. Account Services can override this from /admin. Schedule II items are not sold through the portal.

#### 6. Configuration and keys

Both web servers run PHP as www-data. Settings live in /var/www/portal/.env on each: database login, Redis password, APP_KEY, courier API key, card gateway key, and the mail relay login. All of these can be reissued; the card gateway needs about an hour's notice to their support line.

#### 7. If the portal is down

Customer service takes orders by phone from 7:00 am to 6:00 pm. On March 3 we were offline from 9:20 am to 2:05 pm and they handled it with two people borrowed from credit. Web servers are VMs and can be snapshotted with memory while running. A clean web server can be built from the release image in about 90 minutes.

#### 8. People

| **Who**           | **What**                                 |
|-------------------|------------------------------------------|
| Justin Okafor     | Director, Web & Digital                  |
| Jessica Mejia     | Senior web developer                     |
| Elizabeth Tidwell | Releases                                 |
| Jorge Jensen      | Infrastructure, WAF, log server          |
| Abebe Lawrence    | Help desk, weekend on-call               |
| Terry Salazar     | Account Services lead                    |
| Ingrid Jordan     | Cage and controlled substance compliance |
| Folake Adams      | Information Security Manager             |

## SEC-07\_Security\_Notification\_Standard.pdf

[Open the file](inputs/SEC-07_Security_Notification_Standard.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
SEC-07 Rev 5. Internal use only
Page 1
SEC-07 Security Notification Standard
Kaw Point Veterinary Supply Co.   Revision 5, effective 1 July 2026   Owner: Folake Adams, Information
Security Manager
1. Purpose
Anyone who runs a company system and sees signs of a security problem tells Information Security in
writing. This standard says how serious to call it, what to put in the notice, and how to close out alerts.
2. Severity
Level
Use when
Notice due
Sev 1
Someone without permission has been confirmed inside a server or a staff
account; or has placed, changed or redirected an order for a controlled item; or
has taken records for more than one customer.
Within 1 hour of
confirming
Sev 2
Someone without permission has been confirmed inside one or more customer
accounts, with no Sev 1 condition; or a security control was not working while an
attack was under way.
Same business day
Sev 3
An attack was attempted and stopped, with reason to expect more; or a security
control is not working and no attack is known.
Next business day
Sev 4
Routine events worth a record.
Weekly summary
Where more than one level fits, use the highest. One notice covers one incident, however many alerts or
systems it involves.
3. What the notice must say
No more than two pages, in Word. Supporting detail goes in a separate workbook.
Item
Content
Severity and status
Level, and whether the activity is over, contained or still going on
What happened
Plain account, in order, Central time
Systems and accounts
Servers, customer accounts and staff accounts affected, and how each is affected
Where it came from
Source addresses, and how you know
What was taken or changed
Records, orders, settings
What you need from Security
Each action or decision, who would carry it out, and by what time
What has been done so far
Including nothing, if nothing
How sure you are
What is confirmed, what is likely, what cannot be told from the evidence
4. Who acts
Information Security directs the response to any Sev 1 or Sev 2. The team that raised the notice does not
change, restart, clean or restore the affected systems, and does not contact the people whose accounts are
involved, until Security says so. The notice goes to the Information Security Manager alone, who decides
who else is told. The notice should name anyone outside IT whose action is needed.

--- page 2 of 2 ---
SEC-07 Rev 5. Internal use only
Page 2
5. Closing out alerts
Every alert gets one disposition and a reason short enough to read in a list. An alert closed earlier may be
given a different disposition on review; say so in the reason.
Disposition
Meaning
INCIDENT
Part of the incident being reported, or of another one. Give the incident it belongs to.
AUTHORIZED TEST
Activity by an approved tester.
FALSE ALARM
Normal use or routine internet background traffic. No action, or a rule to tune.
FAULT
A system, integration or control that is not working as it should. Name the fix.
6. Records
Keep original logs and files unaltered. Copies used for review are working copies. Questions:
folake.adams@kawpointvetsupply.com.
```

## SSP-2611\_Test\_Authorization.pdf

[Open the file](inputs/SSP-2611_Test_Authorization.pdf) · PDF, 3 KB

```
SSP-2611 Authorization
Page 1
Stateline Security Partners, LLC
1900 block of Main Street, Kansas City, Missouri 64108    September 24, 2026
Justin Okafor
Director, Web & Digital
Kaw Point Veterinary Supply Co.
Engagement SSP-2611: external application test of orders.kawpointvetsupply.com
Justin,
This letter sets out what we agreed on the call of September 22. Your signature below authorizes the testing
described here and nothing else.
Item
Agreed
Target
orders.kawpointvetsupply.com, port 443 only
First window
Saturday, October 10, 2026, 10:00 pm to Sunday, October 11, 2:00 am Central.
Automated scan, signed out and signed in.
Second window
Monday, October 12, 2026, 10:00 pm to Tuesday, October 13, 2:00 am Central. Same
scan repeated against release 2026.10.2, then manual follow-up.
Our addresses
64.79.144.18 and 64.79.144.19
How to recognize us
Every request carries the agent string SSP-Assess/5.1 (engagement SSP-2611)
Accounts
sspt01 and sspt02, created by you for this work. We will not sign in as a real customer or
member of staff.
Request rate
Not more than 40 requests a second, all sources together, sustained
Out of bounds
Uploading files that could run on your servers; leaving anything behind; denial of service;
changing orders or customer records; contact with staff or clinics
Working arrangements
If you want a window moved or stopped, write to me or call the number on our agreement. Requests
received before 8:00 pm on the day are certain to be acted on before we start. During a window we check
messages every 30 minutes.
If we find something that looks like a serious hole we will tell you that night. If nothing that bad turns up, you
will hear from us with the draft report, due October 23.
We keep our own record of every request for 90 days and will match it against your logs on request.
Alexander Santos
Principal, Stateline Security Partners, LLC
a.santos@statelinesecuritypartners.com
Authorized for Kaw Point Veterinary Supply Co.:   Justin Okafor    September 25, 2026
```

## agent\_heartbeats.log

[Open the file](inputs/agent_heartbeats.log) · log, 210 KB

```
2026-10-05T05:00:12Z agent=waf-1 ver=4.9.2 status=active agent_time=2026-10-05T05:00:11Z queue_pct=5 last_event_sent=2026-10-05T04:59:40Z dropped_total=0
2026-10-05T05:00:08Z agent=waf-2 ver=4.9.2 status=active agent_time=2026-10-05T05:00:07Z queue_pct=1 last_event_sent=2026-10-05T05:00:00Z dropped_total=0
2026-10-05T05:00:10Z agent=web-1 ver=4.9.2 status=active agent_time=2026-10-05T05:00:09Z queue_pct=2 last_event_sent=2026-10-05T04:59:57Z dropped_total=0
2026-10-05T05:00:13Z agent=web-2 ver=4.9.2 status=active agent_time=2026-10-05T05:00:13Z queue_pct=4 last_event_sent=2026-10-05T04:59:58Z dropped_total=0
2026-10-05T05:30:13Z agent=waf-1 ver=4.9.2 status=active agent_time=2026-10-05T05:30:13Z queue_pct=7 last_event_sent=2026-10-05T05:29:40Z dropped_total=0
2026-10-05T05:30:08Z agent=waf-2 ver=4.9.2 status=active agent_time=2026-10-05T05:30:07Z queue_pct=6 last_event_sent=2026-10-05T05:29:45Z dropped_total=0
2026-10-05T05:30:12Z agent=web-1 ver=4.9.2 status=active agent_time=2026-10-05T05:30:11Z queue_pct=1 last_event_sent=2026-10-05T05:30:09Z dropped_total=0
2026-10-05T05:30:12Z agent=web-2 ver=4.9.2 status=active agent_time=2026-10-05T05:30:12Z queue_pct=6 last_event_sent=2026-10-05T05:29:39Z dropped_total=0
2026-10-05T06:00:12Z agent=waf-1 ver=4.9.2 status=active agent_time=2026-10-05T06:00:11Z queue_pct=7 last_event_sent=2026-10-05T06:00:01Z dropped_total=0
2026-10-05T06:00:10Z agent=waf-2 ver=4.9.2 status=active agent_time=2026-10-05T06:00:10Z queue_pct=5 last_event_sent=2026-10-05T06:00:07Z dropped_total=0
2026-10-05T06:00:13Z agent=web-1 ver=4.9.2 status=active agent_time=2026-10-05T06:00:13Z queue_pct=1 last_event_sent=2026-10-05T05:59:32Z dropped_total=0
2026-10-05T06:00:09Z agent=web-2 ver=4.9.2 status=active agent_time=2026-10-05T06:00:09Z queue_pct=3 last_event_sent=2026-10-05T06:00:04Z dropped_total=0
2026-10-05T06:30:08Z agent=waf-1 ver=4.9.2 status=active agent_time=2026-10-05T06:30:08Z queue_pct=5 last_event_sent=2026-10-05T06:29:18Z dropped_total=0
2026-10-05T06:30:11Z agent=waf-2 ver=4.9.2 status=active agent_time=2026-10-05T06:30:11Z queue_pct=6 last_event_sent=2026-10-05T06:29:36Z dropped_total=0
2026-10-05T06:30:12Z agent=web-1 ver=4.9.2 status=active agent_time=2026-10-05T06:30:12Z queue_pct=2 last_event_sent=2026-10-05T06:29:52Z dropped_total=0
2026-10-05T06:30:08Z agent=web-2 ver=4.9.2 status=active agent_time=2026-10-05T06:30:08Z queue_pct=4 last_event_sent=2026-10-05T06:29:20Z dropped_total=0
2026-10-05T07:00:11Z agent=waf-1 ver=4.9.2 status=active agent_time=2026-10-05T07:00:11Z queue_pct=7 last_event_sent=2026-10-05T06:59:23Z dropped_total=0
2026-10-05T07:00:12Z agent=waf-2 ver=4.9.2 status=active agent_time=2026-10-05T07:00:12Z queue_pct=4 last_event_sent=2026-10-05T07:00:06Z dropped_total=0
2026-10-05T07:00:11Z agent=web-1 ver=4.9.2 status=active agent_time=2026-10-05T07:00:11Z queue_pct=4 last_event_sent=2026-10-05T06:59:50Z dropped_total=0
2026-10-05T07:00:10Z agent=web-2 ver=4.9.2 status=active agent_time=2026-10-05T07:00:09Z queue_pct=1 last_event_sent=2026-10-05T06:59:48Z dropped_total=0
2026-10-05T07:30:09Z agent=waf-1 ver=4.9.2 status=active agent_time=2026-10-05T07:30:08Z queue_pct=5 last_event_sent=2026-10-05T07:29:39Z dropped_total=0
2026-10-05T07:30:09Z agent=waf-2 ver=4.9.2 status=active agent_time=2026-10-05T07:30:09Z queue_pct=6 last_event_sent=2026-10-05T07:29:44Z dropped_total=0
2026-10-05T07:30:08Z agent=web-1 ver=4.9.2 status=active agent_time=2026-10-05T07:30:08Z queue_pct=1 last_event_sent=2026-10-05T07:29:42Z dropped_total=0
2026-10-05T07:30:13Z agent=web-2 ver=4.9.2 status=active agent_time=2026-10-05T07:30:12Z queue_pct=5 last_event_sent=2026-10-05T07:30:00Z dropped_total=0
2026-10-05T08:00:12Z agent=waf-1 ver=4.9.2 status=active agent_time=2026-10-05T08:00:12Z queue_pct=3 last_event_sent=2026-10-05T08:00:11Z dropped_total=0
2026-10-05T08:00:11Z agent=waf-2 ver=4.9.2 status=active agent_time=2026-10-05T08:00:11Z queue_pct=3 last_event_sent=2026-10-05T07:59:30Z dropped_total=0
2026-10-05T08:00:09Z agent=web-1 ver=4.9.2 status=active agent_time=2026-10-05T08:00:09Z queue_pct=7 last_event_sent=2026-10-05T07:59:19Z dropped_total=0
2026-10-05T08:00:11Z agent=web-2 ver=4.9.2 status=active agent_time=2026-10-05T08:00:10Z queue_pct=2 last_event_sent=2026-10-05T08:00:07Z dropped_total=0
2026-10-05T08:30:11Z agent=waf-1 ver=4.9.2 status=active agent_time=2026-10-05T08:30:10Z queue_pct=7 last_event_sent=2026-10-05T08:29:23Z dropped_total=0
2026-10-05T08:30:12Z agent=waf-2 ver=4.9.2 status=active agent_time=2026-10-05T08:30:11Z queue_pct=7 last_event_sent=2026-10-05T08:29:48Z dropped_total=0
2026-10-05T08:30:12Z agent=web-1 ver=4.9.2 status=active agent_time=2026-10-05T08:30:12Z queue_pct=5 last_event_sent=2026-10-05T08:29:42Z dropped_total=0
2026-10-05T08:30:09Z agent=web-2 ver=4.9.2 status=active agent_time=2026-10-05T08:30:08Z queue_pct=2 last_event_sent=2026-10-05T08:29:20Z dropped_total=0
2026-10-05T09:00:10Z agent=waf-1 ver=4.9.2 status=active agent_time=2026-10-05T09:00:10Z queue_pct=2 last_event_sent=2026-10-05T08:59:26Z dropped_total=0
2026-10-05T09:00:08Z agent=waf-2 ver=4.9.2 status=active agent_time=2026-10-05T09:00:07Z queue_pct=6 last_event_sent=2026-10-05T09:00:02Z dropped_total=0
2026-10-05T09:00:12Z agent=web-1 ver=4.9.2 status=active agent_time=2026-10-05T09:00:11Z queue_pct=2 last_event_sent=2026-10-05T08:59:35Z dropped_total=0
2026-10-05T09:00:12Z agent=web-2 ver=4.9.2 status=active agent_time=2026-10-05T09:00:11Z queue_pct=3 last_event_sent=2026-10-05T08:59:48Z dropped_total=0
2026-10-05T09:30:13Z agent=waf-1 ver=4.9.2 status=active agent_time=2026-10-05T09:30:13Z queue_pct=6 last_event_sent=2026-10-05T09:29:29Z dropped_total=0
2026-10-05T09:30:10Z agent=waf-2 ver=4.9.2 status=active agent_time=2026-10-05T09:30:10Z queue_pct=4 last_event_sent=2026-10-05T09:29:31Z dropped_total=0
2026-10-05T09:30:13Z agent=web-1 ver=4.9.2 status=active agent_time=2026-10-05T09:30:12Z queue_pct=5 last_event_sent=2026-10-05T09:29:49Z dropped_total=0
2026-10-05T09:30:10Z agent=web-2 ver=4.9.2 status=active agent_time=2026-10-05T09:30:10Z queue_pct=6 last_event_sent=2026-10-05T09:29:59Z dropped_total=0
2026-10-05T10:00:12Z agent=waf-1 ver=4.9.2 status=active agent_time=2026-10-05T10:00:12Z queue_pct=7 last_event_sent=2026-10-05T10:00:02Z dropped_total=0
2026-10-05T10:00:12Z agent=waf-2 ver=4.9.2 status=active agent_time=2026-10-05T10:00:12Z queue_pct=7 last_event_sent=2026-10-05T09:59:22Z dropped_total=0
2026-10-05T10:00:13Z agent=web-1 ver=4.9.2 status=active agent_time=2026-10-05T10:00:13Z queue_pct=6 last_event_sent=2026-10-05T09:59:57Z dropped_total=0
2026-10-05T10:00:12Z agent=web-2 ver=4.9.2 status=active agent_time=2026-10-05T10:00:12Z queue_pct=2 last_event_sent=2026-10-05T09:59:57Z dropped_total=0
2026-10-05T10:30:09Z agent=waf-1 ver=4.9.2 status=active agent_time=2026-10-05T10:30:09Z queue_pct=5 last_event_sent=2026-10-05T10:29:28Z dropped_total=0
2026-10-05T10:30:08Z agent=waf-2 ver=4.9.2 status=active agent_time=2026-10-05T10:30:08Z queue_pct=6 last_event_sent=2026-10-05T10:29:54Z dropped_total=0
2026-10-05T10:30:11Z agent=web-1 ver=4.9.2 status=active agent_time=2026-10-05T10:30:11Z queue_pct=5 last_event_sent=2026-10-05T10:29:50Z dropped_total=0
2026-10-05T10:30:12Z agent=web-2 ver=4.9.2 status=active agent_time=2026-10-05T10:30:11Z queue_pct=3 last_event_sent=2026-10-05T10:29:40Z dropped_total=0
2026-10-05T11:00:11Z agent=waf-1 ver=4.9.2 status=active agent_time=2026-10-05T11:00:11Z queue_pct=3 last_event_sent=2026-10-05T10:59:57Z dropped_total=0
2026-10-05T11:00:08Z agent=waf-2 ver=4.9.2 status=active agent_time=2026-10-05T11:00:08Z queue_pct=1 last_event_sent=2026-10-05T10:59:47Z dropped_total=0
2026-10-05T11:00:11Z agent=web-1 ver=4.9.2 status=active agent_time=2026-10-05T11:00:11Z queue_pct=2 last_event_sent=2026-10-05T10:59:52Z dropped_total=0
2026-10-05T11:00:10Z agent=web-2 ver=4.9.2 status=active agent_time=2026-10-05T11:00:10Z queue_pct=1 last_event_sent=2026-10-05T10:59:28Z dropped_total=0
2026-10-05T11:30:12Z agent=waf-1 ver=4.9.2 status=active agent_time=2026-10-05T11:30:12Z queue_pct=1 last_event_sent=2026-10-05T11:30:11Z dropped_total=0
2026-10-05T11:30:12Z agent=waf-2 ver=4.9.2 status=active agent_time=2026-10-05T11:30:12Z queue_pct=5 last_event_sent=2026-10-05T11:30:04Z dropped_total=0
2026-10-05T11:30:09Z agent=web-1 ver=4.9.2 status=active agent_time=2026-10-05T11:30:08Z queue_pct=3 last_event_sent=2026-10-05T11:29:24Z dropped_total=0
2026-10-05T11:30:12Z agent=web-2 ver=4.9.2 status=active agent_time=2026-10-05T11:30:11Z queue_pct=1 last_event_sent=2026-10-05T11:30:02Z dropped_total=0
2026-10-05T12:00:11Z agent=waf-1 ver=4.9.2 status=active agent_time=2026-10-05T12:00:10Z queue_pct=6 last_event_sent=2026-10-05T11:59:37Z dropped_total=0
2026-10-05T12:00:11Z agent=waf-2 ver=4.9.2 status=active agent_time=2026-10-05T12:00:11Z queue_pct=2 last_event_sent=2026-10-05T11:59:23Z dropped_total=0
2026-10-05T12:00:09Z agent=web-1 ver=4.9.2 status=active agent_time=2026-10-05T12:00:09Z queue_pct=4 last_event_sent=2026-10-05T11:59:22Z dropped_total=0
2026-10-05T12:00:08Z agent=web-2 ver=4.9.2 status=active agent_time=2026-10-05T12:00:08Z queue_pct=1 last_event_sent=2026-10-05T11:59:54Z dropped_total=0
2026-10-05T12:30:08Z agent=waf-1 ver=4.9.2 status=active agent_time=2026-10-05T12:30:08Z queue_pct=1 last_event_sent=2026-10-05T12:29:46Z dropped_total=0
2026-10-05T12:30:12Z agent=waf-2 ver=4.9.2 status=active agent_time=2026-10-05T12:30:12Z queue_pct=1 last_event_sent=2026-10-05T12:30:05Z dropped_total=0
2026-10-05T12:30:10Z agent=web-1 ver=4.9.2 status=active agent_time=2026-10-05T12:30:10Z queue_pct=4 last_event_sent=2026-10-05T12:29:35Z dropped_total=0
2026-10-05T12:30:13Z agent=web-2 ver=4.9.2 status=active agent_time=2026-10-05T12:30:13Z queue_pct=1 last_event_sent=2026-10-05T12:29:46Z dropped_total=0
2026-10-05T13:00:10Z agent=waf-1 ver=4.9.2 status=active agent_time=2026-10-05T13:00:10Z queue_pct=5 last_event_sent=2026-10-05T12:59:42Z dropped_total=0
2026-10-05T13:00:12Z agent=waf-2 ver=4.9.2 status=active agent_time=2026-10-05T13:00:11Z queue_pct=2 last_event_sent=2026-10-05T12:59:40Z dropped_total=0
2026-10-05T13:00:12Z agent=web-1 ver=4.9.2 status=active agent_time=2026-10-05T13:00:12Z queue_pct=7 last_event_sent=2026-10-05T12:59:28Z dropped_total=0
2026-10-05T13:00:11Z agent=web-2 ver=4.9.2 status=active agent_time=2026-10-05T13:00:11Z queue_pct=7 last_event_sent=2026-10-05T12:59:58Z dropped_total=0
2026-10-05T13:30:12Z agent=waf-1 ver=4.9.2 status=active agent_time=2026-10-05T13:30:12Z queue_pct=7 last_event_sent=2026-10-05T13:30:06Z dropped_total=0
2026-10-05T13:30:12Z agent=waf-2 ver=4.9.2 status=active agent_time=2026-10-05T13:30:12Z queue_pct=6 last_event_sent=2026-10-05T13:29:46Z dropped_total=0
2026-10-05T13:30:11Z agent=web-1 ver=4.9.2 status=active agent_time=2026-10-05T13:30:11Z queue_pct=4 last_event_sent=2026-10-05T13:29:23Z dropped_total=0
2026-10-05T13:30:08Z agent=web-2 ver=4.9.2 status=active agent_time=2026-10-05T13:30:08Z queue_pct=6 last_event_sent=2026-10-05T13:29:41Z dropped_total=0
2026-10-05T14:00:08Z agent=waf-1 ver=4.9.2 status=active agent_time=2026-10-05T14:00:08Z queue_pct=4 last_event_sent=2026-10-05T13:59:23Z dropped_total=0
2026-10-05T14:00:09Z agent=waf-2 ver=4.9.2 status=active agent_time=2026-10-05T14:00:09Z queue_pct=6 last_event_sent=2026-10-05T13:59:54Z dropped_total=0
2026-10-05T14:00:13Z agent=web-1 ver=4.9.2 status=active agent_time=2026-10-05T14:00:13Z queue_pct=6 last_event_sent=2026-10-05T13:59:37Z dropped_total=0
2026-10-05T14:00:12Z agent=web-2 ver=4.9.2 status=active agent_time=2026-10-05T14:00:11Z queue_pct=3 last_event_sent=2026-10-05T13:59:25Z dropped_total=0
2026-10-05T14:30:10Z agent=waf-1 ver=4.9.2 status=active agent_time=2026-10-05T14:30:10Z queue_pct=1 last_event_sent=2026-10-05T14:29:59Z dropped_total=0

… (the rest is in the original file)
```

## deploy\_history.txt

[Open the file](inputs/deploy_history.txt) · text, 3 KB

```
PORTAL CHANGE AND DEPLOY HISTORY            exported 2026-10-12 06:41 CT by jjensen
All times Central, from the build server. Newest last.
================================================================================

2026-09-15  WEB-2254  release 2026.9.2      E. Tidwell     approved J. Okafor
  window 20:25-20:50   start 20:30:02   web-1 done 20:32:40   web-2 done 20:38:05   OK
  invoice PDF footer, freight zone table

2026-09-22  INF-0871  waf-2 rebuilt         J. Jensen      approved J. Okafor
  window 05:00-07:00   start 05:04      done 06:31
  disk fault. New VM from the standard template, rules and edge.conf copied from waf-1.
  smoke test passed, back in DNS 06:35.

2026-09-29  WEB-2270  release 2026.9.3      E. Tidwell     approved J. Okafor
  window 20:25-20:50   start 20:30:04   web-1 done 20:33:11   web-2 done 20:38:49   OK
  license expiry reminder on account page

2026-10-06  WEB-2283  release 2026.10.1     E. Tidwell     approved J. Okafor
  window 20:25-20:50   start 20:30:03   web-1 done 20:32:11   web-2 done 20:37:38   OK
  manifest (4 files)
      app/Services/FreightQuote.php
      app/Http/Controllers/CartController.php
      resources/views/cart/summary.blade.php
      public/assets/js/cart.7c1e.js

2026-10-08  INF-0889  web-2 moved to host kc-esx4    J. Jensen      approved J. Okafor
  window 02:00-02:30   suspended 02:05   resumed 02:14   OK
  no file changes

2026-10-09  WEB-2291  robots.txt            E. Tidwell     approved J. Okafor
  no window needed     10:15            web-1 only (web-2 already had it)
  drop the old /catalogue line

2026-10-10  WEB-2279  release 2026.10.2     E. Tidwell     approved J. Okafor
  window 22:50-23:15   start 23:00:04   web-1 done 23:03:35   web-2 done 23:09:20   OK
  lot expiry on orders, cage hold reasons, courier API v2
  manifest (17 files)
      app/Http/Controllers/OrderController.php
      app/Http/Controllers/StatementController.php
      app/Http/Controllers/Admin/AccountController.php
      app/Services/CageHold.php
      app/Services/CourierClient.php
      config/courier.php
      config/queue.php
      database/migrations/2026_10_08_add_lot_expiry.php
      resources/views/orders/show.blade.php
      resources/views/orders/confirm.blade.php
      resources/views/account/statements.blade.php
      resources/views/admin/accounts/show.blade.php
      public/assets/js/orders.91ad.js
      public/assets/js/admin.4be0.js
      public/assets/css/portal.2f7d.css
      composer.lock
      RELEASE

SCHEDULED
2026-10-12  SSP-2611  penetration test, second window 22:00-02:00    J. Okafor / SSP
2026-10-20  WEB-2296  release 2026.10.3     E. Tidwell     window 20:25-20:50
```

## fim\_changes.csv

[Open the file](inputs/fim_changes.csv) · CSV table, 28 KB

| host | host\_time\_ct | change | path | owner | size\_bytes | sha256\_16 | change\_window |
|---|---|---|---|---|---|---|---|
| web-1 | 2026-10-05 08:21:58 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20539\_790563.pdf | www-data | 800452 | f1db2d6daf12c33e | N |
| web-2 | 2026-10-05 08:31:06 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20111\_4cce67.pdf | www-data | 427810 | b85c60a4bf6bb8ae | N |
| web-1 | 2026-10-05 08:33:28 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20263\_f34033.pdf | www-data | 648472 | a3bbee6ffbeb78be | N |
| web-2 | 2026-10-05 10:27:46 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20213\_013cda.pdf | www-data | 242924 | 66a3cd781d57693f | N |
| web-2 | 2026-10-05 10:38:10 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20198\_15fc31.pdf | www-data | 233862 | 12e04f2757a38d19 | N |
| web-1 | 2026-10-05 10:49:48 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20642\_1df7a4.pdf | www-data | 254699 | df0f78d18a84ad00 | N |
| web-2 | 2026-10-05 13:46:18 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20331\_57873e.pdf | www-data | 894718 | 4e15e9fbd80368fe | N |
| web-1 | 2026-10-05 14:29:07 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20190\_fee3e1.pdf | www-data | 736757 | 859c2347c29bec95 | N |
| web-1 | 2026-10-05 14:30:00 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20727\_f3a945.pdf | www-data | 533832 | e3e9e0fbfca0dba9 | N |
| web-1 | 2026-10-05 15:39:34 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20278\_ed5b83.pdf | www-data | 321215 | 5250c4666f2989fe | N |
| web-2 | 2026-10-05 15:45:59 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20568\_441838.pdf | www-data | 382203 | d62036e9d471e850 | N |
| web-2 | 2026-10-05 15:52:07 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20188\_1c1a4c.pdf | www-data | 435711 | 4a151c36dd3c3c5e | N |
| web-2 | 2026-10-06 03:00:06 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20539\_790563.pdf | www-data | 800452 | f1db2d6daf12c33e | N |
| web-1 | 2026-10-06 03:00:07 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20111\_4cce67.pdf | www-data | 427810 | b85c60a4bf6bb8ae | N |
| web-1 | 2026-10-06 03:00:09 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20213\_013cda.pdf | www-data | 242924 | 66a3cd781d57693f | N |
| web-2 | 2026-10-06 03:00:09 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20263\_f34033.pdf | www-data | 648472 | a3bbee6ffbeb78be | N |
| web-1 | 2026-10-06 03:00:11 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20198\_15fc31.pdf | www-data | 233862 | 12e04f2757a38d19 | N |
| web-1 | 2026-10-06 03:00:13 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20331\_57873e.pdf | www-data | 894718 | 4e15e9fbd80368fe | N |
| web-2 | 2026-10-06 03:00:13 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20642\_1df7a4.pdf | www-data | 254699 | df0f78d18a84ad00 | N |
| web-2 | 2026-10-06 03:00:14 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20190\_fee3e1.pdf | www-data | 736757 | 859c2347c29bec95 | N |
| web-2 | 2026-10-06 03:00:14 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20727\_f3a945.pdf | www-data | 533832 | e3e9e0fbfca0dba9 | N |
| web-2 | 2026-10-06 03:00:15 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20278\_ed5b83.pdf | www-data | 321215 | 5250c4666f2989fe | N |
| web-1 | 2026-10-06 03:00:16 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20568\_441838.pdf | www-data | 382203 | d62036e9d471e850 | N |
| web-1 | 2026-10-06 03:00:17 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20188\_1c1a4c.pdf | www-data | 435711 | 4a151c36dd3c3c5e | N |
| web-2 | 2026-10-06 09:32:38 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20374\_34a40b.pdf | www-data | 551741 | ed052cb6788a61fe | N |
| web-1 | 2026-10-06 09:41:36 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20173\_5dd165.pdf | www-data | 886708 | 1484cc68f4800abb | N |
| web-2 | 2026-10-06 11:14:41 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20650\_aeb93f.pdf | www-data | 156821 | 7af0ee1ada39d428 | N |
| web-2 | 2026-10-06 11:27:20 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20455\_3f259c.pdf | www-data | 870177 | 3bc36cae4f488875 | N |
| web-2 | 2026-10-06 11:53:01 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20325\_4a7324.pdf | www-data | 226408 | 01480ae76044dabf | N |
| web-2 | 2026-10-06 11:55:44 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20325\_7c5c16.pdf | www-data | 613899 | 5b5ae13cc6b6e9e7 | N |
| web-1 | 2026-10-06 12:01:29 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20333\_45010d.pdf | www-data | 783519 | 7e9d896db4c4a75b | N |
| web-2 | 2026-10-06 12:37:57 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20397\_ff407e.pdf | www-data | 764919 | 45b3db7023955b57 | N |
| web-1 | 2026-10-06 13:09:41 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20194\_8466fb.pdf | www-data | 169643 | ff2343719b6a47e1 | N |
| web-1 | 2026-10-06 14:14:02 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20315\_1afa81.pdf | www-data | 663877 | 19a9640977248bce | N |
| web-1 | 2026-10-06 14:33:42 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20384\_608260.pdf | www-data | 103717 | 92489718171f29dd | N |
| web-1 | 2026-10-06 15:13:18 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20200\_a5a40c.pdf | www-data | 573035 | 7175cdadb5a0f307 | N |
| web-2 | 2026-10-06 16:42:51 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20398\_39e8fe.pdf | www-data | 885878 | 02c5b5f27fcae286 | N |
| web-2 | 2026-10-06 16:52:16 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20580\_53612f.pdf | www-data | 286641 | 5aa4a8693555aee1 | N |
| web-2 | 2026-10-06 16:55:06 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20378\_ef4bfe.pdf | www-data | 542306 | 5bfdd4fb39c11373 | N |
| web-1 | 2026-10-06 20:31:13 | modified | /var/www/portal/app/Services/FreightQuote.php | deploy | 2914 | 3ebed296a63bf66e | Y |
| web-1 | 2026-10-06 20:31:23 | modified | /var/www/portal/app/Http/Controllers/CartController.php | deploy | 26845 | a837f5b136c32dc9 | Y |
| web-1 | 2026-10-06 20:31:32 | modified | /var/www/portal/resources/views/cart/summary.blade.php | deploy | 14256 | 86a33bda13b3035c | Y |
| web-1 | 2026-10-06 20:31:42 | created | /var/www/portal/public/assets/js/cart.7c1e.js | deploy | 31970 | 5a7619921db97dd5 | Y |
| web-2 | 2026-10-06 20:36:43 | modified | /var/www/portal/app/Services/FreightQuote.php | deploy | 2914 | 3ebed296a63bf66e | Y |
| web-2 | 2026-10-06 20:36:50 | modified | /var/www/portal/app/Http/Controllers/CartController.php | deploy | 26845 | a837f5b136c32dc9 | Y |
| web-2 | 2026-10-06 20:37:01 | modified | /var/www/portal/resources/views/cart/summary.blade.php | deploy | 14256 | 86a33bda13b3035c | Y |
| web-2 | 2026-10-06 20:37:15 | created | /var/www/portal/public/assets/js/cart.7c1e.js | deploy | 31970 | 5a7619921db97dd5 | Y |
| web-1 | 2026-10-07 03:00:06 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20374\_34a40b.pdf | www-data | 551741 | ed052cb6788a61fe | N |
| web-1 | 2026-10-07 03:00:07 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20650\_aeb93f.pdf | www-data | 156821 | 7af0ee1ada39d428 | N |
| web-2 | 2026-10-07 03:00:07 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20173\_5dd165.pdf | www-data | 886708 | 1484cc68f4800abb | N |
| web-1 | 2026-10-07 03:00:08 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20455\_3f259c.pdf | www-data | 870177 | 3bc36cae4f488875 | N |
| web-1 | 2026-10-07 03:00:09 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20325\_4a7324.pdf | www-data | 226408 | 01480ae76044dabf | N |
| web-1 | 2026-10-07 03:00:09 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20325\_7c5c16.pdf | www-data | 613899 | 5b5ae13cc6b6e9e7 | N |
| web-2 | 2026-10-07 03:00:10 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20333\_45010d.pdf | www-data | 783519 | 7e9d896db4c4a75b | N |
| web-1 | 2026-10-07 03:00:12 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20397\_ff407e.pdf | www-data | 764919 | 45b3db7023955b57 | N |
| web-2 | 2026-10-07 03:00:14 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20194\_8466fb.pdf | www-data | 169643 | ff2343719b6a47e1 | N |
| web-2 | 2026-10-07 03:00:16 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20315\_1afa81.pdf | www-data | 663877 | 19a9640977248bce | N |
| web-2 | 2026-10-07 03:00:18 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20384\_608260.pdf | www-data | 103717 | 92489718171f29dd | N |
| web-1 | 2026-10-07 03:00:20 | created | /var/www/portal/uploads/licenses/2026/10/lic\_20398\_39e8fe.pdf | www-data | 885878 | 02c5b5f27fcae286 | N |

… (166 more rows in the original file)

## portal\_auth.log

[Open the file](inputs/portal_auth.log) · log, 496 KB

```
2026-10-05T10:36:00Z event=login user="clayfork.orders" acct=20507 result=success mfa=none ip=71.147.18.72 sid=b39b4dc062c8d9eac6765df54fc1b628 rid=5010fdbc4fd8
2026-10-05T11:16:08Z event=login user="heronvalley.front" acct=20745 result=success mfa=none ip=75.139.84.33 sid=ac3169195c0b4cc336d31e9a10a93e81 rid=2f97e23a36c5
2026-10-05T11:37:23Z event=login user="sycamorecreek.mgr" acct=20284 result=success mfa=none ip=99.140.172.90 sid=6f3f868137fb21e38c01845e0fcb6c5d rid=6d42d1f22a1a
2026-10-05T11:45:14Z event=login user="hawkfork.mgr" acct=20541 result=success mfa=none ip=96.87.244.23 sid=d4a742645dec0a4c791379e95a18f870 rid=1bd3410b8532
2026-10-05T11:52:27Z event=login user="foxbluff.front" acct=20361 result=success mfa=none ip=23.129.160.105 sid=f7327471523c398b2f6c737a4dc51f08 rid=d1dba38d413d
2026-10-05T11:52:46Z event=login user="hickorystation.office" acct=20322 result=success mfa=none ip=23.9.92.110 sid=b8b636e54d592ad8153bcd70382dc70c rid=9ce9dc4079e5
2026-10-05T12:06:48Z event=login user="ashbranch.front" acct=20662 result=success mfa=none ip=99.69.80.151 sid=d1e297042803335e7998eaf3907fa3dc rid=d92dea46abbe
2026-10-05T12:14:25Z event=login user="lakefield.desk" acct=20620 result=success mfa=none ip=70.247.190.141 sid=c02d8f1d588c4e9d79b908a259ba35a9 rid=4e334c0e227b
2026-10-05T12:16:45Z event=login user="santabranch.desk" acct=20205 result=password_ok mfa=pending ip=69.114.237.203 sid=- rid=956cf69a0ea3
2026-10-05T12:17:17Z event=mfa user="santabranch.desk" acct=20205 result=success ip=69.114.237.203 sid=e2377909ab42315ab9695e81c2e09a7c rid=378d3b1003a6
2026-10-05T12:17:35Z event=login user="redcreek.tech" acct=20305 result=success mfa=none ip=173.15.189.117 sid=73f5fa62c1256de93c69b998caf2181e rid=8bb04de84052
2026-10-05T12:30:43Z event=login user="quailbluff.office" acct=20543 result=fail reason=bad_password ip=24.199.70.123 sid=- rid=f7864479d181
2026-10-05T12:30:58Z event=login user="quailbluff.office" acct=20543 result=success mfa=none ip=24.199.70.123 sid=001a44f9bba6522ed479244bcc8d3580 rid=ecf1ffb88df5
2026-10-05T12:33:11Z event=login user="plattehill.front" acct=20669 result=success mfa=none ip=206.51.17.211 sid=6070177b9696726f9cdeb10814916f01 rid=f16a0ea0d620
2026-10-05T12:35:24Z event=login user="quailgate.office" acct=20123 result=password_ok mfa=pending ip=23.93.57.209 sid=- rid=006b2badcd91
2026-10-05T12:35:37Z event=mfa user="quailgate.office" acct=20123 result=success ip=23.93.57.209 sid=bc63163f7427680873436f870e95e7e6 rid=b20dda1a5752
2026-10-05T12:38:00Z event=login user="ijordan" acct=staff result=password_ok mfa=pending ip=74.202.118.30 sid=- rid=52cb9f2a3e6d
2026-10-05T12:38:23Z event=mfa user="ijordan" acct=staff result=success ip=74.202.118.30 sid=c2111d33023508e40b039591a874456b rid=e478a625d57f
2026-10-05T12:40:59Z event=login user="hcap.parkville22" acct=20226 result=success mfa=none ip=10.44.3.233 sid=ad4ea94b7ee09fe900f7d42a3188cf2d rid=244a32fa7788
2026-10-05T12:43:24Z event=login user="hcap.raytown07" acct=20162 result=success mfa=none ip=10.44.4.20 sid=0745d6eb3a4d0fe32348fd68c945bd7a rid=d600942bd553
2026-10-05T12:44:40Z event=login user="hcap.mo06" acct=20374 result=fail reason=bad_password ip=10.44.4.162 sid=- rid=8da9eef1ac72
2026-10-05T12:44:53Z event=login user="elmfarm.front" acct=20163 result=success mfa=none ip=108.193.53.172 sid=9e745222775847aa88584e4e37623ada rid=c0940fd164af
2026-10-05T12:45:13Z event=login user="hcap.mo06" acct=20374 result=success mfa=none ip=10.44.4.162 sid=07db9c20526421482b7abf6a687d2133 rid=ad74068a48e9
2026-10-05T12:46:15Z event=login user="coltrun.orders" acct=20773 result=success mfa=none ip=199.74.138.51 sid=44d79dddddc8e46754fa12405b772294 rid=1a3f04ce1d60
2026-10-05T12:49:30Z event=login user="ironfield.office" acct=20291 result=success mfa=none ip=184.88.143.38 sid=3b71cb45b43bd96e904a1abca781ff86 rid=16ed3e26985d
2026-10-05T12:50:29Z event=login user="hcap.raytown12" acct=20195 result=fail reason=bad_password ip=10.44.6.204 sid=- rid=3dadb9359fb7
2026-10-05T12:50:52Z event=login user="hcap.op05" acct=20458 result=success mfa=none ip=10.44.5.73 sid=1547a8b939c6e13d3136f30a50465f3e rid=94c1aa3d8d27
2026-10-05T12:51:03Z event=login user="hcap.raytown12" acct=20195 result=success mfa=none ip=10.44.6.204 sid=08e6927d53af724c292a988bbf4eefbd rid=6dc7e5bbb8ff
2026-10-05T12:51:36Z event=login user="hcap.op10" acct=20146 result=success mfa=none ip=10.44.8.167 sid=b2bad34bde616986d76582391cf5355d rid=5de3c1b36c40
2026-10-05T12:52:07Z event=login user="hcap.gladstone14" acct=20652 result=success mfa=none ip=10.44.4.70 sid=df8e04b2ffb9fddb8b96a5afd810ad9e rid=f26f4c8a0f27
2026-10-05T12:53:54Z event=login user="hcap.mo03" acct=20451 result=success mfa=none ip=10.44.8.152 sid=988f8c20ac674955da1e4b011ab3e45e rid=34b610b25e65
2026-10-05T12:57:30Z event=login user="ironbend.tech" acct=20329 result=success mfa=none ip=50.130.136.162 sid=2b78e862d3b2be59d1b900fc4a628538 rid=6863d5eaa683
2026-10-05T12:58:26Z event=login user="hcap.liberty04" acct=20560 result=fail reason=bad_password ip=10.44.2.160 sid=- rid=0e521f9ecdf2
2026-10-05T12:59:05Z event=login user="hcap.liberty04" acct=20560 result=fail reason=bad_password ip=10.44.2.160 sid=- rid=21e93adbb2e6
2026-10-05T12:59:18Z event=login user="hcap.liberty04" acct=20560 result=success mfa=none ip=10.44.2.160 sid=702977ec9ace22709f7a4282d503d4cb rid=efc687947ae1
2026-10-05T12:59:57Z event=login user="hcap.op15" acct=20143 result=success mfa=none ip=10.44.1.218 sid=5db989fd60df86b071ba6ab70c0892d3 rid=668a1caf872f
2026-10-05T13:00:08Z event=login user="hcap.mo13" acct=20312 result=success mfa=none ip=10.44.5.169 sid=4796e013ce30a00f4f66088403e5b3ca rid=fdd57f8e68ca
2026-10-05T13:00:17Z event=login user="hcap.belton08" acct=20676 result=success mfa=none ip=10.44.8.161 sid=64617c0fe620e77dc0c4699bc7a95166 rid=b681af73444a
2026-10-05T13:01:38Z event=login user="hcap.belton18" acct=20320 result=fail reason=bad_password ip=10.44.3.157 sid=- rid=0493a586cd07
2026-10-05T13:02:03Z event=login user="hcap.belton18" acct=20320 result=fail reason=bad_password ip=10.44.3.157 sid=- rid=a36b202c9027
2026-10-05T13:02:51Z event=login user="hcap.belton18" acct=20320 result=success mfa=none ip=10.44.3.157 sid=27c700e9ad22f2a7a3f8826dd4bde9dd rid=a871d99cd53e
2026-10-05T13:03:12Z event=login user="hcap.ks11" acct=20286 result=success mfa=none ip=10.44.6.50 sid=0b06e97eca3a72baaee0575fce8efcb3 rid=54c002f18e4c
2026-10-05T13:03:51Z event=login user="hcap.belton19" acct=20461 result=success mfa=none ip=10.44.1.54 sid=53efc9429711eae475a5c198dc579b11 rid=ec749d339d3e
2026-10-05T13:07:59Z event=login user="foxhollow.office" acct=20417 result=fail reason=bad_password ip=74.20.154.224 sid=- rid=4322f54f05b0
2026-10-05T13:08:04Z event=login user="hcap.raytown20" acct=20765 result=success mfa=none ip=10.44.2.25 sid=a73739f4efa4bacf04657db043f988ac rid=68385bb9de03
2026-10-05T13:08:13Z event=login user="ironvalley.front" acct=20430 result=password_ok mfa=pending ip=207.141.165.141 sid=- rid=a1119553decc
2026-10-05T13:08:15Z event=login user="foxhollow.office" acct=20417 result=success mfa=none ip=74.20.154.224 sid=8837f6aab9871875cb050386ea4aaac0 rid=ef26cd2420ce
2026-10-05T13:08:49Z event=mfa user="ironvalley.front" acct=20430 result=success ip=207.141.165.141 sid=2c457ede2ea80664c34873f980a7b932 rid=bbc332b86250
2026-10-05T13:10:06Z event=login user="plattevalley.orders" acct=20154 result=password_ok mfa=pending ip=99.226.121.123 sid=- rid=d1ca97c750b6
2026-10-05T13:10:17Z event=mfa user="plattevalley.orders" acct=20154 result=success ip=99.226.121.123 sid=2243fd0df4599f03291ba77b41873d3e rid=1b82f2259ca7
2026-10-05T13:10:39Z event=login user="hcap.olathe02" acct=20247 result=fail reason=bad_password ip=10.44.3.166 sid=- rid=9a89a0902c12
2026-10-05T13:11:12Z event=login user="hcap.olathe02" acct=20247 result=success mfa=none ip=10.44.3.166 sid=785cfb1ba88fb45589bac21299f017bd rid=78cf3c6ab5d1
2026-10-05T13:14:00Z event=login user="csr.desk2" acct=staff result=password_ok mfa=pending ip=74.202.118.30 sid=- rid=4c182033719b
2026-10-05T13:14:32Z event=mfa user="csr.desk2" acct=staff result=success ip=74.202.118.30 sid=6aafe837b3682736e4b6d02111d3c38e rid=28bdf5b444db
2026-10-05T13:15:33Z event=login user="cedarhill.orders" acct=20172 result=password_ok mfa=pending ip=68.248.39.185 sid=- rid=0654f2a93a56
2026-10-05T13:16:11Z event=mfa user="cedarhill.orders" acct=20172 result=success ip=68.248.39.185 sid=baa65e03cf9becd4ec68b042d5f062be rid=7c976063bdb1
2026-10-05T13:18:00Z event=login user="csr.desk3" acct=staff result=password_ok mfa=pending ip=74.202.118.30 sid=- rid=76cbde7c5983
2026-10-05T13:18:17Z event=mfa user="csr.desk3" acct=staff result=success ip=74.202.118.30 sid=57e6d119e2302507db395c4539bbd188 rid=0d24b2dd4616
2026-10-05T13:19:57Z event=login user="quailview.drm" acct=20539 result=fail reason=bad_password ip=69.230.15.89 sid=- rid=834febf323b2
2026-10-05T13:20:32Z event=login user="quailview.drm" acct=20539 result=password_ok mfa=pending ip=69.230.15.89 sid=- rid=d8c3a95ca774
2026-10-05T13:20:59Z event=mfa user="quailview.drm" acct=20539 result=success ip=69.230.15.89 sid=2d98ab69582c3407b3afbd796a662f5c rid=9aa68673a3ab
2026-10-05T13:23:51Z event=login user="copperhill.front" acct=20258 result=success mfa=none ip=45.28.36.59 sid=b3615c6260ac75687f2b48d012abb970 rid=3b555c7a28a1
2026-10-05T13:25:00Z event=login user="credit.desk" acct=staff result=password_ok mfa=pending ip=74.202.118.30 sid=- rid=2b4d7403c87c
2026-10-05T13:25:35Z event=mfa user="credit.desk" acct=staff result=success ip=74.202.118.30 sid=aa32e5bb722f9387290417fc41207e4e rid=492f70130768
2026-10-05T13:27:49Z event=login user="hcap.mo01" acct=20596 result=success mfa=none ip=10.44.5.193 sid=e6d106fed484e06236f6b332347138c5 rid=7b8d323c8509
2026-10-05T13:28:43Z event=login user="copperhollow.desk" acct=20111 result=fail reason=bad_password ip=98.111.38.29 sid=- rid=8be329fac430
2026-10-05T13:28:55Z event=login user="copperhollow.desk" acct=20111 result=success mfa=none ip=98.111.38.29 sid=3460f0bd75d5e4cd226f28ab301285d8 rid=c929e1775017
2026-10-05T13:31:10Z event=login user="hcap.liberty16" acct=20263 result=success mfa=none ip=10.44.5.211 sid=556cbed482212ca0ff53edba21b9c554 rid=547fdf6dd867
2026-10-05T13:32:28Z event=login user="hcap.mo09" acct=20132 result=success mfa=none ip=10.44.6.176 sid=88411dbb82c3119a7fe3c265f9a5831c rid=ce6322223dd7
2026-10-05T13:33:48Z event=login user="stonegate.orders" acct=20403 result=password_ok mfa=pending ip=99.199.208.108 sid=- rid=f0e3f1791079
2026-10-05T13:34:17Z event=mfa user="stonegate.orders" acct=20403 result=success ip=99.199.208.108 sid=da20d95ffb6de44104fb9fed55d81c7d rid=e379b61b8c9c
2026-10-05T13:36:47Z event=login user="hcap.belton17" acct=20276 result=success mfa=none ip=10.44.8.136 sid=36d3018799f4f93a62600dde749d957a rid=b1b9f9275247
2026-10-05T13:36:50Z event=login user="hcap.lees21" acct=20192 result=success mfa=none ip=10.44.6.216 sid=15038be6d0683a2b0619ff8847300d03 rid=4c4b2e0bc6e5
2026-10-05T13:39:20Z event=login user="birchstation.orders" acct=20756 result=success mfa=none ip=97.30.81.200 sid=7581ebb4fb742605709656297e2d6f8a rid=7d06dafc861e
2026-10-05T13:42:47Z event=login user="lonepark.tech" acct=20696 result=fail reason=bad_password ip=208.166.54.234 sid=- rid=10ea1eed7b50
2026-10-05T13:43:10Z event=login user="lonepark.tech" acct=20696 result=password_ok mfa=pending ip=208.166.54.234 sid=- rid=0969363ae7ce
2026-10-05T13:43:46Z event=mfa user="lonepark.tech" acct=20696 result=success ip=208.166.54.234 sid=7a6c608cf6b4086dd8092e75f10e22e1 rid=5e93039747db
2026-10-05T13:45:09Z event=login user="claypoint.orders" acct=20651 result=success mfa=none ip=69.198.124.192 sid=b7bafb8be463ffd702b92260aa170646 rid=766a8284d4d6
2026-10-05T13:49:15Z event=login user="coltvalley.drm" acct=20682 result=success mfa=none ip=65.99.63.230 sid=12ccd06c62a3ed597748e434de378bde rid=d262cd7ee5e1

… (the rest is in the original file)
```

## siem\_alert\_queue.xlsx

[Open the file](inputs/siem_alert_queue.xlsx) · Excel workbook, 11 KB

**Sheet: Alert queue**

| Saved view: Portal / all severities / 2026-10-05 00:00 to 2026-10-12 06:00 CT |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Alert ID | Opened (CT) | Last seen (CT) | Rule | Severity | Host | Source | Account / object | Count | Status | Closed by | Note |
| PA-26409 | 2026-10-05 07:40 | 2026-10-05 07:40 | Ship-to changed and order placed in one session | Medium | portal | 206.51.17.211 | 20669 | 1 | Open |   |   |
| PA-26411 | 2026-10-05 07:52 | 2026-10-05 08:36 | Private source addresses on public portal | Medium | portal | 10.44.0.0/16 (22) | multiple hcap.\* users | 29 | Open |   |   |
| PA-26414 | 2026-10-05 08:28 | 2026-10-05 08:28 | First login from new address | Low | portal | 98.111.38.29 | 20111 | 1 | Open |   |   |
| PA-26417 | 2026-10-05 10:15 | 2026-10-05 10:15 | MFA challenge not completed | Info | portal | 76.212.77.107 | 20769 | 1 | Auto-closed | system |   |
| PA-26421 | 2026-10-05 10:47 | 2026-10-05 10:47 | First login from new address | Low | portal | 216.132.232.177 | 20460 | 1 | Open |   |   |
| PA-26423 | 2026-10-05 11:21 | 2026-10-05 11:21 | WAF block: SQL injection | Medium | waf-2 | 209.214.201.178 | /orders/submit | 2 | Auto-closed | system | blocked |
| PA-26426 | 2026-10-05 14:00 | 2026-10-05 14:00 | First login from new address | Low | portal | 108.167.175.84 | 20743 | 1 | Open |   |   |
| PA-26429 | 2026-10-05 15:19 | 2026-10-05 15:19 | Ship-to changed and order placed in one session | Medium | portal | 107.87.73.38 | 20122 | 1 | Open |   |   |
| PA-26433 | 2026-10-05 21:34 | 2026-10-12 04:19 | WAF block: restricted file probing | Low | waf-1, waf-2 | 98.174.240.117 | multiple | 157 | Auto-closed | system | blocked |
| PA-26435 | 2026-10-05 23:10 | 2026-10-06 04:38 | Login failures, many sources, none over limit | Low | portal | multiple (297) | multiple | 299 | Auto-closed | system | per-address count under 5 |
| PA-26438 | 2026-10-06 00:24 | 2026-10-12 05:05 | WAF block: restricted file probing | Low | waf-1, waf-2 | 216.141.193.64 | multiple | 163 | Auto-closed | system | blocked |
| PA-26441 | 2026-10-06 07:53 | 2026-10-12 03:12 | WAF block: restricted file probing | Low | waf-1, waf-2 | 162.133.174.103 | multiple | 181 | Auto-closed | system | blocked |
| PA-26445 | 2026-10-06 08:28 | 2026-10-12 04:00 | WAF block: restricted file probing | Low | waf-1, waf-2 | 24.123.244.64 | multiple | 170 | Auto-closed | system | blocked |
| PA-26447 | 2026-10-06 12:36 | 2026-10-06 12:36 | Ship-to changed and order placed in one session | Medium | portal | 12.168.61.82 | 20406 | 1 | Open |   |   |
| PA-26450 | 2026-10-06 13:13 | 2026-10-11 16:06 | WAF block: restricted file probing | Low | waf-1, waf-2 | 174.228.232.43 | multiple | 153 | Auto-closed | system | blocked |
| PA-26453 | 2026-10-06 19:55 | 2026-10-06 23:55 | Repeated login failures, one account | Medium | portal | 174.16.24.44 | 20266 | 22 | Open |   |   |
| PA-26457 | 2026-10-06 20:31 | 2026-10-06 20:31 | File changes in portal root | Medium | web-1 | - | 4 files | 4 | Auto-closed | system | in change window |
| PA-26459 | 2026-10-06 20:36 | 2026-10-06 20:37 | File changes in portal root | Medium | web-2 | - | 4 files | 4 | Auto-closed | system | in change window |
| PA-26462 | 2026-10-06 23:07 | 2026-10-07 04:13 | Login failures, many sources, none over limit | Low | portal | multiple (316) | multiple | 326 | Auto-closed | system | per-address count under 5 |
| PA-26465 | 2026-10-06 23:26 | 2026-10-06 23:26 | MFA challenge not completed | Info | portal | 206.33.53.83 | 20318 | 1 | Auto-closed | system |   |
| PA-26469 | 2026-10-07 00:19 | 2026-10-09 03:51 | Login failures from internal address | High | portal | 10.20.4.15 | multiple | 24 | Open |   | warehouse range? nobody on shift at that hour |
| PA-26471 | 2026-10-07 01:49 | 2026-10-07 01:49 | MFA challenge not completed | Info | portal | 96.86.83.93 | 20249 | 1 | Auto-closed | system |   |
| PA-26474 | 2026-10-07 02:39 | 2026-10-07 02:39 | First login from new address | Low | portal | 184.233.94.39 | 20409 | 1 | Open |   |   |
| PA-26477 | 2026-10-07 03:15 | 2026-10-07 23:54 | Repeated login failures, one account | Medium | portal | 174.16.24.44 | 20266 | 72 | Open |   |   |
| PA-26481 | 2026-10-07 03:41 | 2026-10-07 03:41 | File changes in portal root | Medium | web-1 | - | public/.well-known/acme-challenge | 2 | Open |   |   |
| PA-26483 | 2026-10-07 12:18 | 2026-10-12 04:02 | WAF block: restricted file probing | Low | waf-1, waf-2 | 206.139.140.122 | multiple | 138 | Auto-closed | system | blocked |
| PA-26486 | 2026-10-07 13:44 | 2026-10-07 13:44 | MFA challenge not completed | Info | portal | 107.216.98.240 | 20608 | 1 | Auto-closed | system |   |
| PA-26489 | 2026-10-07 15:02 | 2026-10-07 15:02 | WAF block: SQL injection | Medium | waf-2 | 10.44.6.204 | /orders/submit | 3 | Auto-closed | system | blocked |
| PA-26493 | 2026-10-07 22:37 | 2026-10-08 04:47 | Login failures, many sources, none over limit | Low | portal | multiple (339) | multiple | 346 | Auto-closed | system | per-address count under 5 |
| PA-26495 | 2026-10-08 00:15 | 2026-10-08 00:15 | MFA challenge not completed | Info | portal | 24.92.117.75 | 20119 | 1 | Auto-closed | system |   |
| PA-26498 | 2026-10-08 02:47 | 2026-10-08 02:47 | First login from new address | Low | portal | 162.204.139.69 | 20398 | 1 | Open |   |   |
| PA-26501 | 2026-10-08 03:14 | 2026-10-08 23:55 | Repeated login failures, one account | Medium | portal | 174.16.24.44 | 20266 | 72 | Open |   |   |
| PA-26505 | 2026-10-08 06:55 | 2026-10-08 06:55 | MFA challenge not completed | Info | portal | 74.10.132.43 | 20737 | 1 | Auto-closed | system |   |
| PA-26507 | 2026-10-08 08:05 | 2026-10-08 08:39 | Private source addresses on public portal | Medium | portal | 10.44.0.0/16 (22) | multiple hcap.\* users | 29 | Open |   |   |
| PA-26510 | 2026-10-08 09:47 | 2026-10-08 09:47 | WAF block: SQL injection | Medium | waf-1 | 72.101.110.7 | /orders/submit | 2 | Auto-closed | system | blocked |
| PA-26513 | 2026-10-08 21:03 | 2026-10-08 21:09 | WAF block: PHP script file upload | Medium | waf-1, waf-2 | 184.10.134.131 +1 | /account/documents/upload | 2 | Auto-closed | system | blocked |
| PA-26517 | 2026-10-08 21:41 | 2026-10-08 21:41 | First login from new address | Low | portal | 50.149.27.86 | 20733 | 1 | Open |   |   |
| PA-26519 | 2026-10-08 21:56 | 2026-10-08 21:56 | Ship-to changed and order placed in one session | Medium | portal | 50.149.27.86 | 20733 | 1 | Open |   |   |
| PA-26522 | 2026-10-08 22:53 | 2026-10-09 04:27 | Login failures, many sources, none over limit | Low | portal | multiple (431) | multiple | 438 | Auto-closed | system | per-address count under 5 |
| PA-26525 | 2026-10-09 01:03 | 2026-10-09 01:03 | MFA challenge not completed | Info | portal | 206.15.246.43 | 20601 | 1 | Auto-closed | system |   |
| PA-26529 | 2026-10-09 03:15 | 2026-10-09 23:54 | Repeated login failures, one account | Medium | portal | 174.16.24.44 | 20266 | 72 | Open |   |   |
| PA-26531 | 2026-10-09 10:15 | 2026-10-09 10:15 | File changes in portal root | Medium | web-1 | - | public/robots.txt | 1 | Open |   |   |
| PA-26534 | 2026-10-09 14:13 | 2026-10-09 14:15 | WAF block: scanner user agent | Low | waf-1 | 64.79.144.18 | multiple | 34 | Open |   |   |
| PA-26537 | 2026-10-09 16:08 | 2026-10-09 16:08 | MFA challenge not completed | Info | portal | 107.97.202.105 | 20565 | 1 | Auto-closed | system |   |
| PA-26541 | 2026-10-09 23:08 | 2026-10-09 23:27 | WAF block: PHP script file upload | Medium | waf-1, waf-2 | 69.111.110.156 +2 | /account/documents/upload | 3 | Auto-closed | system | blocked |
| PA-26543 | 2026-10-10 03:14 | 2026-10-10 23:55 | Repeated login failures, one account | Medium | portal | 174.16.24.44 | 20266 | 72 | Closed | abebe.lawrence | brute force, only one IP, blocking not needed |
| PA-26546 | 2026-10-10 22:03 | 2026-10-11 01:17 | WAF block burst: restricted file | Medium | waf-1, waf-2 | 64.79.144.18, .19 | /.git/config | 2947 | Closed | abebe.lawrence | pen test |
| PA-26549 | 2026-10-10 22:03 | 2026-10-11 01:17 | WAF blocks from loopback address | High | waf-1, waf-2 | 127.0.0.1 | multiple | 1891 | Open |   | is the box attacking itself?? |
| PA-26553 | 2026-10-10 22:03 | 2026-10-11 01:13 | WAF block burst: SQL injection | High | waf-2 | 64.79.144.18, .19 | multiple | 2105 | Closed | abebe.lawrence | pen test |
| PA-26555 | 2026-10-10 22:03 | 2026-10-11 01:19 | WAF block burst: cross-site scripting | Medium | waf-1, waf-2 | 64.79.144.18, .19 | /catalog/search | 2777 | Closed | abebe.lawrence | pen test |
| PA-26558 | 2026-10-10 22:04 | 2026-10-11 01:20 | WAF block burst: SQL injection | High | waf-1 | 64.79.144.18, .19 | multiple | 3972 | Closed | abebe.lawrence | pen test |
| PA-26561 | 2026-10-10 22:04 | 2026-10-11 01:17 | WAF block burst: scanner user agent | Medium | waf-1, waf-2 | 64.79.144.18, .19 | / | 3005 | Closed | abebe.lawrence | pen test |
| PA-26565 | 2026-10-10 22:05 | 2026-10-11 01:20 | WAF block burst: file access | Medium | waf-1, waf-2 | 64.79.144.18, .19 | /invoices/ | 2835 | Closed | abebe.lawrence | pen test |
| PA-26567 | 2026-10-10 22:06 | 2026-10-11 01:17 | WAF block burst: Log4j | High | waf-1, waf-2 | 64.79.144.18, .19 | /login | 2525 | Closed | abebe.lawrence | pen test |
| PA-26570 | 2026-10-10 22:06 | 2026-10-11 01:19 | WAF block burst: command injection | High | waf-1, waf-2 | 64.79.144.18, .19 | /account/orders | 3358 | Closed | abebe.lawrence | pen test |
| PA-26573 | 2026-10-10 22:31 | 2026-10-10 23:05 | WAF block: PHP script file upload | Medium | waf-1 | 208.9.142.105 +3 | /account/documents/upload | 4 | Closed | abebe.lawrence | blocked, part of the test |
| PA-26577 | 2026-10-10 22:40 | 2026-10-11 01:20 | WAF inspect time p99 at 75 ms | Medium | waf-2 | - | waf-2 | 33 | Closed | abebe.lawrence | scan load, clears when they finish |
| PA-26579 | 2026-10-10 22:40 | 2026-10-11 01:20 | WAF worker CPU above 95% | Medium | waf-2 | - | waf-2 | 33 | Closed | abebe.lawrence | same as above |

… (9 more rows in the original file)

## waf\_events.csv

[Open the file](inputs/waf_events.csv) · CSV table, 309 KB

| ts\_utc | node | rid | client\_ip | method | path | rule\_id | rule\_msg | action | hits | sid8 | matched | user\_agent |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-10-05T05:06:14Z | waf-1 | 8b4fbbd5c239 | 96.227.59.243 | GET | / | 920350 | Host header is a numeric IP address | block | 4 | - | - | Mozilla/5.0 zgrab/0.x |
| 2026-10-05T05:23:12Z | waf-1 | 2c621a334457 | 206.139.140.122 | GET | /cgi-bin/luci/;stok=/locale | 932100 | Remote Command Execution: Unix Command Injection | block | 6 | - | - | Go-http-client/1.1 |
| 2026-10-05T05:37:17Z | waf-1 | 1f2ba258ae30 | 208.216.55.51 | GET | /cgi-bin/luci/;stok=/locale | 932100 | Remote Command Execution: Unix Command Injection | block | 8 | - | - | Mozilla/5.0 (compatible) |
| 2026-10-05T05:52:56Z | waf-2 | b7b0d63e0135 | 216.141.193.64 | GET | /phpmyadmin/index.php | 930130 | Restricted File Access Attempt | block | 7 | - | - | Go-http-client/1.1 |
| 2026-10-05T06:30:44Z | waf-2 | 4186d356faf3 | 162.133.174.103 | GET | / | 920350 | Host header is a numeric IP address | block | 4 | - | - | Mozilla/5.0 zgrab/0.x |
| 2026-10-05T07:07:37Z | waf-1 | 09967dcde687 | 216.141.193.64 | GET | /.env | 930130 | Restricted File Access Attempt | block | 4 | - | - | Mozilla/5.0 zgrab/0.x |
| 2026-10-05T07:22:09Z | waf-1 | 4a7b9d491ffb | 23.100.241.81 | GET | /phpmyadmin/index.php | 930130 | Restricted File Access Attempt | block | 3 | - | - | Go-http-client/1.1 |
| 2026-10-05T08:15:49Z | waf-1 | 64dcdd3b56ff | 72.9.186.73 | GET | /phpmyadmin/index.php | 930130 | Restricted File Access Attempt | block | 6 | - | - | Go-http-client/1.1 |
| 2026-10-05T08:21:51Z | waf-1 | 0b3224f96052 | 68.244.126.136 | GET | /.env | 930130 | Restricted File Access Attempt | block | 6 | - | - | Go-http-client/1.1 |
| 2026-10-05T08:43:17Z | waf-2 | 346cb301aa63 | 136.232.81.237 | GET | /.env | 930130 | Restricted File Access Attempt | block | 2 | - | - | python-requests/2.32.5 |
| 2026-10-05T09:00:09Z | waf-1 | 65abdbbc6a2a | 208.216.55.51 | POST | /vendor/phpunit/phpunit/src/Util/PHP/eval-stdin.php | 932100 | Remote Command Execution: Unix Command Injection | block | 1 | - | - | Go-http-client/1.1 |
| 2026-10-05T09:10:55Z | waf-2 | a06c3da55d41 | 96.227.59.243 | GET | / | 920350 | Host header is a numeric IP address | block | 7 | - | - | python-requests/2.32.5 |
| 2026-10-05T09:17:00Z | waf-2 | a42ab70012a9 | 97.182.37.115 | GET | /phpmyadmin/index.php | 930130 | Restricted File Access Attempt | block | 9 | - | - | python-requests/2.32.5 |
| 2026-10-05T09:27:02Z | waf-1 | 6c989ea8f658 | 97.70.123.71 | GET | /phpmyadmin/index.php | 930130 | Restricted File Access Attempt | block | 8 | - | - | python-requests/2.32.5 |
| 2026-10-05T09:34:50Z | waf-1 | 297727bd0a4e | 23.100.241.81 | GET | /wp-login.php | 930130 | Restricted File Access Attempt | block | 7 | - | - | Mozilla/5.0 zgrab/0.x |
| 2026-10-05T09:36:32Z | waf-1 | c83bfa433a88 | 23.100.241.81 | GET | /.env | 930130 | Restricted File Access Attempt | block | 5 | - | - | Mozilla/5.0 zgrab/0.x |
| 2026-10-05T09:41:53Z | waf-1 | f3a19553f590 | 98.56.132.187 | POST | / | 920350 | Host header is a numeric IP address | block | 7 | - | - | Go-http-client/1.1 |
| 2026-10-05T10:47:06Z | waf-2 | cea81aee0bd9 | 97.57.32.80 | GET | /wp-login.php | 930130 | Restricted File Access Attempt | block | 11 | - | - | Mozilla/5.0 zgrab/0.x |
| 2026-10-05T11:34:55Z | waf-2 | e6e74db6fb5e | 98.174.240.117 | GET | /cgi-bin/luci/;stok=/locale | 932100 | Remote Command Execution: Unix Command Injection | block | 8 | - | - | python-requests/2.32.5 |
| 2026-10-05T11:37:02Z | waf-2 | 5943ffb43303 | 63.123.104.134 | GET | /xmlrpc.php | 930130 | Restricted File Access Attempt | block | 3 | - | - | python-requests/2.32.5 |
| 2026-10-05T11:37:40Z | waf-1 | 1cc462736a80 | 23.100.241.81 | GET | /phpmyadmin/index.php | 930130 | Restricted File Access Attempt | block | 2 | - | - | Mozilla/5.0 zgrab/0.x |
| 2026-10-05T11:38:46Z | waf-2 | 0590d90e2a5e | 208.216.55.51 | GET | /xmlrpc.php | 930130 | Restricted File Access Attempt | block | 9 | - | - | Go-http-client/1.1 |
| 2026-10-05T11:39:55Z | waf-2 | c0a62f50d8d3 | 99.140.172.90 | POST | /cart/items | 942432 | Restricted SQL Character Anomaly Detection (args): # of special characters exceeded (2) | log | 1 | 6f3f8681 | - | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 |
| 2026-10-05T11:43:32Z | waf-1 | 96b54e5ed937 | 63.123.104.134 | POST | /vendor/phpunit/phpunit/src/Util/PHP/eval-stdin.php | 932100 | Remote Command Execution: Unix Command Injection | block | 12 | - | - | python-requests/2.32.5 |
| 2026-10-05T11:51:41Z | waf-1 | 3c3e8069307e | 75.229.241.176 | POST | /wp-login.php | 930130 | Restricted File Access Attempt | block | 11 | - | - | python-requests/2.32.5 |
| 2026-10-05T12:12:59Z | waf-2 | a19f3bd31ef8 | 99.69.80.151 | POST | /cart/items | 920300 | Request Missing an Accept Header | log | 1 | d1e29704 | - | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 |
| 2026-10-05T12:36:53Z | waf-2 | 44fcfb570d99 | 23.93.57.209 | POST | /cart/items | 942432 | Restricted SQL Character Anomaly Detection (args): # of special characters exceeded (2) | log | 1 | bc63163f | - | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36 |
| 2026-10-05T12:38:13Z | waf-2 | 4121d29f8d3d | 23.93.57.209 | POST | /cart/items | 920300 | Request Missing an Accept Header | log | 1 | bc63163f | - | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36 |
| 2026-10-05T12:43:04Z | waf-2 | f1a0432cb220 | 174.228.232.43 | GET | / | 920350 | Host header is a numeric IP address | block | 12 | - | - | Mozilla/5.0 (compatible) |
| 2026-10-05T12:47:50Z | waf-2 | 6cbffd2351b8 | 174.228.232.43 | GET | /xmlrpc.php | 930130 | Restricted File Access Attempt | block | 9 | - | - | Mozilla/5.0 (compatible) |
| 2026-10-05T13:06:07Z | waf-1 | 69dc35d19acc | 10.44.3.157 | POST | /cart/items | 920300 | Request Missing an Accept Header | log | 1 | 27c700e9 | - | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36 |
| 2026-10-05T13:06:31Z | waf-1 | 987917d015d9 | 10.44.1.54 | POST | /cart/items | 942432 | Restricted SQL Character Anomaly Detection (args): # of special characters exceeded (2) | log | 1 | 53efc942 | - | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36 |
| 2026-10-05T13:07:49Z | waf-1 | 4c875d38c5da | 10.44.3.157 | POST | /orders/submit | 920300 | Request Missing an Accept Header | log | 1 | 27c700e9 | - | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36 |
| 2026-10-05T13:08:46Z | waf-1 | 6463270fe1d1 | 10.44.1.54 | POST | /orders/submit | 920230 | Multiple URL Encoding Detected | log | 1 | 53efc942 | - | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36 |
| 2026-10-05T13:12:31Z | waf-2 | 2951d68b4b07 | 97.70.123.71 | GET | /.env | 930130 | Restricted File Access Attempt | block | 3 | - | - | Mozilla/5.0 zgrab/0.x |
| 2026-10-05T13:14:06Z | waf-1 | d5db87b55b26 | 207.141.165.141 | POST | /cart/items | 920230 | Multiple URL Encoding Detected | log | 1 | 2c457ede | - | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36 |
| 2026-10-05T13:14:10Z | waf-1 | 991e0ec877c0 | 10.44.3.166 | POST | /cart/items | 920230 | Multiple URL Encoding Detected | log | 1 | 785cfb1b | - | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0 |
| 2026-10-05T13:23:32Z | waf-2 | cb22fb926b77 | 68.248.39.185 | POST | /cart/items | 942432 | Restricted SQL Character Anomaly Detection (args): # of special characters exceeded (2) | log | 1 | baa65e03 | - | Mozilla/5.0 (iPhone; CPU iPhone OS 26\_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Mobile/15E148 Safari/604.1 |
| 2026-10-05T13:25:23Z | waf-2 | 20d41f2e94a0 | 68.248.39.185 | POST | /cart/items | 942200 | Detects MySQL comment-/space-obfuscated injections and backtick termination | log | 1 | baa65e03 | - | Mozilla/5.0 (iPhone; CPU iPhone OS 26\_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Mobile/15E148 Safari/604.1 |
| 2026-10-05T13:39:34Z | waf-1 | 0272515e5566 | 10.44.6.176 | POST | /cart/items | 942432 | Restricted SQL Character Anomaly Detection (args): # of special characters exceeded (2) | log | 1 | 88411dbb | - | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 |
| 2026-10-05T13:45:51Z | waf-1 | 8b0fb6158842 | 208.166.54.234 | POST | /cart/items | 942432 | Restricted SQL Character Anomaly Detection (args): # of special characters exceeded (2) | log | 1 | 7a6c608c | - | Mozilla/5.0 (iPhone; CPU iPhone OS 26\_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Mobile/15E148 Safari/604.1 |
| 2026-10-05T13:47:34Z | waf-1 | 2ffa13cd1e4d | 208.166.54.234 | POST | /cart/items | 942200 | Detects MySQL comment-/space-obfuscated injections and backtick termination | log | 1 | 7a6c608c | - | Mozilla/5.0 (iPhone; CPU iPhone OS 26\_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Mobile/15E148 Safari/604.1 |
| 2026-10-05T13:50:34Z | waf-1 | 8cb48ec223b0 | 208.166.54.234 | POST | /orders/submit | 942432 | Restricted SQL Character Anomaly Detection (args): # of special characters exceeded (2) | log | 1 | 7a6c608c | - | Mozilla/5.0 (iPhone; CPU iPhone OS 26\_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Mobile/15E148 Safari/604.1 |
| 2026-10-05T13:58:58Z | waf-1 | db07e3c3b4c0 | 65.99.63.230 | POST | /orders/submit | 920230 | Multiple URL Encoding Detected | log | 1 | 12ccd06c | - | Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:156.0) Gecko/20100101 Firefox/156.0 |
| 2026-10-05T14:07:21Z | waf-2 | 0f3cb31b37e3 | 136.232.81.237 | POST | /cgi-bin/luci/;stok=/locale | 932100 | Remote Command Execution: Unix Command Injection | block | 8 | - | - | Go-http-client/1.1 |
| 2026-10-05T14:08:23Z | waf-1 | a65910bbe154 | 75.229.241.176 | POST | /cgi-bin/luci/;stok=/locale | 932100 | Remote Command Execution: Unix Command Injection | block | 4 | - | - | Go-http-client/1.1 |
| 2026-10-05T14:13:34Z | waf-2 | c3e3484a0e60 | 76.221.204.116 | POST | / | 920350 | Host header is a numeric IP address | block | 5 | - | - | python-requests/2.32.5 |
| 2026-10-05T14:24:57Z | waf-2 | a09b48b8bcdf | 136.232.81.237 | GET | / | 920350 | Host header is a numeric IP address | block | 3 | - | - | Mozilla/5.0 zgrab/0.x |
| 2026-10-05T14:34:41Z | waf-1 | a8dc325433ba | 68.216.172.41 | POST | /vendor/phpunit/phpunit/src/Util/PHP/eval-stdin.php | 932100 | Remote Command Execution: Unix Command Injection | block | 6 | - | - | python-requests/2.32.5 |
| 2026-10-05T14:58:14Z | waf-2 | 105cee65b902 | 75.229.196.4 | POST | /orders/submit | 920300 | Request Missing an Accept Header | log | 1 | 6aec9289 | - | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36 |
| 2026-10-05T15:20:25Z | waf-2 | 0d0a3b6b01a2 | 162.23.211.14 | POST | /cart/items | 942432 | Restricted SQL Character Anomaly Detection (args): # of special characters exceeded (2) | log | 1 | 2ef2846d | - | Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Safari/605.1.15 |
| 2026-10-05T15:22:26Z | waf-1 | 07a542fc4639 | 216.32.113.167 | GET | /.env | 930130 | Restricted File Access Attempt | block | 12 | - | - | Mozilla/5.0 zgrab/0.x |
| 2026-10-05T15:29:47Z | waf-2 | 2bfcac500ea9 | 23.100.241.81 | GET | /phpmyadmin/index.php | 930130 | Restricted File Access Attempt | block | 5 | - | - | Go-http-client/1.1 |
| 2026-10-05T15:33:41Z | waf-1 | 580e35db10f2 | 98.174.240.117 | POST | /cgi-bin/luci/;stok=/locale | 932100 | Remote Command Execution: Unix Command Injection | block | 12 | - | - | Mozilla/5.0 (compatible) |
| 2026-10-05T15:34:42Z | waf-1 | 1eb0fcff8b8f | 68.244.126.136 | POST | /xmlrpc.php | 930130 | Restricted File Access Attempt | block | 2 | - | - | Go-http-client/1.1 |
| 2026-10-05T15:48:16Z | waf-2 | 4c95c77a0093 | 99.57.236.177 | POST | /orders/submit | 920300 | Request Missing an Accept Header | log | 1 | 4ecd7076 | - | Mozilla/5.0 (iPhone; CPU iPhone OS 26\_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Mobile/15E148 Safari/604.1 |
| 2026-10-05T15:51:21Z | waf-1 | fcd31c1776cc | 204.79.253.83 | POST | /cart/items | 920300 | Request Missing an Accept Header | log | 1 | f8fd247d | - | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0 |
| 2026-10-05T15:56:02Z | waf-2 | 8737278f7981 | 98.21.228.149 | POST | /cart/items | 942432 | Restricted SQL Character Anomaly Detection (args): # of special characters exceeded (2) | log | 1 | f1a81434 | - | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0 |
| 2026-10-05T15:59:18Z | waf-2 | 871150de3306 | 50.189.221.178 | POST | /orders/submit | 942200 | Detects MySQL comment-/space-obfuscated injections and backtick termination | log | 1 | 11d410ee | - | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0 |

… (1,718 more rows in the original file)

## waf\_health.csv

[Open the file](inputs/waf_health.csv) · CSV table, 226 KB

| interval\_start\_utc | node | rx\_req | inspected | blocked | fwd\_origin | p99\_inspect\_ms | queue\_depth | worker\_cpu\_pct | status |
|---|---|---|---|---|---|---|---|---|---|
| 2026-10-05T05:00:00Z | waf-1 | 78 | 78 | 0 | 19 | 9.3 | 1 | 4.9 | UP |
| 2026-10-05T05:00:00Z | waf-2 | 72 | 72 | 0 | 16 | 8.1 | 1 | 5.6 | UP |
| 2026-10-05T05:05:00Z | waf-1 | 71 | 71 | 4 | 17 | 8.8 | 2 | 4.8 | UP |
| 2026-10-05T05:05:00Z | waf-2 | 62 | 62 | 0 | 14 | 10.5 | 2 | 5.4 | UP |
| 2026-10-05T05:10:00Z | waf-1 | 74 | 74 | 0 | 18 | 10.2 | 1 | 4.8 | UP |
| 2026-10-05T05:10:00Z | waf-2 | 74 | 74 | 0 | 18 | 9.4 | 3 | 5.6 | UP |
| 2026-10-05T05:15:00Z | waf-1 | 73 | 73 | 0 | 15 | 6.4 | 2 | 4.8 | UP |
| 2026-10-05T05:15:00Z | waf-2 | 69 | 69 | 0 | 15 | 10.3 | 1 | 5.5 | UP |
| 2026-10-05T05:20:00Z | waf-1 | 77 | 77 | 6 | 19 | 9.5 | 1 | 4.9 | UP |
| 2026-10-05T05:20:00Z | waf-2 | 77 | 77 | 0 | 17 | 7.7 | 2 | 5.7 | UP |
| 2026-10-05T05:25:00Z | waf-1 | 66 | 66 | 0 | 14 | 10.2 | 3 | 4.7 | UP |
| 2026-10-05T05:25:00Z | waf-2 | 74 | 74 | 0 | 17 | 9.3 | 0 | 5.6 | UP |
| 2026-10-05T05:30:00Z | waf-1 | 75 | 75 | 0 | 17 | 10.5 | 1 | 4.8 | UP |
| 2026-10-05T05:30:00Z | waf-2 | 75 | 75 | 0 | 17 | 7.4 | 0 | 5.7 | UP |
| 2026-10-05T05:35:00Z | waf-1 | 66 | 66 | 8 | 14 | 6.2 | 0 | 4.7 | UP |
| 2026-10-05T05:35:00Z | waf-2 | 77 | 77 | 0 | 18 | 10.0 | 0 | 5.7 | UP |
| 2026-10-05T05:40:00Z | waf-1 | 69 | 69 | 0 | 16 | 7.8 | 1 | 4.8 | UP |
| 2026-10-05T05:40:00Z | waf-2 | 62 | 62 | 0 | 14 | 10.7 | 3 | 5.4 | UP |
| 2026-10-05T05:45:00Z | waf-1 | 71 | 71 | 0 | 19 | 10.1 | 3 | 4.8 | UP |
| 2026-10-05T05:45:00Z | waf-2 | 73 | 73 | 0 | 18 | 10.2 | 2 | 5.6 | UP |
| 2026-10-05T05:50:00Z | waf-1 | 73 | 73 | 0 | 18 | 7.8 | 0 | 4.8 | UP |
| 2026-10-05T05:50:00Z | waf-2 | 71 | 71 | 7 | 16 | 7.5 | 2 | 5.6 | UP |
| 2026-10-05T05:55:00Z | waf-1 | 74 | 74 | 0 | 16 | 11.0 | 2 | 4.8 | UP |
| 2026-10-05T05:55:00Z | waf-2 | 75 | 75 | 0 | 19 | 8.3 | 1 | 5.7 | UP |
| 2026-10-05T06:00:00Z | waf-1 | 70 | 70 | 0 | 15 | 8.2 | 3 | 4.8 | UP |
| 2026-10-05T06:00:00Z | waf-2 | 73 | 73 | 0 | 15 | 7.5 | 1 | 5.6 | UP |
| 2026-10-05T06:05:00Z | waf-1 | 62 | 62 | 0 | 14 | 7.0 | 1 | 4.7 | UP |
| 2026-10-05T06:05:00Z | waf-2 | 62 | 62 | 0 | 16 | 6.7 | 1 | 5.4 | UP |
| 2026-10-05T06:10:00Z | waf-1 | 68 | 68 | 0 | 18 | 9.0 | 0 | 4.8 | UP |
| 2026-10-05T06:10:00Z | waf-2 | 63 | 63 | 0 | 16 | 6.6 | 1 | 5.4 | UP |
| 2026-10-05T06:15:00Z | waf-1 | 63 | 63 | 0 | 13 | 10.4 | 1 | 4.7 | UP |
| 2026-10-05T06:15:00Z | waf-2 | 75 | 75 | 0 | 17 | 10.5 | 1 | 5.7 | UP |
| 2026-10-05T06:20:00Z | waf-1 | 74 | 74 | 0 | 18 | 8.1 | 3 | 4.8 | UP |
| 2026-10-05T06:20:00Z | waf-2 | 64 | 64 | 0 | 14 | 10.8 | 1 | 5.4 | UP |
| 2026-10-05T06:25:00Z | waf-1 | 70 | 70 | 0 | 16 | 6.7 | 2 | 4.8 | UP |
| 2026-10-05T06:25:00Z | waf-2 | 73 | 73 | 0 | 16 | 10.5 | 1 | 5.6 | UP |
| 2026-10-05T06:30:00Z | waf-1 | 69 | 69 | 0 | 14 | 6.6 | 0 | 4.8 | UP |
| 2026-10-05T06:30:00Z | waf-2 | 64 | 64 | 4 | 13 | 6.5 | 2 | 5.4 | UP |
| 2026-10-05T06:35:00Z | waf-1 | 77 | 77 | 0 | 18 | 9.8 | 1 | 4.9 | UP |
| 2026-10-05T06:35:00Z | waf-2 | 61 | 61 | 0 | 16 | 8.7 | 3 | 5.4 | UP |
| 2026-10-05T06:40:00Z | waf-1 | 73 | 73 | 0 | 16 | 6.8 | 3 | 4.8 | UP |
| 2026-10-05T06:40:00Z | waf-2 | 69 | 69 | 0 | 16 | 8.2 | 1 | 5.5 | UP |
| 2026-10-05T06:45:00Z | waf-1 | 67 | 67 | 0 | 14 | 8.4 | 3 | 4.7 | UP |
| 2026-10-05T06:45:00Z | waf-2 | 74 | 74 | 0 | 17 | 11.0 | 3 | 5.6 | UP |
| 2026-10-05T06:50:00Z | waf-1 | 76 | 76 | 0 | 18 | 6.7 | 0 | 4.8 | UP |
| 2026-10-05T06:50:00Z | waf-2 | 61 | 61 | 0 | 14 | 6.8 | 3 | 5.4 | UP |
| 2026-10-05T06:55:00Z | waf-1 | 74 | 74 | 0 | 16 | 10.8 | 3 | 4.8 | UP |
| 2026-10-05T06:55:00Z | waf-2 | 65 | 65 | 0 | 15 | 7.7 | 2 | 5.4 | UP |
| 2026-10-05T07:00:00Z | waf-1 | 71 | 71 | 0 | 16 | 10.9 | 2 | 4.8 | UP |
| 2026-10-05T07:00:00Z | waf-2 | 68 | 68 | 0 | 16 | 11.4 | 2 | 5.5 | UP |
| 2026-10-05T07:05:00Z | waf-1 | 67 | 67 | 4 | 14 | 10.1 | 0 | 4.7 | UP |
| 2026-10-05T07:05:00Z | waf-2 | 69 | 69 | 0 | 17 | 6.6 | 1 | 5.5 | UP |
| 2026-10-05T07:10:00Z | waf-1 | 64 | 64 | 0 | 17 | 9.6 | 2 | 4.7 | UP |
| 2026-10-05T07:10:00Z | waf-2 | 71 | 71 | 0 | 17 | 7.3 | 0 | 5.6 | UP |
| 2026-10-05T07:15:00Z | waf-1 | 76 | 76 | 0 | 19 | 10.7 | 2 | 4.8 | UP |
| 2026-10-05T07:15:00Z | waf-2 | 77 | 77 | 0 | 19 | 6.5 | 2 | 5.7 | UP |
| 2026-10-05T07:20:00Z | waf-1 | 65 | 65 | 3 | 16 | 10.5 | 2 | 4.7 | UP |
| 2026-10-05T07:20:00Z | waf-2 | 72 | 72 | 0 | 19 | 11.1 | 1 | 5.6 | UP |
| 2026-10-05T07:25:00Z | waf-1 | 73 | 73 | 0 | 16 | 6.9 | 3 | 4.8 | UP |

… (4,117 more rows in the original file)

## web-1\_access.log

[Open the file](inputs/web-1_access.log) · log, 1.2 MB

```
10.20.1.12 [05/Oct/2026:05:37:45 -0500] "POST /cart/items?sku=SUTURE-PDS-30-36&qty=5 HTTP/1.1" 200 328 rt=0.288 rid=ed34824952c2 sid=b39b4dc062c8d9eac6765df54fc1b628 xff="71.147.18.72" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.12 [05/Oct/2026:05:39:28 -0500] "GET /orders/confirm/SO-1182039 HTTP/1.1" 200 8432 rt=0.184 rid=9605c73e0c87 sid=b39b4dc062c8d9eac6765df54fc1b628 xff="71.147.18.72" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.11 [05/Oct/2026:06:16:08 -0500] "POST /login HTTP/1.1" 302 408 rt=0.336 rid=2f97e23a36c5 sid=- xff="75.139.84.33" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:156.0) Gecko/20100101 Firefox/156.0"
10.20.1.11 [05/Oct/2026:06:16:39 -0500] "GET /account HTTP/1.1" 200 14421 rt=0.166 rid=a0ae44309c22 sid=ac3169195c0b4cc336d31e9a10a93e81 xff="75.139.84.33" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:156.0) Gecko/20100101 Firefox/156.0"
10.20.1.11 [05/Oct/2026:06:18:44 -0500] "POST /orders/submit HTTP/1.1" 302 410 rt=0.170 rid=f435923fa3b8 sid=ac3169195c0b4cc336d31e9a10a93e81 xff="75.139.84.33" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:156.0) Gecko/20100101 Firefox/156.0"
10.20.1.12 [05/Oct/2026:06:39:38 -0500] "POST /cart/items?sku=CEFAZOLIN-1G-25&qty=5 HTTP/1.1" 200 339 rt=0.156 rid=b47f79047000 sid=6f3f868137fb21e38c01845e0fcb6c5d xff="99.140.172.90" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36"
10.20.1.12 [05/Oct/2026:06:41:57 -0500] "POST /cart/items?sku=SUTURE-PDS-30-36&qty=2 HTTP/1.1" 200 589 rt=0.433 rid=9ab145af6469 sid=6f3f868137fb21e38c01845e0fcb6c5d xff="99.140.172.90" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36"
10.20.1.12 [05/Oct/2026:06:42:17 -0500] "POST /orders/submit HTTP/1.1" 302 410 rt=0.271 rid=e90b94a1c667 sid=6f3f868137fb21e38c01845e0fcb6c5d xff="99.140.172.90" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36"
10.20.1.12 [05/Oct/2026:06:42:18 -0500] "GET /orders/confirm/SO-1182041 HTTP/1.1" 200 8249 rt=0.281 rid=6beae9e6a16c sid=6f3f868137fb21e38c01845e0fcb6c5d xff="99.140.172.90" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36"
10.20.1.12 [05/Oct/2026:06:46:11 -0500] "GET /invoices/INV-610523.pdf HTTP/1.1" 200 68528 rt=0.403 rid=f4d28d9abc5e sid=d4a742645dec0a4c791379e95a18f870 xff="96.87.244.23" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36"
10.20.1.11 [05/Oct/2026:06:52:46 -0500] "POST /login HTTP/1.1" 302 403 rt=0.074 rid=9ce9dc4079e5 sid=- xff="23.9.92.110" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.12 [05/Oct/2026:06:53:04 -0500] "GET /account HTTP/1.1" 200 15273 rt=0.429 rid=79e39bfb163b sid=f7327471523c398b2f6c737a4dc51f08 xff="23.129.160.105" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:156.0) Gecko/20100101 Firefox/156.0"
10.20.1.11 [05/Oct/2026:06:53:10 -0500] "GET /account HTTP/1.1" 200 12763 rt=0.300 rid=83e6514ada17 sid=b8b636e54d592ad8153bcd70382dc70c xff="23.9.92.110" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.12 [05/Oct/2026:06:54:20 -0500] "GET /account/orders HTTP/1.1" 200 37629 rt=0.032 rid=3ff9abf2ef58 sid=f7327471523c398b2f6c737a4dc51f08 xff="23.129.160.105" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:156.0) Gecko/20100101 Firefox/156.0"
10.20.1.11 [05/Oct/2026:06:55:01 -0500] "GET /invoices/INV-610376.pdf HTTP/1.1" 200 151163 rt=0.190 rid=e3591a380835 sid=b8b636e54d592ad8153bcd70382dc70c xff="23.9.92.110" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.11 [05/Oct/2026:06:57:00 -0500] "GET /invoices/INV-607084.pdf HTTP/1.1" 200 83674 rt=0.415 rid=46177667698f sid=b8b636e54d592ad8153bcd70382dc70c xff="23.9.92.110" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.11 [05/Oct/2026:06:58:40 -0500] "GET /account/orders HTTP/1.1" 200 29291 rt=0.133 rid=9751d03e391d sid=b8b636e54d592ad8153bcd70382dc70c xff="23.9.92.110" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.12 [05/Oct/2026:07:09:45 -0500] "GET /orders/confirm/SO-1182044 HTTP/1.1" 200 8520 rt=0.134 rid=fee7f94b949b sid=d1e297042803335e7998eaf3907fa3dc xff="99.69.80.151" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36"
10.20.1.12 [05/Oct/2026:07:11:49 -0500] "GET /invoices/INV-606874.pdf HTTP/1.1" 200 57889 rt=0.313 rid=99dacc21a209 sid=d1e297042803335e7998eaf3907fa3dc xff="99.69.80.151" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36"
10.20.1.12 [05/Oct/2026:07:14:02 -0500] "POST /cart/items?sku=GABAPENTIN-300MG-500CT&qty=1 HTTP/1.1" 200 653 rt=0.070 rid=643a8fca3037 sid=d1e297042803335e7998eaf3907fa3dc xff="99.69.80.151" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36"
10.20.1.12 [05/Oct/2026:07:14:14 -0500] "POST /cart/items?sku=HEARTGUARD-ALT-50LB-12&qty=1 HTTP/1.1" 200 694 rt=0.181 rid=bcda0563201f sid=d1e297042803335e7998eaf3907fa3dc xff="99.69.80.151" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36"
10.20.1.12 [05/Oct/2026:07:14:25 -0500] "POST /login HTTP/1.1" 302 414 rt=0.173 rid=4e334c0e227b sid=- xff="70.247.190.141" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.12 [05/Oct/2026:07:14:53 -0500] "GET /account HTTP/1.1" 200 13393 rt=0.421 rid=7fd26524022a sid=c02d8f1d588c4e9d79b908a259ba35a9 xff="70.247.190.141" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.12 [05/Oct/2026:07:16:14 -0500] "POST /cart/items?sku=MAROPITANT-10MG-20ML&qty=2 HTTP/1.1" 200 346 rt=0.258 rid=078074f6f374 sid=c02d8f1d588c4e9d79b908a259ba35a9 xff="70.247.190.141" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.11 [05/Oct/2026:07:16:45 -0500] "POST /login HTTP/1.1" 302 417 rt=0.259 rid=956cf69a0ea3 sid=- xff="69.114.237.203" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.12 [05/Oct/2026:07:17:35 -0500] "POST /login HTTP/1.1" 302 415 rt=0.114 rid=8bb04de84052 sid=- xff="173.15.189.117" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36"
10.20.1.11 [05/Oct/2026:07:17:38 -0500] "GET /account HTTP/1.1" 200 15880 rt=0.213 rid=ab57d0baf8c4 sid=e2377909ab42315ab9695e81c2e09a7c xff="69.114.237.203" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.11 [05/Oct/2026:07:17:56 -0500] "POST /cart/items?sku=HEARTGUARD-ALT-50LB-12&qty=10 HTTP/1.1" 200 353 rt=0.096 rid=12ccaa470dcb sid=e2377909ab42315ab9695e81c2e09a7c xff="69.114.237.203" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.12 [05/Oct/2026:07:18:15 -0500] "GET /account HTTP/1.1" 200 14402 rt=0.320 rid=18a459d5f71d sid=73f5fa62c1256de93c69b998caf2181e xff="173.15.189.117" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36"
10.20.1.12 [05/Oct/2026:07:21:08 -0500] "POST /orders/submit HTTP/1.1" 302 410 rt=0.032 rid=6cbf7044b422 sid=73f5fa62c1256de93c69b998caf2181e xff="173.15.189.117" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36"
10.20.1.12 [05/Oct/2026:07:21:44 -0500] "POST /orders/submit HTTP/1.1" 302 410 rt=0.193 rid=80ca3295673e sid=c02d8f1d588c4e9d79b908a259ba35a9 xff="70.247.190.141" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.12 [05/Oct/2026:07:21:45 -0500] "GET /orders/confirm/SO-1182050 HTTP/1.1" 200 8377 rt=0.168 rid=00f0672871f4 sid=c02d8f1d588c4e9d79b908a259ba35a9 xff="70.247.190.141" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.11 [05/Oct/2026:07:30:43 -0500] "POST /login HTTP/1.1" 200 4925 rt=0.177 rid=f7864479d181 sid=- xff="24.199.70.123" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36"
10.20.1.11 [05/Oct/2026:07:30:58 -0500] "POST /login HTTP/1.1" 302 402 rt=0.399 rid=ecf1ffb88df5 sid=- xff="24.199.70.123" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36"
10.20.1.12 [05/Oct/2026:07:36:20 -0500] "GET /account HTTP/1.1" 200 12964 rt=0.319 rid=0e38999d5711 sid=bc63163f7427680873436f870e95e7e6 xff="23.93.57.209" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36"
10.20.1.11 [05/Oct/2026:07:36:35 -0500] "POST /cart/items?sku=EUTH-SOLN-100ML&qty=1 HTTP/1.1" 200 524 rt=0.422 rid=63212f4ef8b3 sid=001a44f9bba6522ed479244bcc8d3580 xff="24.199.70.123" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36"
10.20.1.12 [05/Oct/2026:07:36:53 -0500] "POST /cart/items?sku=LRS-1000ML-12&qty=2 HTTP/1.1" 200 551 rt=0.335 rid=44fcfb570d99 sid=bc63163f7427680873436f870e95e7e6 xff="23.93.57.209" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36"
10.20.1.11 [05/Oct/2026:07:38:19 -0500] "GET /account/orders HTTP/1.1" 200 40346 rt=0.152 rid=3b6dc73f668a sid=001a44f9bba6522ed479244bcc8d3580 xff="24.199.70.123" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36"
10.20.1.12 [05/Oct/2026:07:39:29 -0500] "POST /orders/submit HTTP/1.1" 302 410 rt=0.294 rid=fd611f23c32a sid=bc63163f7427680873436f870e95e7e6 xff="23.93.57.209" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36"
10.20.1.12 [05/Oct/2026:07:39:30 -0500] "GET /orders/confirm/SO-1182054 HTTP/1.1" 200 8530 rt=0.394 rid=a9742c3e6f11 sid=bc63163f7427680873436f870e95e7e6 xff="23.93.57.209" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36"
10.20.1.11 [05/Oct/2026:07:42:27 -0500] "POST /orders/submit HTTP/1.1" 302 410 rt=0.074 rid=95d547ed7ba2 sid=6070177b9696726f9cdeb10814916f01 xff="206.51.17.211" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.11 [05/Oct/2026:07:42:28 -0500] "GET /orders/confirm/SO-1182057 HTTP/1.1" 200 9087 rt=0.199 rid=857ed8e2d49a sid=6070177b9696726f9cdeb10814916f01 xff="206.51.17.211" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"

… (the rest is in the original file)
```

## web-2\_access.log

[Open the file](inputs/web-2_access.log) · log, 1.2 MB

```
10.20.1.12 [05/Oct/2026:05:36:00 -0500] "POST /login HTTP/1.1" 302 407 rt=0.074 rid=5010fdbc4fd8 sid=- xff="71.147.18.72" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.12 [05/Oct/2026:05:36:25 -0500] "GET /account HTTP/1.1" 200 14533 rt=0.444 rid=0f7891cd986b sid=b39b4dc062c8d9eac6765df54fc1b628 xff="71.147.18.72" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.12 [05/Oct/2026:05:39:27 -0500] "POST /orders/submit HTTP/1.1" 302 410 rt=0.430 rid=b802933ae289 sid=b39b4dc062c8d9eac6765df54fc1b628 xff="71.147.18.72" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.11 [05/Oct/2026:06:17:51 -0500] "POST /cart/items?sku=SUTURE-PDS-30-36&qty=1 HTTP/1.1" 200 432 rt=0.390 rid=b50d05642a70 sid=ac3169195c0b4cc336d31e9a10a93e81 xff="75.139.84.33" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:156.0) Gecko/20100101 Firefox/156.0"
10.20.1.11 [05/Oct/2026:06:18:13 -0500] "POST /cart/items?sku=MAROPITANT-10MG-20ML&qty=4 HTTP/1.1" 200 396 rt=0.209 rid=3af17430a169 sid=ac3169195c0b4cc336d31e9a10a93e81 xff="75.139.84.33" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:156.0) Gecko/20100101 Firefox/156.0"
10.20.1.11 [05/Oct/2026:06:18:45 -0500] "GET /orders/confirm/SO-1182040 HTTP/1.1" 200 8411 rt=0.380 rid=4fd52dbe66b0 sid=ac3169195c0b4cc336d31e9a10a93e81 xff="75.139.84.33" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:156.0) Gecko/20100101 Firefox/156.0"
10.20.1.12 [05/Oct/2026:06:37:23 -0500] "POST /login HTTP/1.1" 302 414 rt=0.274 rid=6d42d1f22a1a sid=- xff="99.140.172.90" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36"
10.20.1.12 [05/Oct/2026:06:37:58 -0500] "GET /account HTTP/1.1" 200 15792 rt=0.203 rid=75ca646dcd0a sid=6f3f868137fb21e38c01845e0fcb6c5d xff="99.140.172.90" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36"
10.20.1.12 [05/Oct/2026:06:39:55 -0500] "POST /cart/items?sku=MAROPITANT-10MG-20ML&qty=4 HTTP/1.1" 200 326 rt=0.306 rid=c0a62f50d8d3 sid=6f3f868137fb21e38c01845e0fcb6c5d xff="99.140.172.90" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36"
10.20.1.12 [05/Oct/2026:06:45:14 -0500] "POST /login HTTP/1.1" 302 416 rt=0.190 rid=1bd3410b8532 sid=- xff="96.87.244.23" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36"
10.20.1.12 [05/Oct/2026:06:45:36 -0500] "GET /account HTTP/1.1" 200 12063 rt=0.130 rid=9d3e41915318 sid=d4a742645dec0a4c791379e95a18f870 xff="96.87.244.23" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36"
10.20.1.12 [05/Oct/2026:06:52:27 -0500] "POST /login HTTP/1.1" 302 404 rt=0.047 rid=d1dba38d413d sid=- xff="23.129.160.105" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:156.0) Gecko/20100101 Firefox/156.0"
10.20.1.12 [05/Oct/2026:06:57:11 -0500] "GET /account/orders HTTP/1.1" 200 46367 rt=0.258 rid=b36ddc8648b6 sid=f7327471523c398b2f6c737a4dc51f08 xff="23.129.160.105" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:156.0) Gecko/20100101 Firefox/156.0"
10.20.1.12 [05/Oct/2026:07:06:48 -0500] "POST /login HTTP/1.1" 302 407 rt=0.331 rid=d92dea46abbe sid=- xff="99.69.80.151" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36"
10.20.1.12 [05/Oct/2026:07:07:15 -0500] "GET /account HTTP/1.1" 200 12467 rt=0.126 rid=eee398c2e62a sid=d1e297042803335e7998eaf3907fa3dc xff="99.69.80.151" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36"
10.20.1.12 [05/Oct/2026:07:07:50 -0500] "POST /cart/items?sku=NEXGARD-ALT-28LB-6CT&qty=4 HTTP/1.1" 200 640 rt=0.322 rid=10b844352d24 sid=d1e297042803335e7998eaf3907fa3dc xff="99.69.80.151" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36"
10.20.1.12 [05/Oct/2026:07:09:44 -0500] "POST /orders/submit HTTP/1.1" 302 410 rt=0.288 rid=47798839c6c2 sid=d1e297042803335e7998eaf3907fa3dc xff="99.69.80.151" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36"
10.20.1.12 [05/Oct/2026:07:12:59 -0500] "POST /cart/items?sku=NEXGARD-ALT-28LB-6CT&qty=1 HTTP/1.1" 200 432 rt=0.299 rid=a19f3bd31ef8 sid=d1e297042803335e7998eaf3907fa3dc xff="99.69.80.151" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36"
10.20.1.11 [05/Oct/2026:07:17:17 -0500] "POST /login/mfa HTTP/1.1" 302 405 rt=0.190 rid=378d3b1003a6 sid=- xff="69.114.237.203" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.12 [05/Oct/2026:07:18:32 -0500] "POST /cart/items?sku=NEXGARD-ALT-28LB-6CT&qty=1 HTTP/1.1" 200 439 rt=0.408 rid=0494d1ac74f2 sid=c02d8f1d588c4e9d79b908a259ba35a9 xff="70.247.190.141" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.11 [05/Oct/2026:07:19:02 -0500] "POST /orders/submit HTTP/1.1" 302 410 rt=0.407 rid=65b1a525611a sid=e2377909ab42315ab9695e81c2e09a7c xff="69.114.237.203" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.11 [05/Oct/2026:07:19:03 -0500] "GET /orders/confirm/SO-1182045 HTTP/1.1" 200 9034 rt=0.046 rid=065a6d484c5e sid=e2377909ab42315ab9695e81c2e09a7c xff="69.114.237.203" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.12 [05/Oct/2026:07:19:11 -0500] "POST /cart/items?sku=SURG-GLOVE-75-50PR&qty=2 HTTP/1.1" 200 662 rt=0.132 rid=1f1e88f0b2d4 sid=c02d8f1d588c4e9d79b908a259ba35a9 xff="70.247.190.141" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.12 [05/Oct/2026:07:19:17 -0500] "GET /account/orders HTTP/1.1" 200 19470 rt=0.430 rid=9640ae3ab621 sid=73f5fa62c1256de93c69b998caf2181e xff="173.15.189.117" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36"
10.20.1.12 [05/Oct/2026:07:19:50 -0500] "POST /cart/items?sku=LRS-1000ML-12&qty=3 HTTP/1.1" 200 600 rt=0.178 rid=bbe49c519169 sid=73f5fa62c1256de93c69b998caf2181e xff="173.15.189.117" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36"
10.20.1.12 [05/Oct/2026:07:20:43 -0500] "POST /cart/items?sku=RX-DIET-GI-25LB&qty=2 HTTP/1.1" 200 414 rt=0.438 rid=6dd93fe1d0c0 sid=c02d8f1d588c4e9d79b908a259ba35a9 xff="70.247.190.141" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.12 [05/Oct/2026:07:21:09 -0500] "GET /orders/confirm/SO-1182047 HTTP/1.1" 200 9453 rt=0.108 rid=07bef63f71ff sid=73f5fa62c1256de93c69b998caf2181e xff="173.15.189.117" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36"
10.20.1.11 [05/Oct/2026:07:31:23 -0500] "GET /account HTTP/1.1" 200 13136 rt=0.072 rid=dd3ad4c0b21d sid=001a44f9bba6522ed479244bcc8d3580 xff="24.199.70.123" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36"
10.20.1.11 [05/Oct/2026:07:31:49 -0500] "POST /cart/items?sku=NEXGARD-ALT-28LB-6CT&qty=5 HTTP/1.1" 200 389 rt=0.331 rid=f8969ac09b9b sid=001a44f9bba6522ed479244bcc8d3580 xff="24.199.70.123" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36"
10.20.1.11 [05/Oct/2026:07:33:11 -0500] "POST /login HTTP/1.1" 302 414 rt=0.024 rid=f16a0ea0d620 sid=- xff="206.51.17.211" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.11 [05/Oct/2026:07:33:39 -0500] "GET /account HTTP/1.1" 200 13540 rt=0.360 rid=4e0b89dbcc74 sid=6070177b9696726f9cdeb10814916f01 xff="206.51.17.211" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.12 [05/Oct/2026:07:35:24 -0500] "POST /login HTTP/1.1" 302 417 rt=0.139 rid=006b2badcd91 sid=- xff="23.93.57.209" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36"
10.20.1.12 [05/Oct/2026:07:35:37 -0500] "POST /login/mfa HTTP/1.1" 302 404 rt=0.186 rid=b20dda1a5752 sid=- xff="23.93.57.209" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36"
10.20.1.11 [05/Oct/2026:07:35:50 -0500] "GET /account/orders HTTP/1.1" 200 32594 rt=0.024 rid=f867ee2dd13a sid=6070177b9696726f9cdeb10814916f01 xff="206.51.17.211" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.11 [05/Oct/2026:07:37:44 -0500] "POST /orders/submit HTTP/1.1" 302 410 rt=0.094 rid=756459adda4c sid=001a44f9bba6522ed479244bcc8d3580 xff="24.199.70.123" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36"
10.20.1.11 [05/Oct/2026:07:37:45 -0500] "GET /orders/confirm/SO-1182053 HTTP/1.1" 200 9798 rt=0.443 rid=7529211affb7 sid=001a44f9bba6522ed479244bcc8d3580 xff="24.199.70.123" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36"
10.20.1.11 [05/Oct/2026:07:38:00 -0500] "POST /login HTTP/1.1" 302 418 rt=0.411 rid=52cb9f2a3e6d sid=- xff="74.202.118.30" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:156.0) Gecko/20100101 Firefox/156.0"
10.20.1.11 [05/Oct/2026:07:38:12 -0500] "GET /account/shipto/edit HTTP/1.1" 200 6120 rt=0.223 rid=27f89fc103b1 sid=6070177b9696726f9cdeb10814916f01 xff="206.51.17.211" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.12 [05/Oct/2026:07:38:13 -0500] "POST /cart/items?sku=VACC-DAPPV-25DS&qty=3 HTTP/1.1" 200 644 rt=0.373 rid=4121d29f8d3d sid=bc63163f7427680873436f870e95e7e6 xff="23.93.57.209" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36"
10.20.1.11 [05/Oct/2026:07:38:23 -0500] "POST /login/mfa HTTP/1.1" 302 404 rt=0.443 rid=e478a625d57f sid=- xff="74.202.118.30" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:156.0) Gecko/20100101 Firefox/156.0"
10.20.1.11 [05/Oct/2026:07:38:45 -0500] "POST /cart/items?sku=SUTURE-PDS-30-36&qty=1 HTTP/1.1" 200 391 rt=0.095 rid=9b0da7d08ee2 sid=6070177b9696726f9cdeb10814916f01 xff="206.51.17.211" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.11 [05/Oct/2026:07:39:00 -0500] "POST /account/shipto HTTP/1.1" 302 410 rt=0.381 rid=e25d5643aff0 sid=6070177b9696726f9cdeb10814916f01 xff="206.51.17.211" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"
10.20.1.11 [05/Oct/2026:07:39:35 -0500] "POST /cart/items?sku=FLURALANER-500MG-10CT&qty=10 HTTP/1.1" 200 525 rt=0.249 rid=8c6759178e26 sid=6070177b9696726f9cdeb10814916f01 xff="206.51.17.211" ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0"

… (the rest is in the original file)
```
