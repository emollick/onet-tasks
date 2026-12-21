# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Jack\_Rice\_DNS\_info.eml

[Open the file](inputs/Jack_Rice_DNS_info.eml) · email, 2 KB

```
From: Jack Rice <jrice@midplainsnetwork.com>
To: Glenda Mendoza <glenda@shoemakerislandauction.com>
Date: Mon, 10 Aug 2026 11:38:05 -0500
Subject: Re: DNS copy and how to send changes

Glenda,

Zone file for shoemakerislandauction.com is attached, exported this morning. That is everything we host for you on the DNS side, web and email both.

On the July move: I dropped the A records for the root and www to 300 seconds the week before and switched both to 203.0.113.57 at 6:10 am on the 14th. Nobody has called me about it since. I haven't touched anything else in the zone this year.

How to send me a change, since you asked:

- Put it in writing. For each record I need the name, the type, the old value, the new value and the TTL. If one is being removed, say removed. I key exactly what is written.
- Regular DNS work is done Tuesdays and Thursdays between 5 and 6 pm. I need it by noon the business day before. Covered by your monthly.
- Anything outside that is an emergency change, $185 flat for the visit no matter how many records are in it. I can do those 7 am to 7 pm any weekday, within 4 hours of getting an OK in writing from you or Shirley. You two are the only ones on file who can approve a charge.

One thing to pass along for whoever works on the email side: the SPF record is crowded. I ran it through a checker in May and it uses 9 of the 10 lookups it is allowed, mostly because the LotLedger include calls a string of others. You do need all three services that are in there. LotLedger sends your invoices, Mailchimp does the sale flyers and Microsoft is the office mail.

Jack Rice
Midplains Network Services, Hastings
402-555-0118

Attachment: shoemakerislandauction.com.zone.txt
```

## Larkmere\_Managed\_Hosting\_Agreement\_2026.pdf

[Open the file](inputs/Larkmere_Managed_Hosting_Agreement_2026.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
LARKMERE HOSTING
Larkmere Hosting, Inc.  |  Sioux Falls, SD  |  larkmerehosting.com
Managed Hosting Agreement, rev. 2026-01  |  Account LM-20711
Page 1
Managed Hosting Agreement and Service Schedule
Between Larkmere Hosting, Inc. ("Larkmere") and Shoemaker Island Auction Company, Grand Island, Nebraska
("Customer"). Account LM-20711. Revision 2026-01, effective January 1, 2026. Renews month to month.
1. Service
1.1 Larkmere supplies and runs the server, operating system, web server, PHP, database server, TLS certificates
and backups for the plan shown in Schedule A. Customer supplies and maintains the website, its themes and its
plugins.
1.2 Larkmere keeps root access. Customer has SFTP access to site files, the database through the panel, and
read-only access to server configuration and logs. Changes to server configuration, services, scheduled jobs and
certificates are made by Larkmere on request.
1.3 Customer is responsible for DNS unless Larkmere is the DNS provider of record.
2. Contacts and authority
2.1 The technical contact may open and manage support requests of any severity, including requests about
backups, certificates and retired servers. Only the billing contact may change plan, accept a term or approve a
charge.
3. Backups and snapshots
3.1 Gen-4 servers are backed up by image snapshot once a day at the storage layer. Snapshots are taken on
every plan. The default start time is 00:00 UTC. They do not appear in the server's own scheduled jobs.
3.2 Customer may ask for a different start time on any plan at no charge. Larkmere needs one full business day to
move a server to another snapshot group. A single night's snapshot can be skipped on request of the technical
contact.
4. Plan changes
4.1 A change of plan is carried out by building a new server and copying the site to it. New IPv4 and IPv6
addresses are assigned. The steps in the Migration Notice apply again, including the Customer's DNS changes.
4.2 Plans taken on a 12-month term may not be reduced during the term. The balance of the term is due on early
cancellation.
5. Support
Severity
Meaning
First response
How to open
1
Production site is down, or Customer data
is being lost or is about to be
1 hour, all day, every
day
Email urgent@larkmerehosting.com. Put the
ticket number and "Severity 1" in the subject
and give a phone number that will be
answered.
2
Site is up but a main function is failing or
badly slowed
4 business hours
New ticket marked Severity 2
3
Everything else, and all replies on an
existing ticket
Next business day
Reply on the ticket, or
support@larkmerehosting.com
5.1 Business hours are 8 am to 6 pm Central, Monday to Friday.
5.2 One message may cover more than one request. Larkmere works the message at the severity of its most
serious item.
6. Maintenance
6.1 "Scheduled Maintenance" is work announced on the status page at least 72 hours ahead and carried out
between 05:00 and 10:00 UTC. Daily snapshots are part of normal service and are not Scheduled Maintenance.

--- page 2 of 2 ---
LARKMERE HOSTING
Larkmere Hosting, Inc.  |  Sioux Falls, SD  |  larkmerehosting.com
Managed Hosting Agreement, rev. 2026-01  |  Account LM-20711
Page 2
7. Service level and credits
7.1 Larkmere commits to Availability of 99.9% in each calendar month. Availability is (total minutes in the month
less Unavailable Minutes) divided by total minutes in the month.
7.2 "Unavailable Minutes" are counted in clock five-minute periods (:00, :05, :10 and so on). All five minutes of a
period count when half or more of the HTTP requests reaching the server in that period received a 5xx response. A
period in which fewer than half did so does not count.
7.3 Not counted: (a) Scheduled Maintenance; (b) faults in the website, themes or plugins supplied by Customer; (c)
faults in DNS not run by Larkmere; (d) suspension for non-payment or abuse.
Availability in the month
Credit, as a share of that month's plan fee
99.9% or better
None
99.5% or better, below 99.9%
10%
99.0% or better, below 99.5%
25%
Below 99.0%
50%
7.4 Customer asks for a credit in writing within 30 days of the event, giving the start and end of each period in
UTC. Credits are applied to the next invoice. A request may be included in a support message.
7.5 Credits are the only remedy for a missed service level.
8. Retired servers
8.1 A server replaced in a migration is left running until the deletion time in the Migration Notice. At that time the
server, its disks and its backups are destroyed. They cannot be recovered afterwards.
8.2 Before the deletion time Customer may ask in writing to keep a retired server for up to 30 more days. There is
no charge. Larkmere will confirm in writing.
9. Liability
9.1 Neither party is liable for lost profit or indirect loss. Larkmere's total liability in any twelve months is limited to
the fees paid in the three months before the claim.
10. Ending the agreement
10.1 Either party may end a month-to-month plan on 30 days' written notice. Larkmere will keep a final copy of the
site for 14 days.
Schedule A. Plans (Gen-4)
Managed VPS 2
Managed VPS 4 (current)
Managed VPS 8
Processor cores
2
4
8
Memory
4 GB
8 GB
16 GB
Disk
80 GB
160 GB
320 GB
PHP workers
10
20
40
Storage
Shared block pool
Shared block pool
Shared block pool
Snapshot
Daily
Daily
Daily
Monthly fee, month to month
$79
$139
$319
Monthly fee, 12-month term
$69
$125
$289
Customer is on Managed VPS 4, month to month, at $139.00.
```

## Larkmere\_Migration\_Notice\_MN-2026-0388.pdf

[Open the file](inputs/Larkmere_Migration_Notice_MN-2026-0388.pdf) · PDF, 4 KB

```
LARKMERE HOSTING
Larkmere Hosting, Inc.  |  Sioux Falls, SD  |  larkmerehosting.com
Notice MN-2026-0388, issued June 30, 2026
Page 1
Platform migration notice
Notice: MN-2026-0388    Issued: June 30, 2026    Account: LM-20711, Shoemaker Island Auction Company
Technical contact: Cheyenne Haddad    Billing contact: Glenda Mendoza
We are retiring the Gen-2 servers in our Sioux Falls facility. Your site will be copied to a Gen-4 server on Tuesday,
July 14, 2026. There is no charge and your plan and monthly fee stay the same.
What changes
Item
Retiring server
New server
Hostname
vps-2217
vps-4096
IPv4 address
198.51.100.24
203.0.113.57
IPv6 address
2001:db8:51:22::17
2001:db8:77:40::57
Plan
Managed VPS 4
Managed VPS 4
Operating system
Ubuntu 20.04
Ubuntu 24.04
PHP
8.1
8.3
Storage
Local NVMe in the server
Clustered block storage, shared pool SFD-B
Backup
Weekly file backup, Sundays 08:00 UTC
Daily image snapshot of every server in the pool,
starting 00:00 UTC, kept 14 days
Reverse DNS
Set to your domain
Set to your domain, IPv4 and IPv6
TLS certificate
Let's Encrypt, renewed on the server
Existing certificate and key copied across; renewed on
the server from then on
Timetable (all times UTC)
When
What happens
July 14, 10:30
Final copy of files and database from vps-2217 to vps-4096. Anything written to vps-2217 after this
is not carried over.
July 14, 11:00
vps-4096 is live and ready for traffic.
August 13, 00:00
vps-2217 and its backups are permanently deleted.
Until it is deleted, vps-2217 is left running as it was so that you can check files and compare pages. You can reach
both servers in the panel during that time, and download logs from both.
What you need to do
1. Addresses. We do not manage your DNS. On the morning of July 14, once vps-4096 is live, point every
address record for the site (A, and AAAA if you publish one) to the new server. Lower the time-to-live on those
records a few days ahead so that the change is picked up quickly.
2. Email sent by the site. If your site sends email from your own domain, authorize the new server. Publish this
TXT record:
v=spf1 include:_spf.larkmerehosting.com ~all
The include covers all Gen-4 outbound addresses. (It is published in two parts, _spf-a and
_spf-b.larkmerehosting.com, which it calls in turn.)
3. Check. Browse the site, sign in and place a test order or form entry. Tell us about anything that looks wrong
within 30 days by replying on migration ticket LMH-447002 or writing to support@larkmerehosting.com. Migration
desk hours are 8 am to 6 pm Central, Monday to Friday.
```

## Larkmere\_ticket\_LMH-448213.eml

[Open the file](inputs/Larkmere_ticket_LMH-448213.eml) · email, 3 KB

```
From: Arthur Palmer <arthur.palmer@larkmerehosting.com>
To: Cheyenne Haddad <cheyenne@shoemakerislandauction.com>
Date: Mon, 10 Aug 2026 09:14:22 -0500
Subject: Re: [LMH-448213] Bidding pages timing out Thursday evening

Hi Cheyenne,

I look after your account here and Oscar passed this one to me. You have outgrown Managed VPS 4, which is a nice problem to have!

Managed VPS 8 doubles your processor, memory and PHP workers. On a 12-month term it is $289 a month in place of $139. I can waive the $150 setup fee if you confirm by the end of Friday, August 14. If Glenda says yes by tomorrow we could have you on the new server before your Thursday sale.

Just reply "approved" and I will get it moving. Please note this ticket closes by itself after five days without a reply.

Arthur Palmer
Account Manager, Larkmere Hosting


----- Friday, August 7, 2026, 2:47 PM Central -----
From: Oscar Baker, Support
To: Cheyenne Haddad

Hi Cheyenne,

Thanks for your patience. I went through vps-4096 and found the following. Times are UTC, as all our systems run on UTC.

- The PHP log has "server reached pm.max_children setting (20)" from 2026-08-07 00:01 to 00:52, and the same on 2026-07-24 from 00:02 to 00:42. All 20 workers were busy, so new requests waited and timed out at 60 seconds. That is the 504 page your bidders saw.
- Your BidFlow plugin was updated to 4.2 on July 20, three days before the first event. Since then each open lot page asks the server for the current price every 3 seconds. It used to be every 10 seconds. That is a lot of extra requests.
- CPU steal is under 1.5%, so you are not being crowded by another customer.
- You asked if anything else runs at that time. I checked cron on the server and nothing is scheduled then.
- Our uptime probe of your home page shows 100% for July and for August to date.

So this is load from the plugin on the plan you have. You can change the plugin or move to a plan with more PHP workers. I have asked Arthur to send you the numbers.

Oscar Baker
Support, Larkmere Hosting


----- Friday, August 7, 2026, 8:05 AM Central -----
From: Cheyenne Haddad
To: Support

Reopening this. It happened again last night during our close, from 7:00 until about 7:50. Lot pages would spin and then give a 504. Same as July 23. Our August 1 sale was fine. Is something else running on the server at that hour? Our next close is Thursday, August 13, starting at 7:00 pm.

Cheyenne Haddad
Web and digital design, Shoemaker Island Auction Company
308-555-0142


----- Friday, July 24, 2026, 10:31 AM Central -----
From: Oscar Baker, Support
To: Cheyenne Haddad

Hi Cheyenne,

I restarted PHP and cleared the page cache. The site is loading quickly from here. I'll mark this as solved. Reply if you see it again.

Oscar Baker
Support, Larkmere Hosting


----- Friday, July 24, 2026, 7:52 AM Central -----
From: Cheyenne Haddad
To: Support

Our bidding pages were timing out with a 504 last night between 7:00 and about 7:45 pm Central, right through the close of our sale. It cleared up without us doing anything. Can you look at what happened?

Cheyenne Haddad
Web and digital design, Shoemaker Island Auction Company
308-555-0142
```

## Sales\_and\_calls\_summer\_2026.xlsx

[Open the file](inputs/Sales_and_calls_summer_2026.xlsx) · Excel workbook, 11 KB

**Sheet: Sales**

| Sale | Name | Date | First lot closes (Central) | Lots | Catalog put on site | Hammer total | Consignors paid | Notes |
|---|---|---|---|---|---|---|---|---|
| A26-16 | Hall County consignment, June | 2026-06-25 | 19:00 | 158 | 2026-06-01 | 412650 | Paid 7/10 | Clean close. |
| A26-17 | Ravenna farm retirement | 2026-07-09 | 19:00 | 142 | 2026-06-12 | 687400 | Paid 7/24 | Clean close, finished 7:44. |
| A26-18 | Shop tools and shed items | 2026-07-18 | 10:00 | 96 | 2026-06-24 | 58925 | Paid 7/31 | No trouble with site. One caller re lot 41. |
| A26-19 | Midsummer machinery, online only | 2026-07-23 | 19:00 | 164 | 2026-06-30 | 529300 | Paid 8/7 | Site stalled from 7:00. Extended nothing, let it run. |
| A26-20 | Cairo-Dannebrog machinery consignment | 2026-08-01 | 13:00 | 238 | 2026-07-08 | 1146750 | Due 8/14 | Biggest crowd of the year. No trouble with site. |
| A26-21 | Irrigation and grain handling | 2026-08-06 | 19:00 | 187 | 2026-07-20 | 604200 | Due 8/20 | Site stalled 7:00 to about 7:50. |
| A26-22 | Two-family estate machinery | 2026-08-13 | 19:00 | 171 | 2026-07-10 |   | Due 8/27 | Open for bids now. Closing time is in the printed sale bill and both newspapers. |
| A26-23 | Late summer consignment | 2026-08-22 | 10:00 | 203 | 2026-08-04 |   | Due 9/4 | Open for bids now. |
| A26-24 | September machinery, online only | 2026-09-17 | 19:00 |   |   |   |   | Taking consignments. Nothing closes during State Fair. |

**Sheet: Calls**

| No. | Date | Time | Bidder no. | Phone | Sale | Lot | On what | Their top bid | What they said | What I told them / what we found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-07-15 | 09:20 | 1407 | 308-555-0161 |   |   | iPhone |   | Signed up for a bidder number yesterday afternoon. Phone says no such account. Works on the computer at the elevator. | Told him to use the computer. |
| 2 | 2026-07-17 | 14:05 | 2012 | 308-555-0174 | A26-18 |   |   |   | Wants to know load-out hours. | Given. |
| 3 | 2026-07-18 | 11:32 | 1182 | 308-555-0123 | A26-18 | 41 | iPhone, Verizon | 6200 | Put in 6,200 a few minutes after 10. Page said bid recorded. Sold to someone else for 5,400. | We have no bid from him on lot 41. Nancy checked twice. |
| 4 | 2026-07-21 | 16:44 | 1533 | 308-555-0138 | A26-19 |   | Android |   | No outbid emails since last week. Used to get them right away. Nothing in junk. | Told her to keep the page open. |
| 5 | 2026-07-22 | 08:15 | 1260 | 308-555-0152 | A26-19 |   | Home computer |   | Same, no outbid emails. Gmail. | Same. |
| 6 | 2026-07-23 | 19:09 | 1718 | 308-555-0185 | A26-19 | 31 | Home computer |   | Lot page just spins. | Told him we know. |
| 7 | 2026-07-23 | 19:12 | 1094 | 308-555-0117 | A26-19 | 44 | iPad at home |   | Error 504. | Same. |
| 8 | 2026-07-23 | 19:14 | 2231 | 308-555-0190 | A26-19 | 52 | Home computer | 3800 | Could not get bid in, error page. | Wrote it down. Lot closed before anyone saw it. |
| 9 | 2026-07-23 | 19:26 | 1466 | 308-555-0144 | A26-19 |   |   |   | Site is down. |   |
| 10 | 2026-07-24 | 08:40 | 1651 | 308-555-0129 | A26-19 | 88 | Android, T-Mobile | 14250 | Has an email from us saying YOU WON lot 88. Wants to come and get it. | Clerk sheet has lot 88 sold to 2231 at 12,500. No bid from 1651 on it. Told him Nancy would call. |
| 11 | 2026-07-24 | 09:10 | 1094 | 308-555-0117 | A26-19 | 44 | iPad at home |   | Wants to know if we will rerun the sale. | Passed to Shirley. |
| 12 | 2026-07-27 | 13:20 | 1809 | 308-555-0133 | A26-21 |   | iPhone |   | Tapped the link in the flyer, page not found. Front page shows sales that are over. | Opened fine here on the office wifi. |
| 13 | 2026-07-29 | 10:02 | 1377 | 308-555-0171 | A26-21 |   | Android, T-Mobile |   | Irrigation sale page not found on phone. Found it fine on the library computer. | Told her to use the computer. |
| 14 | 2026-07-30 | 15:48 | 2055 | 308-555-0112 | A26-20 |   |   |   | How do I change my card on file. | Walked her through it. |
| 15 | 2026-08-01 | 14:41 | 1182 | 308-555-0123 | A26-20 | 57 | iPhone, Verizon | 2900 | Says this is the second time. Bid 2,900 at ten after one, page took it. Sold for 2,450. | No bid from him. He is not happy. |
| 16 | 2026-08-03 | 08:12 | 1925 | 308-555-0166 | A26-20 | 133 | Home computer, fiber | 41500 | Grain cart. Bid 38,500 then 41,500 around 1:30, both accepted on screen. Sold for 38,000. | No bids from 1925 in this sale at all. Passed to Shirley. |
| 17 | 2026-08-03 | 09:35 | 1540 | 308-555-0148 | A26-20 | 207 | Android | 7750 | Email says he won lot 207. | Clerk sheet has 207 to another bidder at 7,100. Passed to Nancy. |
| 18 | 2026-08-04 | 11:15 | 1260 | 308-555-0152 | A26-20 |   | Home computer |   | Still no outbid emails. |   |
| 19 | 2026-08-05 | 16:20 | 2140 | 308-555-0157 | A26-21 |   | iPhone |   | Set password but phone will not take it. Computer does. | Reset it again. |
| 20 | 2026-08-06 | 19:05 | 1718 | 308-555-0185 | A26-21 | 12 | Home computer |   | Spinning again. | Told him we know. |
| 21 | 2026-08-06 | 19:08 | 1311 | 308-555-0179 | A26-21 | 20 | Home computer |   | 504. |   |
| 22 | 2026-08-06 | 19:17 | 1846 | 308-555-0135 | A26-21 | 60 | Home computer | 22000 | Pushed bid at 7:13, spun a full minute and then the error page. Lot closed. Sold for 19,250. | Our list shows nothing from him after 6:50. |
| 23 | 2026-08-06 | 19:22 | 1029 | 308-555-0114 | A26-21 |   | Laptop |   | Cannot get in. |   |
| 24 | 2026-08-06 | 19:31 | 2099 | 308-555-0188 | A26-21 | 118 | iPad at home |   | Error page, then it came back, then error page. |   |
| 25 | 2026-08-07 | 09:30 | 1377 | 308-555-0171 | A26-21 |   |   |   | Did not get an email when she was outbid on lot 9. |   |
| 26 | 2026-08-07 | 10:15 | 1466 | 308-555-0144 | A26-21 |   |   |   | When can he pick up lot 140. | Given. |
| 27 | 2026-08-09 | 20:40 | 1288 | 308-555-0126 | A26-22 | 23 | iPhone, Verizon | 9000 | Left message. He is high bidder at 9,000 on his phone, but wife looked on her laptop and it says 6,500 and not him. Which is right? | Not called back yet. |
| 28 | 2026-08-10 | 08:55 | 1702 | 308-555-0159 | A26-23 |   | Android |   | Page not found for the August 22 sale. | Opened fine here. |

**Sheet: Bid page codes**

| Code in server log | What BidFlow means by it (from the plugin manual, p. 41) |
|---|---|
| 200 | Bid recorded |
| 401 | Not signed in, bid not recorded |
| 409 | Bid too low, not recorded |
| 410 | Lot already closed, bid not recorded |
| 504 | No answer from PHP within 60 seconds, bid not recorded |
| Lots close four a minute in order, starting with lot 1. BidFlow emails the winner of each lot when it closes. |   |

## shoemakerislandauction.com.zone.txt

[Open the file](inputs/shoemakerislandauction.com.zone.txt) · text, 2 KB

```
; Zone: shoemakerislandauction.com
; Exported 2026-08-10 11:21 CDT from ns1.midplainsnetwork.com  (jrice)
$ORIGIN shoemakerislandauction.com.
$TTL 3600
@               3600    IN  SOA     ns1.midplainsnetwork.com. hostmaster.midplainsnetwork.com. (
                                    2026071401 ; serial
                                    7200       ; refresh
                                    900        ; retry
                                    1209600    ; expire
                                    900 )      ; negative cache
@               86400   IN  NS      ns1.midplainsnetwork.com.
@               86400   IN  NS      ns2.midplainsnetwork.com.

; web
@               300     IN  A       203.0.113.57
@               86400   IN  AAAA    2001:db8:51:22::17
www             300     IN  A       203.0.113.57
www             86400   IN  AAAA    2001:db8:51:22::17
@               3600    IN  CAA     0 issue "letsencrypt.org"
@               3600    IN  CAA     0 iodef "mailto:glenda@shoemakerislandauction.com"

; email
@               3600    IN  MX      0 shoemakerislandauction-com.mail.protection.outlook.com.
autodiscover    3600    IN  CNAME   autodiscover.outlook.com.
@               3600    IN  TXT     "v=spf1 ip4:198.51.100.24 ip6:2001:db8:51:22::17 include:spf.protection.outlook.com include:servers.mcsv.net include:_spf.lotledgermail.com -all"
_dmarc          3600    IN  TXT     "v=DMARC1; p=quarantine; rua=mailto:glenda@shoemakerislandauction.com; aspf=r; adkim=r"
selector1._domainkey 3600 IN CNAME  selector1-shoemakerislandauction-com._domainkey.shoemakerisland.onmicrosoft.com.
selector2._domainkey 3600 IN CNAME  selector2-shoemakerislandauction-com._domainkey.shoemakerisland.onmicrosoft.com.
k2._domainkey   3600    IN  CNAME   dkim2.mcsv.net.
k3._domainkey   3600    IN  CNAME   dkim3.mcsv.net.
ll1._domainkey  3600    IN  CNAME   ll1.dkim.lotledgermail.com.

; office and other
office          3600    IN  A       192.0.2.66
vpn             3600    IN  A       192.0.2.67
invoices        3600    IN  CNAME   pay.lotledgermail.com.
@               3600    IN  TXT     "google-site-verification=Qm1xH0v7Zc2tYw9eRkP4uLs8aNfB3jDg6iXoTqVb5Ew"
@               3600    IN  TXT     "MS=ms58120746"
```

## vps-2217\_access.log

[Open the file](inputs/vps-2217_access.log) · log, 1.7 MB

```
2600:387:a:804:bec0:1af6:5c48:fe2f - - [14/Jul/2026:11:12:26 +0000] "GET / HTTP/2.0" 200 16736 "https://www.google.com/" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1"
2600:387:a:804:bec0:1af6:5c48:fe2f - - [14/Jul/2026:11:12:50 +0000] "GET /auction/a26-19 HTTP/2.0" 200 18830 "https://www.shoemakerislandauction.com/" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1"
2600:387:a:804:bec0:1af6:5c48:fe2f - - [14/Jul/2026:11:12:58 +0000] "GET /auction/a26-19/lot/126 HTTP/2.0" 200 39917 "https://www.shoemakerislandauction.com/auction/a26-19" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1"
34.236.152.61 - - [14/Jul/2026:11:14:21 +0000] "GET /.git/config HTTP/1.1" 404 520 "-" "-"
2607:fb90:359d:3d9f:9612:f847:454b:ebc5 - - [14/Jul/2026:11:26:44 +0000] "GET / HTTP/2.0" 200 38673 "https://m.facebook.com/" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1"
2607:fb90:359d:3d9f:9612:f847:454b:ebc5 - - [14/Jul/2026:11:26:54 +0000] "GET /auction/a26-19 HTTP/2.0" 200 25994 "https://www.shoemakerislandauction.com/" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1"
2607:fb90:359d:3d9f:9612:f847:454b:ebc5 - - [14/Jul/2026:11:27:46 +0000] "GET /auction/a26-19/lot/53 HTTP/2.0" 200 40710 "https://www.shoemakerislandauction.com/auction/a26-19" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1"
2607:fb90:359d:3d9f:9612:f847:454b:ebc5 - - [14/Jul/2026:11:27:57 +0000] "GET /auction/a26-19/lot/71 HTTP/2.0" 200 20454 "https://www.shoemakerislandauction.com/auction/a26-19" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1"
50.54.28.65 - - [14/Jul/2026:11:48:29 +0000] "GET /.env HTTP/1.1" 404 191 "-" "-"
2600:1014:b96b:bea9:60ae:3ad0:7743:7e97 - - [14/Jul/2026:12:28:35 +0000] "GET / HTTP/2.0" 200 31286 "https://m.facebook.com/" "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Mobile Safari/537.36"
2600:1014:b96b:bea9:60ae:3ad0:7743:7e97 - - [14/Jul/2026:12:28:56 +0000] "GET /auction/a26-18 HTTP/2.0" 200 41133 "https://www.shoemakerislandauction.com/" "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Mobile Safari/537.36"
2600:1014:b96b:bea9:60ae:3ad0:7743:7e97 - - [14/Jul/2026:12:29:06 +0000] "GET /auction/a26-18/lot/62 HTTP/2.0" 200 25305 "https://www.shoemakerislandauction.com/auction/a26-18" "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Mobile Safari/537.36"
2600:1014:b96b:bea9:60ae:3ad0:7743:7e97 - - [14/Jul/2026:12:29:52 +0000] "GET /auction/a26-18/lot/72 HTTP/2.0" 200 31732 "https://www.shoemakerislandauction.com/auction/a26-18" "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Mobile Safari/537.36"
2600:1014:b4b9:3a86:487b:6846:3002:41bc - - [14/Jul/2026:12:49:11 +0000] "GET / HTTP/2.0" 200 15468 "https://www.google.com/" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1"
2600:1014:b4b9:3a86:487b:6846:3002:41bc - - [14/Jul/2026:12:49:23 +0000] "GET /results HTTP/2.0" 200 23608 "https://www.shoemakerislandauction.com/" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1"
2600:387:3:f05:e709:bf8b:ea91:dd9a - - [14/Jul/2026:12:54:44 +0000] "GET / HTTP/2.0" 200 24089 "https://www.google.com/" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1"
2600:387:3:f05:e709:bf8b:ea91:dd9a - - [14/Jul/2026:12:55:14 +0000] "GET /auction/a26-18 HTTP/2.0" 200 39555 "https://www.shoemakerislandauction.com/" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1"
2607:fb90:276e:e5f0:5fe7:c869:ba37:fd07 - - [14/Jul/2026:12:59:03 +0000] "GET / HTTP/2.0" 200 29421 "https://m.facebook.com/" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1"
2607:fb90:276e:e5f0:5fe7:c869:ba37:fd07 - - [14/Jul/2026:12:59:24 +0000] "GET /auction/a26-19 HTTP/2.0" 200 21179 "https://www.shoemakerislandauction.com/" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1"
2607:fb90:276e:e5f0:5fe7:c869:ba37:fd07 - - [14/Jul/2026:13:00:12 +0000] "GET /auction/a26-19/lot/107 HTTP/2.0" 200 15777 "https://www.shoemakerislandauction.com/auction/a26-19" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1"
2607:fb90:276e:e5f0:5fe7:c869:ba37:fd07 - - [14/Jul/2026:13:01:11 +0000] "GET /auction/a26-19/lot/37 HTTP/2.0" 200 15928 "https://www.shoemakerislandauction.com/auction/a26-19" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1"
2600:1014:ba62:3ee7:6601:5a19:333d:3a2a - - [14/Jul/2026:13:25:34 +0000] "GET / HTTP/2.0" 200 14982 "https://m.facebook.com/" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1"
2600:1014:ba62:3ee7:6601:5a19:333d:3a2a - - [14/Jul/2026:13:25:46 +0000] "GET /results HTTP/2.0" 200 40741 "https://www.shoemakerislandauction.com/" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1"
2600:6c2b:d671:a044:6964:c963:a007:b076 - - [14/Jul/2026:13:31:35 +0000] "GET / HTTP/2.0" 200 26201 "-" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1"
2600:6c2b:d671:a044:6964:c963:a007:b076 - - [14/Jul/2026:13:31:42 +0000] "GET /auction/a26-18 HTTP/2.0" 200 13682 "https://www.shoemakerislandauction.com/" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1"
2600:1014:bb72:97cb:64ec:8791:efb6:4703 - - [14/Jul/2026:13:45:31 +0000] "GET / HTTP/2.0" 200 28585 "https://www.google.com/" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1"
2600:1014:bb72:97cb:64ec:8791:efb6:4703 - - [14/Jul/2026:13:45:58 +0000] "GET /auction/a26-19 HTTP/2.0" 200 24290 "https://www.shoemakerislandauction.com/" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1"
2600:1014:bb72:97cb:64ec:8791:efb6:4703 - - [14/Jul/2026:13:46:22 +0000] "GET /auction/a26-19/lot/87 HTTP/2.0" 200 36883 "https://www.shoemakerislandauction.com/auction/a26-19" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1"
2600:6ce8:9c1a:bddd:e458:f59c:b9eb:58ec - - [14/Jul/2026:14:00:40 +0000] "GET / HTTP/2.0" 200 34431 "https://m.facebook.com/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
2607:fb90:7ff5:fb1b:be28:3594:709e:dbd4 - - [14/Jul/2026:14:04:45 +0000] "GET / HTTP/2.0" 200 23471 "https://m.facebook.com/" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1"
2600:1014:b343:db0f:2eef:aef6:9a55:99e9 - - [14/Jul/2026:14:19:37 +0000] "GET / HTTP/2.0" 200 20584 "-" "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Mobile Safari/537.36"
2600:1014:b343:db0f:2eef:aef6:9a55:99e9 - - [14/Jul/2026:14:20:05 +0000] "GET /auction/a26-18 HTTP/2.0" 200 21228 "https://www.shoemakerislandauction.com/" "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Mobile Safari/537.36"
2600:1014:b343:db0f:2eef:aef6:9a55:99e9 - - [14/Jul/2026:14:21:02 +0000] "GET /auction/a26-18/lot/18 HTTP/2.0" 200 18268 "https://www.shoemakerislandauction.com/auction/a26-18" "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Mobile Safari/537.36"
2600:1014:b343:db0f:2eef:aef6:9a55:99e9 - - [14/Jul/2026:14:21:18 +0000] "GET /auction/a26-18/lot/21 HTTP/2.0" 200 30862 "https://www.shoemakerislandauction.com/auction/a26-18" "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Mobile Safari/537.36"
2600:1014:b343:db0f:2eef:aef6:9a55:99e9 - - [14/Jul/2026:14:21:42 +0000] "GET /auction/a26-18/lot/25 HTTP/2.0" 200 9108 "https://www.shoemakerislandauction.com/auction/a26-18" "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Mobile Safari/537.36"
198.51.100.1 - - [14/Jul/2026:14:50:44 +0000] "GET /healthz HTTP/2.0" 200 2 "-" "Larkmere-HealthCheck/2.1"
85.229.176.112 - - [14/Jul/2026:15:03:46 +0000] "GET / HTTP/1.1" 404 296 "-" "-"
2600:6c50:519d:2f97:da5d:4fcc:3589:a1ab - - [14/Jul/2026:15:40:50 +0000] "GET / HTTP/2.0" 200 28704 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
2600:6c50:519d:2f97:da5d:4fcc:3589:a1ab - - [14/Jul/2026:15:41:12 +0000] "GET /auction/a26-18 HTTP/2.0" 200 19798 "https://www.shoemakerislandauction.com/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
2600:6c50:519d:2f97:da5d:4fcc:3589:a1ab - - [14/Jul/2026:15:41:54 +0000] "GET /auction/a26-18/lot/73 HTTP/2.0" 200 38101 "https://www.shoemakerislandauction.com/auction/a26-18" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
2600:6c50:519d:2f97:da5d:4fcc:3589:a1ab - - [14/Jul/2026:15:42:44 +0000] "GET /auction/a26-18/lot/85 HTTP/2.0" 200 37102 "https://www.shoemakerislandauction.com/auction/a26-18" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
2600:6c50:519d:2f97:da5d:4fcc:3589:a1ab - - [14/Jul/2026:15:43:04 +0000] "GET /auction/a26-18/lot/43 HTTP/2.0" 200 25692 "https://www.shoemakerislandauction.com/auction/a26-18" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
2607:fb90:40be:b1fd:dd3c:4615:d335:456f - - [14/Jul/2026:16:05:28 +0000] "GET / HTTP/2.0" 200 19662 "https://www.google.com/" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1"
2607:fb90:40be:b1fd:dd3c:4615:d335:456f - - [14/Jul/2026:16:05:42 +0000] "GET /auction/a26-18 HTTP/2.0" 200 25106 "https://www.shoemakerislandauction.com/" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1"
2607:fb90:40be:b1fd:dd3c:4615:d335:456f - - [14/Jul/2026:16:05:58 +0000] "GET /auction/a26-18/lot/31 HTTP/2.0" 200 34437 "https://www.shoemakerislandauction.com/auction/a26-18" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1"

… (the rest is in the original file)
```

## vps-4096\_letsencrypt.log

[Open the file](inputs/vps-4096_letsencrypt.log) · log, 74 KB

```
# vps-4096  /var/log/letsencrypt  (panel export, WARNING and above plus certificate inventory)  2026-08-10 16:54 UTC
Found the following certs:
  Certificate Name: shoemakerislandauction.com
    Serial Number: 5c1e07f3a29b4d86e1f20b9c7735da48e61
    Key Type: ECDSA
    Domains: shoemakerislandauction.com www.shoemakerislandauction.com
    Expiry Date: 2026-08-13 22:41:07+00:00 (VALID: 3 days)
    Certificate Path: /etc/letsencrypt/live/shoemakerislandauction.com/fullchain.pem
    Private Key Path: /etc/letsencrypt/live/shoemakerislandauction.com/privkey.pem
- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
2026-07-15 06:31:21,212:WARNING:certbot._internal.auth_handler:Challenge failed for domain shoemakerislandauction.com
2026-07-15 06:31:21,289:WARNING:certbot._internal.auth_handler:Challenge failed for domain www.shoemakerislandauction.com
Certbot failed to authenticate some domains (authenticator: webroot). The Certificate Authority reported these problems:
  Domain: shoemakerislandauction.com
  Type:   unauthorized
  Detail: 2001:db8:51:22::17: Invalid response from http://shoemakerislandauction.com/.well-known/acme-challenge/rlvZsxpg-ekyckV-2_YYdE52g6GifuNgbkMY8TTrdVr: 404
  Domain: www.shoemakerislandauction.com
  Type:   unauthorized
  Detail: 2001:db8:51:22::17: Invalid response from http://www.shoemakerislandauction.com/.well-known/acme-challenge/Ke_8StVbtd9-2ffm4axuIkzkwT3gSWgXQcTjk_-Or6j: 404
Hint: The Certificate Authority failed to download the temporary challenge files created by Certbot. Ensure that the listed domains serve their content from the provided --webroot-path/-w and that files created there can be downloaded from the internet.
2026-07-15 06:31:21,467:ERROR:certbot._internal.renewal:Failed to renew certificate shoemakerislandauction.com with error: Some challenges have failed.
2026-07-15 06:31:21,874:ERROR:certbot._internal.renewal:All renewals failed. The following certificates could not be renewed:
  /etc/letsencrypt/live/shoemakerislandauction.com/fullchain.pem (failure)

2026-07-15 18:33:07,232:WARNING:certbot._internal.auth_handler:Challenge failed for domain shoemakerislandauction.com
2026-07-15 18:33:07,279:WARNING:certbot._internal.auth_handler:Challenge failed for domain www.shoemakerislandauction.com
Certbot failed to authenticate some domains (authenticator: webroot). The Certificate Authority reported these problems:
  Domain: shoemakerislandauction.com
  Type:   unauthorized
  Detail: 2001:db8:51:22::17: Invalid response from http://shoemakerislandauction.com/.well-known/acme-challenge/KvXzcb3VcZV8OZczJ5aB5Txqd_NCCDBrPvdDBAxdsQt: 404
  Domain: www.shoemakerislandauction.com
  Type:   unauthorized
  Detail: 2001:db8:51:22::17: Invalid response from http://www.shoemakerislandauction.com/.well-known/acme-challenge/04nYXzw9VitlQO6l9oWfCopUuhCuskrWN5y4wcyltoG: 404
Hint: The Certificate Authority failed to download the temporary challenge files created by Certbot. Ensure that the listed domains serve their content from the provided --webroot-path/-w and that files created there can be downloaded from the internet.
2026-07-15 18:33:07,331:ERROR:certbot._internal.renewal:Failed to renew certificate shoemakerislandauction.com with error: Some challenges have failed.
2026-07-15 18:33:07,963:ERROR:certbot._internal.renewal:All renewals failed. The following certificates could not be renewed:
  /etc/letsencrypt/live/shoemakerislandauction.com/fullchain.pem (failure)

2026-07-16 06:23:08,229:WARNING:certbot._internal.auth_handler:Challenge failed for domain shoemakerislandauction.com
2026-07-16 06:23:08,667:WARNING:certbot._internal.auth_handler:Challenge failed for domain www.shoemakerislandauction.com
Certbot failed to authenticate some domains (authenticator: webroot). The Certificate Authority reported these problems:
  Domain: shoemakerislandauction.com
  Type:   unauthorized
  Detail: 2001:db8:51:22::17: Invalid response from http://shoemakerislandauction.com/.well-known/acme-challenge/Ah53uH903XeapkRz3uGPG9tD42TAjaVrQaIvll2aWud: 404
  Domain: www.shoemakerislandauction.com
  Type:   unauthorized
  Detail: 2001:db8:51:22::17: Invalid response from http://www.shoemakerislandauction.com/.well-known/acme-challenge/V0WjdTxTtOAcy_tGOG3qBFn-3GufmItiJ9Bd62UvIn7: 404
Hint: The Certificate Authority failed to download the temporary challenge files created by Certbot. Ensure that the listed domains serve their content from the provided --webroot-path/-w and that files created there can be downloaded from the internet.
2026-07-16 06:23:08,789:ERROR:certbot._internal.renewal:Failed to renew certificate shoemakerislandauction.com with error: Some challenges have failed.
2026-07-16 06:23:08,958:ERROR:certbot._internal.renewal:All renewals failed. The following certificates could not be renewed:
  /etc/letsencrypt/live/shoemakerislandauction.com/fullchain.pem (failure)

2026-07-16 18:49:27,283:WARNING:certbot._internal.auth_handler:Challenge failed for domain shoemakerislandauction.com
2026-07-16 18:49:27,677:WARNING:certbot._internal.auth_handler:Challenge failed for domain www.shoemakerislandauction.com
Certbot failed to authenticate some domains (authenticator: webroot). The Certificate Authority reported these problems:
  Domain: shoemakerislandauction.com
  Type:   unauthorized
  Detail: 2001:db8:51:22::17: Invalid response from http://shoemakerislandauction.com/.well-known/acme-challenge/a282EZ50RRvuAIvj6Gk1ot2jIlAKjWBnoSz1iFQcbsN: 404
  Domain: www.shoemakerislandauction.com
  Type:   unauthorized
  Detail: 2001:db8:51:22::17: Invalid response from http://www.shoemakerislandauction.com/.well-known/acme-challenge/B1WuWFVjnKtacoinXspF_3JBsv2NlPA1yPB8RMpOm_V: 404
Hint: The Certificate Authority failed to download the temporary challenge files created by Certbot. Ensure that the listed domains serve their content from the provided --webroot-path/-w and that files created there can be downloaded from the internet.
2026-07-16 18:49:27,771:ERROR:certbot._internal.renewal:Failed to renew certificate shoemakerislandauction.com with error: Some challenges have failed.
2026-07-16 18:49:27,868:ERROR:certbot._internal.renewal:All renewals failed. The following certificates could not be renewed:
  /etc/letsencrypt/live/shoemakerislandauction.com/fullchain.pem (failure)

2026-07-17 06:43:18,182:WARNING:certbot._internal.auth_handler:Challenge failed for domain shoemakerislandauction.com
2026-07-17 06:43:18,447:WARNING:certbot._internal.auth_handler:Challenge failed for domain www.shoemakerislandauction.com
Certbot failed to authenticate some domains (authenticator: webroot). The Certificate Authority reported these problems:
  Domain: shoemakerislandauction.com
  Type:   unauthorized
  Detail: 2001:db8:51:22::17: Invalid response from http://shoemakerislandauction.com/.well-known/acme-challenge/nSPMaEOj6-KZr_CNCJwzXMm2v3GY_5s7KN43zv9ivep: 404
  Domain: www.shoemakerislandauction.com
  Type:   unauthorized
  Detail: 2001:db8:51:22::17: Invalid response from http://www.shoemakerislandauction.com/.well-known/acme-challenge/dFXFeBqLRd8QNQDFdT9rJyBCWuAIkYQm0grgyvBEeHU: 404
Hint: The Certificate Authority failed to download the temporary challenge files created by Certbot. Ensure that the listed domains serve their content from the provided --webroot-path/-w and that files created there can be downloaded from the internet.
2026-07-17 06:43:18,612:ERROR:certbot._internal.renewal:Failed to renew certificate shoemakerislandauction.com with error: Some challenges have failed.
2026-07-17 06:43:18,709:ERROR:certbot._internal.renewal:All renewals failed. The following certificates could not be renewed:
  /etc/letsencrypt/live/shoemakerislandauction.com/fullchain.pem (failure)

2026-07-17 18:25:15,277:WARNING:certbot._internal.auth_handler:Challenge failed for domain shoemakerislandauction.com
2026-07-17 18:25:15,664:WARNING:certbot._internal.auth_handler:Challenge failed for domain www.shoemakerislandauction.com
Certbot failed to authenticate some domains (authenticator: webroot). The Certificate Authority reported these problems:
  Domain: shoemakerislandauction.com
  Type:   unauthorized
  Detail: 2001:db8:51:22::17: Invalid response from http://shoemakerislandauction.com/.well-known/acme-challenge/AvhyUq-DVZzp1YeV_gm4EFSLDZljG1xVX36GJCbv8CZ: 404
  Domain: www.shoemakerislandauction.com
  Type:   unauthorized
  Detail: 2001:db8:51:22::17: Invalid response from http://www.shoemakerislandauction.com/.well-known/acme-challenge/x2kPA2zepp5pHC6RqV4MR48njQLuohzQ1uK3l1wMACx: 404
Hint: The Certificate Authority failed to download the temporary challenge files created by Certbot. Ensure that the listed domains serve their content from the provided --webroot-path/-w and that files created there can be downloaded from the internet.
2026-07-17 18:25:15,841:ERROR:certbot._internal.renewal:Failed to renew certificate shoemakerislandauction.com with error: Some challenges have failed.
2026-07-17 18:25:15,901:ERROR:certbot._internal.renewal:All renewals failed. The following certificates could not be renewed:
  /etc/letsencrypt/live/shoemakerislandauction.com/fullchain.pem (failure)

2026-07-18 06:20:06,326:WARNING:certbot._internal.auth_handler:Challenge failed for domain shoemakerislandauction.com
2026-07-18 06:20:06,495:WARNING:certbot._internal.auth_handler:Challenge failed for domain www.shoemakerislandauction.com
Certbot failed to authenticate some domains (authenticator: webroot). The Certificate Authority reported these problems:
  Domain: shoemakerislandauction.com
  Type:   unauthorized
  Detail: 2001:db8:51:22::17: Invalid response from http://shoemakerislandauction.com/.well-known/acme-challenge/AbImT8vCJM8wF78ZpuWX25z9MYrtY_rAAZVNcZrF1Vh: 404
  Domain: www.shoemakerislandauction.com
  Type:   unauthorized
  Detail: 2001:db8:51:22::17: Invalid response from http://www.shoemakerislandauction.com/.well-known/acme-challenge/xja8j7yAWa1yscz8m2TEDwR5-GsOvs4Oh42HpeNvUci: 404
Hint: The Certificate Authority failed to download the temporary challenge files created by Certbot. Ensure that the listed domains serve their content from the provided --webroot-path/-w and that files created there can be downloaded from the internet.
2026-07-18 06:20:06,602:ERROR:certbot._internal.renewal:Failed to renew certificate shoemakerislandauction.com with error: Some challenges have failed.
2026-07-18 06:20:06,770:ERROR:certbot._internal.renewal:All renewals failed. The following certificates could not be renewed:
  /etc/letsencrypt/live/shoemakerislandauction.com/fullchain.pem (failure)

2026-07-18 18:12:49,447:WARNING:certbot._internal.auth_handler:Challenge failed for domain shoemakerislandauction.com
2026-07-18 18:12:49,583:WARNING:certbot._internal.auth_handler:Challenge failed for domain www.shoemakerislandauction.com
Certbot failed to authenticate some domains (authenticator: webroot). The Certificate Authority reported these problems:
  Domain: shoemakerislandauction.com
  Type:   unauthorized
  Detail: 2001:db8:51:22::17: Invalid response from http://shoemakerislandauction.com/.well-known/acme-challenge/jOZGQOzns7SbkzOq5l2VeWU4ehZj0w62ojVyT4RX-f-: 404
  Domain: www.shoemakerislandauction.com
  Type:   unauthorized
  Detail: 2001:db8:51:22::17: Invalid response from http://www.shoemakerislandauction.com/.well-known/acme-challenge/ZHAy_lPBI6BSAyz7eJivQuoeZexiUI0Mrm1H42QQHox: 404
Hint: The Certificate Authority failed to download the temporary challenge files created by Certbot. Ensure that the listed domains serve their content from the provided --webroot-path/-w and that files created there can be downloaded from the internet.
2026-07-18 18:12:49,792:ERROR:certbot._internal.renewal:Failed to renew certificate shoemakerislandauction.com with error: Some challenges have failed.
2026-07-18 18:12:49,797:ERROR:certbot._internal.renewal:All renewals failed. The following certificates could not be renewed:

… (the rest is in the original file)
```

## vps-4096\_mail.log

[Open the file](inputs/vps-4096_mail.log) · log, 238 KB

```
Aug  6 12:03:48 vps-4096 postfix/qmgr[1188]: B52E6D7719: from=<bids@shoemakerislandauction.com>, size=7052, nrcpt=1 (queue active)
Aug  6 12:03:49 vps-4096 postfix/smtp[20741]: B52E6D7719: to=<****w@gmail.com>, relay=gmail-smtp-in.l.google.com[2607:f8b0:4023:1000::1b]:25, delay=0.7, delays=0.1/0/0.3/0.3, dsn=5.7.26, status=bounced (host gmail-smtp-in.l.google.com[2607:f8b0:4023:1000::1b] said: 550-5.7.26 Your email has been blocked because the sender is unauthenticated. 550-5.7.26 Gmail requires all senders to authenticate with either SPF or DKIM. 550-5.7.26  DKIM = did not pass 550-5.7.26  SPF [shoemakerislandauction.com] with ip: [2001:db8:77:40::57] = did not pass 550 5.7.26  (in reply to end of DATA command))
Aug  6 12:03:49 vps-4096 postfix/qmgr[1188]: B52E6D7719: removed
Aug  6 12:41:21 vps-4096 postfix/qmgr[1188]: 92428FD2A9: from=<bids@shoemakerislandauction.com>, size=7380, nrcpt=1 (queue active)
Aug  6 12:41:24 vps-4096 postfix/smtp[20881]: 92428FD2A9: to=<****4@gmail.com>, relay=gmail-smtp-in.l.google.com[2607:f8b0:4001:c2f::1a]:25, delay=3.0, delays=0.1/0/0.3/2.6, dsn=5.7.26, status=bounced (host gmail-smtp-in.l.google.com[2607:f8b0:4001:c2f::1a] said: 550-5.7.26 Your email has been blocked because the sender is unauthenticated. 550-5.7.26 Gmail requires all senders to authenticate with either SPF or DKIM. 550-5.7.26  DKIM = did not pass 550-5.7.26  SPF [shoemakerislandauction.com] with ip: [2001:db8:77:40::57] = did not pass 550 5.7.26  (in reply to end of DATA command))
Aug  6 12:41:24 vps-4096 postfix/qmgr[1188]: 92428FD2A9: removed
Aug  6 13:06:38 vps-4096 postfix/qmgr[1188]: 1FEA524FE9: from=<bids@shoemakerislandauction.com>, size=6421, nrcpt=1 (queue active)
Aug  6 13:06:40 vps-4096 postfix/smtp[20480]: 1FEA524FE9: to=<****m@gmail.com>, relay=gmail-smtp-in.l.google.com[2607:f8b0:400e:c0c::1b]:25, delay=2.2, delays=0.1/0/0.3/1.8, dsn=5.7.26, status=bounced (host gmail-smtp-in.l.google.com[2607:f8b0:400e:c0c::1b] said: 550-5.7.26 Your email has been blocked because the sender is unauthenticated. 550-5.7.26 Gmail requires all senders to authenticate with either SPF or DKIM. 550-5.7.26  DKIM = did not pass 550-5.7.26  SPF [shoemakerislandauction.com] with ip: [2001:db8:77:40::57] = did not pass 550 5.7.26  (in reply to end of DATA command))
Aug  6 13:06:40 vps-4096 postfix/qmgr[1188]: 1FEA524FE9: removed
Aug  6 13:08:53 vps-4096 postfix/qmgr[1188]: 796BC23470: from=<bids@shoemakerislandauction.com>, size=9181, nrcpt=1 (queue active)
Aug  6 13:08:55 vps-4096 postfix/smtp[20210]: 796BC23470: to=<****p@gmail.com>, relay=gmail-smtp-in.l.google.com[2607:f8b0:4001:c2f::1a]:25, delay=2.9, delays=0.1/0/0.3/2.5, dsn=5.7.26, status=bounced (host gmail-smtp-in.l.google.com[2607:f8b0:4001:c2f::1a] said: 550-5.7.26 Your email has been blocked because the sender is unauthenticated. 550-5.7.26 Gmail requires all senders to authenticate with either SPF or DKIM. 550-5.7.26  DKIM = did not pass 550-5.7.26  SPF [shoemakerislandauction.com] with ip: [2001:db8:77:40::57] = did not pass 550 5.7.26  (in reply to end of DATA command))
Aug  6 13:08:55 vps-4096 postfix/qmgr[1188]: 796BC23470: removed
Aug  6 13:28:04 vps-4096 postfix/qmgr[1188]: BCAE06EAE9: from=<bids@shoemakerislandauction.com>, size=6944, nrcpt=1 (queue active)
Aug  6 13:28:06 vps-4096 postfix/smtp[20776]: BCAE06EAE9: to=<****b@yahoo.com>, relay=mx1.yahoo.com[198.51.100.133]:25, delay=2.2, delays=0.1/0/0.2/1.9, dsn=2.0.0, status=sent (250 2.0.0 Ok: queued)
Aug  6 13:28:06 vps-4096 postfix/qmgr[1188]: BCAE06EAE9: removed
Aug  6 13:40:40 vps-4096 postfix/qmgr[1188]: 08F64E56CB: from=<bids@shoemakerislandauction.com>, size=6464, nrcpt=1 (queue active)
Aug  6 13:40:41 vps-4096 postfix/smtp[20847]: 08F64E56CB: to=<****4@gmail.com>, relay=gmail-smtp-in.l.google.com[2607:f8b0:400e:c0c::1b]:25, delay=0.9, delays=0.1/0/0.3/0.5, dsn=5.7.26, status=bounced (host gmail-smtp-in.l.google.com[2607:f8b0:400e:c0c::1b] said: 550-5.7.26 Your email has been blocked because the sender is unauthenticated. 550-5.7.26 Gmail requires all senders to authenticate with either SPF or DKIM. 550-5.7.26  DKIM = did not pass 550-5.7.26  SPF [shoemakerislandauction.com] with ip: [2001:db8:77:40::57] = did not pass 550 5.7.26  (in reply to end of DATA command))
Aug  6 13:40:41 vps-4096 postfix/qmgr[1188]: 08F64E56CB: removed
Aug  6 15:17:53 vps-4096 postfix/qmgr[1188]: B43C217602: from=<bids@shoemakerislandauction.com>, size=8441, nrcpt=1 (queue active)
Aug  6 15:17:55 vps-4096 postfix/smtp[20928]: B43C217602: to=<****e@hamilton.net>, relay=mx1.hamilton.net[198.51.100.181]:25, delay=2.5, delays=0.1/0/0.2/2.2, dsn=2.0.0, status=sent (250 2.0.0 Ok: queued)
Aug  6 15:17:55 vps-4096 postfix/qmgr[1188]: B43C217602: removed
Aug  6 15:27:00 vps-4096 postfix/qmgr[1188]: D38FB890B9: from=<bids@shoemakerislandauction.com>, size=8252, nrcpt=1 (queue active)
Aug  6 15:27:01 vps-4096 postfix/smtp[20547]: D38FB890B9: to=<****l@gmail.com>, relay=gmail-smtp-in.l.google.com[2607:f8b0:4023:1000::1b]:25, delay=1.1, delays=0.1/0/0.3/0.7, dsn=5.7.26, status=bounced (host gmail-smtp-in.l.google.com[2607:f8b0:4023:1000::1b] said: 550-5.7.26 Your email has been blocked because the sender is unauthenticated. 550-5.7.26 Gmail requires all senders to authenticate with either SPF or DKIM. 550-5.7.26  DKIM = did not pass 550-5.7.26  SPF [shoemakerislandauction.com] with ip: [2001:db8:77:40::57] = did not pass 550 5.7.26  (in reply to end of DATA command))
Aug  6 15:27:01 vps-4096 postfix/qmgr[1188]: D38FB890B9: removed
Aug  6 15:37:48 vps-4096 postfix/qmgr[1188]: 93AB1A3894: from=<bids@shoemakerislandauction.com>, size=7796, nrcpt=1 (queue active)
Aug  6 15:37:48 vps-4096 postfix/smtp[20280]: 93AB1A3894: to=<****8@gmail.com>, relay=gmail-smtp-in.l.google.com[2607:f8b0:400e:c0c::1b]:25, delay=0.8, delays=0.1/0/0.3/0.4, dsn=5.7.26, status=bounced (host gmail-smtp-in.l.google.com[2607:f8b0:400e:c0c::1b] said: 550-5.7.26 Your email has been blocked because the sender is unauthenticated. 550-5.7.26 Gmail requires all senders to authenticate with either SPF or DKIM. 550-5.7.26  DKIM = did not pass 550-5.7.26  SPF [shoemakerislandauction.com] with ip: [2001:db8:77:40::57] = did not pass 550 5.7.26  (in reply to end of DATA command))
Aug  6 15:37:48 vps-4096 postfix/qmgr[1188]: 93AB1A3894: removed
Aug  6 15:42:27 vps-4096 postfix/qmgr[1188]: 87D896F1ED: from=<bids@shoemakerislandauction.com>, size=7522, nrcpt=1 (queue active)
Aug  6 15:42:30 vps-4096 postfix/smtp[20885]: 87D896F1ED: to=<****y@yahoo.com>, relay=mx1.yahoo.com[198.51.100.135]:25, delay=2.3, delays=0.1/0/0.2/2.0, dsn=2.0.0, status=sent (250 2.0.0 Ok: queued)
Aug  6 15:42:30 vps-4096 postfix/qmgr[1188]: 87D896F1ED: removed
Aug  6 15:43:37 vps-4096 postfix/qmgr[1188]: 07D0A94E6A: from=<bids@shoemakerislandauction.com>, size=6333, nrcpt=1 (queue active)
Aug  6 15:43:38 vps-4096 postfix/smtp[20470]: 07D0A94E6A: to=<****8@sandhillsirrigation-ord.com>, relay=sandhillsirrigation-ord-com.mail.protection.outlook.com[203.0.113.201]:25, delay=1.4, delays=0.1/0/0.2/1.1, dsn=5.7.23, status=bounced (host sandhillsirrigation-ord-com.mail.protection.outlook.com[203.0.113.201] said: 550 5.7.23 The message was rejected because of Sender Policy Framework violation -> 550 5.7.1 [203.0.113.57] is not allowed to send mail for shoemakerislandauction.com (in reply to end of DATA command))
Aug  6 15:43:38 vps-4096 postfix/qmgr[1188]: 07D0A94E6A: removed
Aug  6 15:55:32 vps-4096 postfix/qmgr[1188]: 181D059DBB: from=<bids@shoemakerislandauction.com>, size=9741, nrcpt=1 (queue active)
Aug  6 15:55:34 vps-4096 postfix/smtp[20519]: 181D059DBB: to=<****6@gmail.com>, relay=gmail-smtp-in.l.google.com[2607:f8b0:4001:c2f::1a]:25, delay=1.9, delays=0.1/0/0.3/1.5, dsn=5.7.26, status=bounced (host gmail-smtp-in.l.google.com[2607:f8b0:4001:c2f::1a] said: 550-5.7.26 Your email has been blocked because the sender is unauthenticated. 550-5.7.26 Gmail requires all senders to authenticate with either SPF or DKIM. 550-5.7.26  DKIM = did not pass 550-5.7.26  SPF [shoemakerislandauction.com] with ip: [2001:db8:77:40::57] = did not pass 550 5.7.26  (in reply to end of DATA command))
Aug  6 15:55:34 vps-4096 postfix/qmgr[1188]: 181D059DBB: removed
Aug  6 15:59:07 vps-4096 postfix/qmgr[1188]: F68F0CCF87: from=<bids@shoemakerislandauction.com>, size=8424, nrcpt=1 (queue active)
Aug  6 15:59:08 vps-4096 postfix/smtp[20678]: F68F0CCF87: to=<****d@nctc.net>, relay=mx1.nctc.net[198.51.100.135]:25, delay=0.8, delays=0.1/0/0.2/0.5, dsn=2.0.0, status=sent (250 2.0.0 Ok: queued)
Aug  6 15:59:08 vps-4096 postfix/qmgr[1188]: F68F0CCF87: removed
Aug  6 16:07:51 vps-4096 postfix/qmgr[1188]: D6F091C59C: from=<bids@shoemakerislandauction.com>, size=6103, nrcpt=1 (queue active)
Aug  6 16:07:53 vps-4096 postfix/smtp[20631]: D6F091C59C: to=<****4@gmail.com>, relay=gmail-smtp-in.l.google.com[2607:f8b0:4001:c2f::1a]:25, delay=2.5, delays=0.1/0/0.3/2.1, dsn=5.7.26, status=bounced (host gmail-smtp-in.l.google.com[2607:f8b0:4001:c2f::1a] said: 550-5.7.26 Your email has been blocked because the sender is unauthenticated. 550-5.7.26 Gmail requires all senders to authenticate with either SPF or DKIM. 550-5.7.26  DKIM = did not pass 550-5.7.26  SPF [shoemakerislandauction.com] with ip: [2001:db8:77:40::57] = did not pass 550 5.7.26  (in reply to end of DATA command))
Aug  6 16:07:53 vps-4096 postfix/qmgr[1188]: D6F091C59C: removed
Aug  6 16:34:23 vps-4096 postfix/qmgr[1188]: 2BE590DDA0: from=<bids@shoemakerislandauction.com>, size=8466, nrcpt=1 (queue active)
Aug  6 16:34:24 vps-4096 postfix/smtp[20594]: 2BE590DDA0: to=<****r@elmcreekgrain.com>, relay=elmcreekgrain-com.mail.protection.outlook.com[203.0.113.201]:25, delay=0.9, delays=0.1/0/0.2/0.6, dsn=5.7.23, status=bounced (host elmcreekgrain-com.mail.protection.outlook.com[203.0.113.201] said: 550 5.7.23 The message was rejected because of Sender Policy Framework violation -> 550 5.7.1 [203.0.113.57] is not allowed to send mail for shoemakerislandauction.com (in reply to end of DATA command))
Aug  6 16:34:24 vps-4096 postfix/qmgr[1188]: 2BE590DDA0: removed
Aug  6 17:19:53 vps-4096 postfix/qmgr[1188]: 8F407FBE06: from=<bids@shoemakerislandauction.com>, size=9637, nrcpt=1 (queue active)
Aug  6 17:19:55 vps-4096 postfix/smtp[20493]: 8F407FBE06: to=<****s@yahoo.com>, relay=mx1.yahoo.com[198.51.100.183]:25, delay=2.2, delays=0.1/0/0.2/1.9, dsn=2.0.0, status=sent (250 2.0.0 Ok: queued)
Aug  6 17:19:55 vps-4096 postfix/qmgr[1188]: 8F407FBE06: removed
Aug  6 17:32:25 vps-4096 postfix/qmgr[1188]: 9101B1970B: from=<bids@shoemakerislandauction.com>, size=7226, nrcpt=1 (queue active)
Aug  6 17:32:28 vps-4096 postfix/smtp[20542]: 9101B1970B: to=<****0@gmail.com>, relay=gmail-smtp-in.l.google.com[2607:f8b0:4001:c2f::1a]:25, delay=3.0, delays=0.1/0/0.3/2.6, dsn=5.7.26, status=bounced (host gmail-smtp-in.l.google.com[2607:f8b0:4001:c2f::1a] said: 550-5.7.26 Your email has been blocked because the sender is unauthenticated. 550-5.7.26 Gmail requires all senders to authenticate with either SPF or DKIM. 550-5.7.26  DKIM = did not pass 550-5.7.26  SPF [shoemakerislandauction.com] with ip: [2001:db8:77:40::57] = did not pass 550 5.7.26  (in reply to end of DATA command))
Aug  6 17:32:28 vps-4096 postfix/qmgr[1188]: 9101B1970B: removed
Aug  6 17:49:28 vps-4096 postfix/qmgr[1188]: 1B932DE00B: from=<bids@shoemakerislandauction.com>, size=8255, nrcpt=1 (queue active)
Aug  6 17:49:30 vps-4096 postfix/smtp[20172]: 1B932DE00B: to=<****f@gmail.com>, relay=gmail-smtp-in.l.google.com[2607:f8b0:4023:1000::1b]:25, delay=1.6, delays=0.1/0/0.3/1.2, dsn=5.7.26, status=bounced (host gmail-smtp-in.l.google.com[2607:f8b0:4023:1000::1b] said: 550-5.7.26 Your email has been blocked because the sender is unauthenticated. 550-5.7.26 Gmail requires all senders to authenticate with either SPF or DKIM. 550-5.7.26  DKIM = did not pass 550-5.7.26  SPF [shoemakerislandauction.com] with ip: [2001:db8:77:40::57] = did not pass 550 5.7.26  (in reply to end of DATA command))

… (the rest is in the original file)
```

## vps-4096\_metrics\_5min.csv

[Open the file](inputs/vps-4096_metrics_5min.csv) · CSV table, 392 KB

| timestamp\_utc | cpu\_user\_pct | cpu\_system\_pct | cpu\_iowait\_pct | cpu\_steal\_pct | mem\_used\_mb | disk\_await\_ms | disk\_read\_iops | disk\_write\_iops | php\_workers\_busy |
|---|---|---|---|---|---|---|---|---|---|
| 2026-07-14 11:00 | 4.9 | 2.9 | 0.3 | 0.4 | 4320 | 2.3 | 69 | 43 | 0 |
| 2026-07-14 11:05 | 6.7 | 1.5 | 1.4 | 0.2 | 4333 | 1.3 | 58 | 51 | 1 |
| 2026-07-14 11:10 | 5.4 | 1.7 | 1.2 | 0.7 | 4299 | 1.5 | 80 | 46 | 1 |
| 2026-07-14 11:15 | 6.3 | 2.8 | 0.6 | 0.3 | 4268 | 1.9 | 53 | 57 | 0 |
| 2026-07-14 11:20 | 7.9 | 1.7 | 1.0 | 0.3 | 4222 | 0.8 | 75 | 45 | 2 |
| 2026-07-14 11:25 | 5.9 | 2.3 | 1.4 | 0.2 | 4206 | 2.4 | 67 | 26 | 1 |
| 2026-07-14 11:30 | 5.3 | 1.5 | 0.6 | 0.2 | 4259 | 2.4 | 57 | 63 | 1 |
| 2026-07-14 11:35 | 7.0 | 1.8 | 0.9 | 0.2 | 4255 | 2.1 | 70 | 54 | 1 |
| 2026-07-14 11:40 | 5.6 | 2.4 | 0.9 | 0.3 | 4254 | 1.2 | 47 | 25 | 1 |
| 2026-07-14 11:45 | 4.9 | 2.1 | 1.7 | 0.1 | 4313 | 1.2 | 68 | 54 | 1 |
| 2026-07-14 11:50 | 4.6 | 1.5 | 1.3 | 0.1 | 4305 | 1.7 | 56 | 37 | 1 |
| 2026-07-14 11:55 | 5.6 | 1.4 | 1.1 | 0.5 | 4314 | 1.9 | 61 | 50 | 2 |
| 2026-07-14 12:00 | 7.0 | 2.1 | 0.6 | 0.1 | 4295 | 1.5 | 72 | 39 | 1 |
| 2026-07-14 12:05 | 2.5 | 1.9 | 0.5 | 0.3 | 4324 | 1.4 | 59 | 39 | 1 |
| 2026-07-14 12:10 | 3.6 | 2.6 | 1.0 | 0.4 | 4328 | 1.1 | 45 | 39 | 2 |
| 2026-07-14 12:15 | 3.3 | 1.9 | 0.5 | 0.4 | 4284 | 1.7 | 64 | 50 | 0 |
| 2026-07-14 12:20 | 2.8 | 2.5 | 1.7 | 0.8 | 4269 | 1.8 | 77 | 52 | 0 |
| 2026-07-14 12:25 | 5.6 | 1.9 | 0.4 | 0.4 | 4272 | 2.3 | 70 | 50 | 1 |
| 2026-07-14 12:30 | 6.6 | 2.3 | 0.6 | 0.2 | 4272 | 2.7 | 60 | 51 | 2 |
| 2026-07-14 12:35 | 2.7 | 2.4 | 0.9 | 0.6 | 4298 | 2.9 | 62 | 55 | 0 |
| 2026-07-14 12:40 | 3.6 | 1.4 | 0.6 | 0.6 | 4250 | 1.0 | 89 | 41 | 2 |
| 2026-07-14 12:45 | 6.0 | 1.8 | 2.0 | 0.4 | 4271 | 2.0 | 62 | 48 | 1 |
| 2026-07-14 12:50 | 3.1 | 2.3 | 1.7 | 0.8 | 4277 | 2.0 | 52 | 59 | 0 |
| 2026-07-14 12:55 | 5.6 | 2.4 | 0.8 | 0.3 | 4304 | 1.0 | 66 | 41 | 1 |
| 2026-07-14 13:00 | 3.7 | 2.1 | 0.7 | 0.6 | 4286 | 1.4 | 77 | 46 | 2 |
| 2026-07-14 13:05 | 7.8 | 1.9 | 1.1 | 0.2 | 4326 | 1.8 | 56 | 55 | 1 |
| 2026-07-14 13:10 | 5.0 | 1.8 | 0.4 | 0.3 | 4267 | 1.6 | 74 | 46 | 1 |
| 2026-07-14 13:15 | 4.8 | 1.7 | 1.7 | 0.6 | 4257 | 1.6 | 82 | 74 | 0 |
| 2026-07-14 13:20 | 3.7 | 2.5 | 0.9 | 0.6 | 4262 | 1.6 | 65 | 38 | 2 |
| 2026-07-14 13:25 | 4.3 | 1.6 | 1.5 | 0.3 | 4264 | 2.8 | 70 | 43 | 1 |
| 2026-07-14 13:30 | 6.1 | 2.7 | 1.1 | 0.3 | 4293 | 1.9 | 58 | 48 | 0 |
| 2026-07-14 13:35 | 5.2 | 1.9 | 0.7 | 0.2 | 4274 | 1.9 | 60 | 65 | 2 |
| 2026-07-14 13:40 | 6.2 | 1.7 | 0.7 | 0.1 | 4240 | 1.4 | 65 | 43 | 1 |
| 2026-07-14 13:45 | 5.2 | 2.0 | 0.6 | 0.2 | 4246 | 1.4 | 71 | 53 | 1 |
| 2026-07-14 13:50 | 6.0 | 2.5 | 1.5 | 0.3 | 4260 | 1.8 | 52 | 48 | 2 |
| 2026-07-14 13:55 | 3.9 | 2.1 | 0.2 | 0.3 | 4225 | 1.7 | 65 | 58 | 3 |
| 2026-07-14 14:00 | 5.9 | 2.5 | 0.6 | 0.7 | 4233 | 2.1 | 71 | 55 | 2 |
| 2026-07-14 14:05 | 5.3 | 1.8 | 0.9 | 0.6 | 4287 | 1.6 | 74 | 46 | 1 |
| 2026-07-14 14:10 | 4.8 | 2.1 | 1.5 | 0.4 | 4307 | 1.6 | 88 | 47 | 1 |
| 2026-07-14 14:15 | 4.8 | 2.3 | 1.0 | 0.7 | 4275 | 1.5 | 73 | 71 | 0 |
| 2026-07-14 14:20 | 4.8 | 2.6 | 1.5 | 0.4 | 4287 | 2.4 | 52 | 45 | 1 |
| 2026-07-14 14:25 | 5.9 | 1.9 | 1.7 | 0.7 | 4350 | 1.4 | 54 | 34 | 2 |
| 2026-07-14 14:30 | 5.5 | 2.2 | 0.7 | 0.6 | 4340 | 2.3 | 78 | 49 | 0 |
| 2026-07-14 14:35 | 5.5 | 2.5 | 0.7 | 0.3 | 4366 | 1.7 | 52 | 56 | 0 |
| 2026-07-14 14:40 | 5.9 | 0.9 | 1.5 | 0.1 | 4325 | 2.0 | 64 | 49 | 1 |
| 2026-07-14 14:45 | 7.5 | 2.1 | 0.4 | 0.6 | 4306 | 2.5 | 66 | 58 | 0 |
| 2026-07-14 14:50 | 4.1 | 2.1 | 1.3 | 0.5 | 4298 | 1.9 | 59 | 47 | 1 |
| 2026-07-14 14:55 | 5.7 | 2.1 | 1.9 | 0.4 | 4365 | 0.9 | 49 | 56 | 1 |
| 2026-07-14 15:00 | 3.8 | 1.1 | 1.6 | 0.4 | 4385 | 0.6 | 54 | 42 | 1 |
| 2026-07-14 15:05 | 6.5 | 1.9 | 1.6 | 0.4 | 4319 | 1.7 | 83 | 50 | 1 |
| 2026-07-14 15:10 | 6.5 | 2.9 | 0.3 | 0.5 | 4293 | 1.6 | 65 | 44 | 1 |
| 2026-07-14 15:15 | 6.3 | 2.9 | 0.4 | 0.4 | 4298 | 2.2 | 79 | 23 | 1 |
| 2026-07-14 15:20 | 6.4 | 1.4 | 0.8 | 0.1 | 4310 | 2.2 | 73 | 59 | 1 |
| 2026-07-14 15:25 | 6.9 | 1.6 | 1.0 | 0.7 | 4293 | 1.4 | 55 | 51 | 1 |
| 2026-07-14 15:30 | 5.6 | 1.8 | 1.6 | 0.6 | 4355 | 1.4 | 73 | 43 | 2 |
| 2026-07-14 15:35 | 6.7 | 2.6 | 0.7 | 0.2 | 4333 | 1.4 | 54 | 52 | 1 |
| 2026-07-14 15:40 | 7.2 | 1.7 | 1.0 | 0.5 | 4315 | 2.2 | 35 | 51 | 1 |
| 2026-07-14 15:45 | 5.6 | 3.0 | 0.9 | 0.1 | 4350 | 2.0 | 52 | 48 | 1 |
| 2026-07-14 15:50 | 4.4 | 1.7 | 1.4 | 0.2 | 4312 | 2.1 | 63 | 55 | 1 |

… (7,786 more rows in the original file)

## vps-4096\_nginx\_site.conf

[Open the file](inputs/vps-4096_nginx_site.conf) · CONF file, 2 KB

```
# /etc/nginx/sites-enabled/shoemakerislandauction.com.conf   vps-4096
# Managed by Larkmere. Read-only copy from panel, 2026-08-10 16:55 UTC

fastcgi_cache_path /var/cache/nginx/siac levels=1:2 keys_zone=siac:64m inactive=60m max_size=1g;

map $request_uri $siac_skip {
    default                 1;
    ~^/$                    0;
    ~^/how-to-bid           0;
    ~^/sell-with-us         0;
    ~^/contact              0;
    ~^/results              0;
}

server {
    listen 80;
    server_name shoemakerislandauction.com www.shoemakerislandauction.com;

    location ^~ /.well-known/acme-challenge/ {
        root /var/www/letsencrypt;
        default_type text/plain;
    }
    location / {
        return 301 https://www.shoemakerislandauction.com$request_uri;
    }
}

server {
    listen 443 ssl;
    http2 on;
    server_name shoemakerislandauction.com www.shoemakerislandauction.com;

    root /var/www/siac/public;
    index index.php;

    ssl_certificate     /etc/letsencrypt/live/shoemakerislandauction.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/shoemakerislandauction.com/privkey.pem;
    ssl_protocols TLSv1.2 TLSv1.3;

    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
    add_header X-Content-Type-Options nosniff always;
    add_header Referrer-Policy strict-origin-when-cross-origin always;

    client_max_body_size 64m;

    location / {
        try_files $uri $uri/ /index.php?$args;
    }

    location ~ \.php$ {
        include fastcgi_params;
        fastcgi_param SCRIPT_FILENAME $document_root$fastcgi_script_name;
        fastcgi_pass unix:/run/php/php8.3-fpm-siac.sock;
        fastcgi_read_timeout 60s;
        fastcgi_cache siac;
        fastcgi_cache_key $scheme$host$request_uri;
        fastcgi_cache_valid 200 10m;
        fastcgi_cache_bypass $siac_skip $http_cookie;
        fastcgi_no_cache     $siac_skip $http_cookie;
        fastcgi_cache_use_stale error timeout updating http_500 http_503;
        add_header X-Cache $upstream_cache_status always;
    }

    location ~* \.(jpg|jpeg|png|webp|svg|css|js|woff2)$ {
        expires 30d;
        access_log off;
    }

    access_log /var/log/nginx/siac_access.log combined;
    error_log  /var/log/nginx/siac_error.log warn;
}
```

## vps-4096\_requests\_by\_minute.csv

[Open the file](inputs/vps-4096_requests_by_minute.csv) · CSV table, 319 KB

| time\_central | requests | status\_2xx | status\_3xx | status\_4xx | status\_5xx | bid\_posts | bid\_posts\_5xx | p95\_ms |
|---|---|---|---|---|---|---|---|---|
| 2026-07-18 00:00 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 333 |
| 2026-07-18 00:01 | 6 | 6 | 0 | 0 | 0 | 0 | 0 | 305 |
| 2026-07-18 00:02 | 7 | 7 | 0 | 0 | 0 | 0 | 0 | 338 |
| 2026-07-18 00:03 | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 321 |
| 2026-07-18 00:04 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 331 |
| 2026-07-18 00:05 | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 360 |
| 2026-07-18 00:06 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 324 |
| 2026-07-18 00:07 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 332 |
| 2026-07-18 00:08 | 6 | 6 | 0 | 0 | 0 | 0 | 0 | 358 |
| 2026-07-18 00:09 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 290 |
| 2026-07-18 00:10 | 8 | 7 | 0 | 1 | 0 | 0 | 0 | 298 |
| 2026-07-18 00:11 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 247 |
| 2026-07-18 00:12 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 293 |
| 2026-07-18 00:13 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 328 |
| 2026-07-18 00:14 | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 272 |
| 2026-07-18 00:15 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 369 |
| 2026-07-18 00:16 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 365 |
| 2026-07-18 00:17 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 287 |
| 2026-07-18 00:18 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 337 |
| 2026-07-18 00:19 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 294 |
| 2026-07-18 00:20 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 307 |
| 2026-07-18 00:21 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 254 |
| 2026-07-18 00:22 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 270 |
| 2026-07-18 00:23 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 303 |
| 2026-07-18 00:24 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 261 |
| 2026-07-18 00:25 | 7 | 7 | 0 | 0 | 0 | 0 | 0 | 311 |
| 2026-07-18 00:26 | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 240 |
| 2026-07-18 00:27 | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 337 |
| 2026-07-18 00:28 | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 268 |
| 2026-07-18 00:29 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 308 |
| 2026-07-18 00:30 | 5 | 4 | 0 | 1 | 0 | 0 | 0 | 296 |
| 2026-07-18 00:31 | 3 | 2 | 0 | 1 | 0 | 0 | 0 | 300 |
| 2026-07-18 00:32 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 324 |
| 2026-07-18 00:33 | 6 | 6 | 0 | 0 | 0 | 0 | 0 | 334 |
| 2026-07-18 00:34 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 326 |
| 2026-07-18 00:35 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 289 |
| 2026-07-18 00:36 | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 319 |
| 2026-07-18 00:37 | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 310 |
| 2026-07-18 00:38 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 285 |
| 2026-07-18 00:39 | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 316 |
| 2026-07-18 00:40 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 314 |
| 2026-07-18 00:41 | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 283 |
| 2026-07-18 00:42 | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 313 |
| 2026-07-18 00:43 | 6 | 5 | 0 | 0 | 1 | 0 | 0 | 267 |
| 2026-07-18 00:44 | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 379 |
| 2026-07-18 00:45 | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 359 |
| 2026-07-18 00:46 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 282 |
| 2026-07-18 00:47 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 325 |
| 2026-07-18 00:48 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 298 |
| 2026-07-18 00:49 | 6 | 4 | 0 | 2 | 0 | 0 | 0 | 298 |
| 2026-07-18 00:50 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 361 |
| 2026-07-18 00:51 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 329 |
| 2026-07-18 00:52 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 331 |
| 2026-07-18 00:53 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 291 |
| 2026-07-18 00:54 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 334 |
| 2026-07-18 00:55 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 316 |
| 2026-07-18 00:56 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 313 |
| 2026-07-18 00:57 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 308 |
| 2026-07-18 00:58 | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 297 |

… (8,581 more rows in the original file)
