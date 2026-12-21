# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## access.log

[Open the file](inputs/access.log) · log, 1.8 MB

```
203.0.113.169 - - [01/Jul/2026:02:29:11 +0000] "GET /portal/login.php HTTP/2.0" 200 4210 "https://www.boxspringsmetrology.com/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0" rt=0.052 urt=0.052 rid=6ba73e2e7ddb4ef980520ba8c2d5752a
203.0.113.169 - - [01/Jul/2026:02:29:26 +0000] "POST /portal/login.php HTTP/2.0" 302 0 "https://www.boxspringsmetrology.com/portal/login.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0" rt=0.209 urt=0.209 rid=8a27053367a158d1db03168a08653d33
203.0.113.169 - - [01/Jul/2026:02:29:26 +0000] "GET /portal/certificates.php HTTP/2.0" 200 8110 "https://www.boxspringsmetrology.com/portal/login.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0" rt=0.386 urt=0.386 rid=b5edafafd4810dd570e6e3d7e606f0fc
203.0.113.169 - - [01/Jul/2026:02:29:36 +0000] "GET /portal/cert.php?id=BSM-26-04315&k=c5e30a9d073a3a465eeeec55 HTTP/2.0" 200 148693 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0" rt=2.064 urt=2.064 rid=681766dc4cf587c584e2576b05fac7ca
203.0.113.169 - - [01/Jul/2026:02:30:01 +0000] "GET /portal/cert.php?id=BSM-26-07255&k=9b105ccb4591f9283fb9a971 HTTP/2.0" 200 403202 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0" rt=1.234 urt=1.234 rid=29b720b556a29b6e705e27b2accaa752
203.0.113.169 - - [01/Jul/2026:02:30:07 +0000] "GET /portal/cert.php?id=BSM-26-06491&k=446439b7fb2a7ceaa49e7fcc HTTP/2.0" 200 205273 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0" rt=0.621 urt=0.621 rid=a59e09df2ffd9bb2a446220c47e61b85
203.0.113.169 - - [01/Jul/2026:02:30:29 +0000] "GET /portal/cert.php?id=BSM-26-07359&k=b26ef955aa2876a03dfa2502 HTTP/2.0" 200 592171 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0" rt=1.583 urt=1.583 rid=cf5a035eb1b315bd949ce4056c0c7177
203.0.113.121 - - [01/Jul/2026:03:40:26 +0000] "GET / HTTP/2.0" 200 18422 "https://www.google.com/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0" rt=0.107 urt=0.107 rid=24c8451f35e01368f3db90bac8bcdec6
203.0.113.121 - - [01/Jul/2026:03:41:16 +0000] "GET /accreditation/ HTTP/2.0" 200 11631 "https://www.boxspringsmetrology.com/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0" rt=0.110 urt=0.110 rid=96243a93555caed24685f2df429d333e
203.0.113.211 - - [01/Jul/2026:04:36:47 +0000] "GET / HTTP/2.0" 200 18422 "https://www.google.com/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=0.202 urt=0.202 rid=1c4e1e9343ed773febbdaff573049097
203.0.113.211 - - [01/Jul/2026:04:37:11 +0000] "GET /about/ HTTP/2.0" 200 25660 "https://www.boxspringsmetrology.com/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=0.249 urt=0.249 rid=f2678ffd13c15d020955768902e370fa
203.0.113.211 - - [01/Jul/2026:04:37:55 +0000] "GET /services/torque/ HTTP/2.0" 200 18833 "https://www.boxspringsmetrology.com/about/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=0.080 urt=0.080 rid=097f00e851ac017344c326960a5a4d66
203.0.113.211 - - [01/Jul/2026:04:38:26 +0000] "GET /services/electrical/ HTTP/2.0" 200 16446 "https://www.boxspringsmetrology.com/services/torque/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=0.218 urt=0.218 rid=12500a4a3536e5735a9b2e956ace4733
203.0.113.211 - - [01/Jul/2026:04:38:53 +0000] "GET /accreditation/ HTTP/2.0" 200 9509 "https://www.boxspringsmetrology.com/services/electrical/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=0.066 urt=0.066 rid=940e80ed46223d89c16f1912f7e9936f
198.18.125.250 - - [01/Jul/2026:05:41:49 +0000] "GET /portal/login.php HTTP/2.0" 200 4210 "https://www.boxspringsmetrology.com/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=0.055 urt=0.055 rid=3e52ba0b42da84037cb7fb28fa455a01
198.18.125.250 - - [01/Jul/2026:05:42:13 +0000] "POST /portal/login.php HTTP/2.0" 302 0 "https://www.boxspringsmetrology.com/portal/login.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=0.315 urt=0.315 rid=7885a9b6dc4c5b165bc3436040135e12
198.18.125.250 - - [01/Jul/2026:05:42:14 +0000] "GET /portal/certificates.php HTTP/2.0" 200 19051 "https://www.boxspringsmetrology.com/portal/login.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=0.711 urt=0.711 rid=7a15446bd1e185362d1b60e7fb90acba
198.18.125.250 - - [01/Jul/2026:05:42:38 +0000] "GET /portal/cert.php?id=BSM-26-05216&k=ebae825ed672249c52f1cc2a HTTP/2.0" 200 299935 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=3.213 urt=3.213 rid=92a139b77697be307c143f70897b9978
198.18.125.250 - - [01/Jul/2026:05:43:06 +0000] "GET /portal/cert.php?id=BSM-26-03068&k=74ac345960c086ebe0bea661 HTTP/2.0" 200 248278 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=1.024 urt=1.024 rid=7a4ed7d0588e4184c0aabf85c8591b20
198.18.125.250 - - [01/Jul/2026:05:43:38 +0000] "GET /portal/certificates.php?page=9 HTTP/2.0" 200 21155 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=0.668 urt=0.668 rid=e95774dcd3d77b081244a93cb07bd268
198.18.125.250 - - [01/Jul/2026:05:44:02 +0000] "GET /portal/cert.php?id=BSM-26-04539&k=10fc34524df4211fd0e9b288 HTTP/2.0" 200 514099 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=3.062 urt=3.062 rid=ee31f6a0de51a7fa062f5454553607d4
198.18.125.250 - - [01/Jul/2026:05:44:14 +0000] "GET /portal/cert.php?id=BSM-26-03203&k=5fdb7ff10929521d73a21398 HTTP/2.0" 200 561953 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=1.218 urt=1.218 rid=3e16878777c7bb1f5f9936a1bbabce41
198.18.125.250 - - [01/Jul/2026:05:44:24 +0000] "GET /portal/due-list.php HTTP/2.0" 200 16200 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=0.275 urt=0.275 rid=bb24728dbc51dbd3388fcfef78672a10
198.19.214.36 - - [01/Jul/2026:06:20:50 +0000] "GET /portal/login.php HTTP/2.0" 200 4210 "https://www.boxspringsmetrology.com/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=0.071 urt=0.071 rid=d257a15e62c5fc875ff791d4b61af6fb
198.19.214.36 - - [01/Jul/2026:06:21:15 +0000] "POST /portal/login.php HTTP/2.0" 302 0 "https://www.boxspringsmetrology.com/portal/login.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=0.165 urt=0.165 rid=19edfdf9d5bfd8d2c801335aab99dd02
198.19.214.36 - - [01/Jul/2026:06:21:16 +0000] "GET /portal/certificates.php HTTP/2.0" 200 28678 "https://www.boxspringsmetrology.com/portal/login.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=0.609 urt=0.609 rid=6268808d99d6b966cbcf460266719a20
198.19.214.36 - - [01/Jul/2026:06:21:30 +0000] "GET /portal/certificates.php?page=5 HTTP/2.0" 200 15711 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=0.963 urt=0.963 rid=9bb0ceea66581fe5715ee92dc67b2676
198.19.214.36 - - [01/Jul/2026:06:22:14 +0000] "GET /portal/cert.php?id=BSM-26-06636&k=1f41424959eb89b276da5d56 HTTP/2.0" 200 450567 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=2.209 urt=2.209 rid=aa6bbbbf86e1a212cfa140f526dfd552
198.19.214.36 - - [01/Jul/2026:06:22:50 +0000] "GET /portal/cert.php?id=BSM-26-02930&k=597382531a5f760b850932c9 HTTP/2.0" 200 384128 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=2.573 urt=2.573 rid=b4d3001b8ecf8e77f75253a0a9787d05
198.19.202.54 - - [01/Jul/2026:07:51:00 +0000] "GET /portal/login.php HTTP/2.0" 200 4210 "https://www.boxspringsmetrology.com/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:151.0) Gecko/20100101 Firefox/151.0" rt=0.143 urt=0.143 rid=78defb501fbe34de2f944e655ecd2e86
198.19.202.54 - - [01/Jul/2026:07:51:16 +0000] "POST /portal/login.php HTTP/2.0" 302 0 "https://www.boxspringsmetrology.com/portal/login.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:151.0) Gecko/20100101 Firefox/151.0" rt=0.147 urt=0.147 rid=520a9c3fff1372cfe2cb12cb5228ef83
198.19.202.54 - - [01/Jul/2026:07:51:17 +0000] "GET /portal/certificates.php HTTP/2.0" 200 11437 "https://www.boxspringsmetrology.com/portal/login.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:151.0) Gecko/20100101 Firefox/151.0" rt=0.573 urt=0.573 rid=1aa48c452a4204dbe0545284412c2fc5
198.19.202.54 - - [01/Jul/2026:07:51:43 +0000] "GET /portal/certificates.php?page=2 HTTP/2.0" 200 22763 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:151.0) Gecko/20100101 Firefox/151.0" rt=1.024 urt=1.024 rid=ac7a121039933ab179607351ef83b442
198.19.202.54 - - [01/Jul/2026:07:52:21 +0000] "GET /portal/cert.php?id=BSM-26-02573&k=4019f2f783225766e0546b91 HTTP/2.0" 200 527260 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:151.0) Gecko/20100101 Firefox/151.0" rt=1.782 urt=1.782 rid=12510101276d23cbf1e428a85fe74613
198.19.202.54 - - [01/Jul/2026:07:52:39 +0000] "GET /portal/cert.php?id=BSM-26-07260&k=fa501ce47f8e1573c27de735 HTTP/2.0" 200 575018 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:151.0) Gecko/20100101 Firefox/151.0" rt=1.160 urt=1.160 rid=96a43d198a14562f15926ed9639a03a0
198.19.202.54 - - [01/Jul/2026:07:53:26 +0000] "GET /portal/cert.php?id=BSM-26-06065&k=3e40cd5d9492a574c7253dc8 HTTP/2.0" 200 478704 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:151.0) Gecko/20100101 Firefox/151.0" rt=2.426 urt=2.426 rid=ec1bb20eb8cb9eb1b959897ad5a7a64e

… (the rest is in the original file)
```

## corvane\_support\_guide.pdf

[Open the file](inputs/corvane_support_guide.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Corvane Hosting. Working with Corvane Support, v4.2
Page 1
Working with Corvane Support
Managed VPS customers. Version 4.2, effective 1 March 2026
1. Who looks after what
Corvane
You
Physical hosts, hypervisors, storage and network
Your application code and its database contents
Operating system, nginx, PHP-FPM and MySQL: installation,
updates and settings
Deployments, scheduled jobs you add, DNS at your registrar
Nightly server snapshots, kept 7 days
Your own monitoring and application backups
Customers have SSH access to read logs and system statistics and to deploy code. Settings in /etc are changed
by us, on request.
2. Plans
Plan
vCPU
Memory
NVMe
Per month
Managed VPS 1
1
4 GB
80 GB
$96.00
Managed VPS 2
2
8 GB
160 GB
$168.00
Managed VPS 4
4
16 GB
320 GB
$296.00
Managed VPS 8
8
32 GB
640 GB
$540.00
vCPUs on all Managed VPS plans are shared with other servers on the same host. They are not capped or
metered. We place servers so that each can use the vCPUs it pays for. CPU steal above 10% averaged over any
60 minutes, as shown by sar on your server, is treated as a platform fault and not as a limit of your plan.
3. Priorities
Priority
Use it when
First response
Updates
P1 Critical
The production site is down for everyone at the time you write.
30 minutes, 24/7
Hourly
P2 High
The production site is up but fails repeatedly or is badly degraded,
and you have no workaround.
2 hours, 24/7
Every 4 hours
P3 Normal
A fault with limited effect, or one with a workaround.
1 business day
Daily
P4 Low
Questions and planned changes.
2 business days
As needed
An authorized contact can ask for a change of priority in the ticket. Say what the effect on your business is.
4. Writing to us about a fault
The engineer who picks up your ticket may not have seen it before. Please tell us:
•
which server and site, and what visitors see
•
when it started, and each time it happened, in UTC
•
anything that changed on either side around that time
•
what you have checked and what it showed
•
what you would like us to do

--- page 2 of 2 ---
Corvane Hosting. Working with Corvane Support, v4.2
Page 2
Ticket replies are plain text in the portal, up to 6,000 characters. Formatting and tables are not kept. Put longer
material in attachments.
5. Attachments
•
Types accepted: .txt, .log, .csv, .png, .pdf. Up to 5 files for each reply, 5 MB each.
•
Send extracts that cover the fault, not whole logs. Include request IDs (rid) where you have them.
•
Attachments can be read by all Corvane support staff and by our data center partners. Do not send passwords,
keys, session or download tokens, or personal data about your visitors. In web log extracts, remove query
strings and mask the last part of visitor IP addresses.
6. Escalation to Infrastructure
Tier 1 handles the operating system and services on your server. Hosts, storage and network belong to the
Infrastructure team. Tier 1 passes a ticket to Infrastructure when the evidence points to the platform: CPU steal
above the level in section 2, disk errors, packet loss, or a fault that began with our maintenance. You may ask for
this in the ticket. Infrastructure can see host load and the other servers on the host. They can move your server to
a different host, which normally takes one restart and 10 to 15 minutes offline.
7. Restarts and approval
Outside announced maintenance and emergencies, we restart or move your server only with written approval in
the ticket from an authorized contact. Give the dates and times we may use, in UTC, and any we must avoid.
8. Availability and service credits
We aim for 99.9% availability in each calendar month. Availability is the minutes in the month less downtime,
divided by the minutes in the month.
•
Downtime is time when your site gives no response or a 5xx error because of a fault on our platform. We
accept records from an outside monitor that checks at least once a minute from two or more locations.
•
Announced maintenance inside its window does not count. Neither does downtime caused by your own
changes or deployments.
Availability in the month
Credit, as a share of that month's plan fee
Below 99.9%
10%
Below 99.5%
25%
Below 99.0%
50%
Ask for the credit in the ticket for the fault, and list the downtime. We work out the final figure after the month ends
and apply it to the next invoice. Requests must reach us within 30 days of the end of the month.
9. Closing a ticket
A ticket waiting on you closes after 72 hours without a reply. You can ask us to keep a ticket open while a fix is
being watched.
```

## error.log

[Open the file](inputs/error.log) · log, 196 KB

```
2026/07/01 06:21:16 [error] 1184#1184: *40312 FastCGI sent in stderr: "PHP message: PHP Deprecated:  Creation of dynamic property CertList::$rowClass is deprecated in /var/www/bsm/app/CertList.php on line 88" while reading response header from upstream, client: 198.19.214.36, server: www.boxspringsmetrology.com, request: "GET /portal/certificates.php HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock:", host: "www.boxspringsmetrology.com"
2026/07/01 06:21:30 [error] 1184#1184: *40318 FastCGI sent in stderr: "PHP message: PHP Deprecated:  Creation of dynamic property CertList::$rowClass is deprecated in /var/www/bsm/app/CertList.php on line 88" while reading response header from upstream, client: 198.19.214.36, server: www.boxspringsmetrology.com, request: "GET /portal/certificates.php?page=5 HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock:", host: "www.boxspringsmetrology.com"
2026/07/01 09:05:02 [error] 1184#1184: *40373 FastCGI sent in stderr: "PHP message: PHP Deprecated:  Creation of dynamic property CertList::$rowClass is deprecated in /var/www/bsm/app/CertList.php on line 88" while reading response header from upstream, client: 203.0.113.100, server: www.boxspringsmetrology.com, request: "GET /portal/certificates.php?page=8 HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock:", host: "www.boxspringsmetrology.com"
2026/07/01 13:57:44 [error] 1184#1184: *40443 FastCGI sent in stderr: "PHP message: PHP Deprecated:  Creation of dynamic property CertList::$rowClass is deprecated in /var/www/bsm/app/CertList.php on line 88" while reading response header from upstream, client: 198.19.218.191, server: www.boxspringsmetrology.com, request: "GET /portal/certificates.php?page=7 HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock:", host: "www.boxspringsmetrology.com"
2026/07/01 14:05:51 [error] 1184#1184: *40478 FastCGI sent in stderr: "PHP message: PHP Deprecated:  Creation of dynamic property CertList::$rowClass is deprecated in /var/www/bsm/app/CertList.php on line 88" while reading response header from upstream, client: 192.0.2.38, server: www.boxspringsmetrology.com, request: "GET /portal/certificates.php HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock:", host: "www.boxspringsmetrology.com"
2026/07/01 15:09:20 [error] 1184#1184: *40534 FastCGI sent in stderr: "PHP message: PHP Deprecated:  Creation of dynamic property CertList::$rowClass is deprecated in /var/www/bsm/app/CertList.php on line 88" while reading response header from upstream, client: 198.19.119.210, server: www.boxspringsmetrology.com, request: "GET /portal/certificates.php HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock:", host: "www.boxspringsmetrology.com"
2026/07/01 16:48:44 [error] 1184#1184: *40665 FastCGI sent in stderr: "PHP message: PHP Deprecated:  Creation of dynamic property CertList::$rowClass is deprecated in /var/www/bsm/app/CertList.php on line 88" while reading response header from upstream, client: 192.0.2.20, server: www.boxspringsmetrology.com, request: "GET /portal/certificates.php HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock:", host: "www.boxspringsmetrology.com"
2026/07/01 16:50:27 [error] 1184#1184: *40676 FastCGI sent in stderr: "PHP message: PHP Deprecated:  Creation of dynamic property CertList::$rowClass is deprecated in /var/www/bsm/app/CertList.php on line 88" while reading response header from upstream, client: 192.0.2.20, server: www.boxspringsmetrology.com, request: "GET /portal/certificates.php?page=6 HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock:", host: "www.boxspringsmetrology.com"
2026/07/01 17:15:19 [error] 1184#1184: *40745 FastCGI sent in stderr: "PHP message: PHP Deprecated:  Creation of dynamic property CertList::$rowClass is deprecated in /var/www/bsm/app/CertList.php on line 88" while reading response header from upstream, client: 198.51.100.137, server: www.boxspringsmetrology.com, request: "GET /portal/certificates.php HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock:", host: "www.boxspringsmetrology.com"
2026/07/01 17:15:47 [error] 1184#1184: *40750 FastCGI sent in stderr: "PHP message: PHP Deprecated:  Creation of dynamic property CertList::$rowClass is deprecated in /var/www/bsm/app/CertList.php on line 88" while reading response header from upstream, client: 198.51.100.137, server: www.boxspringsmetrology.com, request: "GET /portal/certificates.php?page=8 HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock:", host: "www.boxspringsmetrology.com"
2026/07/01 17:18:39 [error] 1184#1184: *40763 FastCGI sent in stderr: "PHP message: PHP Deprecated:  Creation of dynamic property CertList::$rowClass is deprecated in /var/www/bsm/app/CertList.php on line 88" while reading response header from upstream, client: 198.18.172.76, server: www.boxspringsmetrology.com, request: "GET /portal/certificates.php HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock:", host: "www.boxspringsmetrology.com"
2026/07/01 17:24:35 [error] 1184#1184: *40777 FastCGI sent in stderr: "PHP message: PHP Deprecated:  Creation of dynamic property CertList::$rowClass is deprecated in /var/www/bsm/app/CertList.php on line 88" while reading response header from upstream, client: 198.19.222.23, server: www.boxspringsmetrology.com, request: "GET /portal/certificates.php HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock:", host: "www.boxspringsmetrology.com"
2026/07/01 17:37:37 [error] 1184#1184: *40806 FastCGI sent in stderr: "PHP message: PHP Deprecated:  Creation of dynamic property CertList::$rowClass is deprecated in /var/www/bsm/app/CertList.php on line 88" while reading response header from upstream, client: 203.0.113.148, server: www.boxspringsmetrology.com, request: "GET /portal/certificates.php HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock:", host: "www.boxspringsmetrology.com"
2026/07/01 17:43:32 [error] 1184#1184: *40820 FastCGI sent in stderr: "PHP message: PHP Deprecated:  Creation of dynamic property CertList::$rowClass is deprecated in /var/www/bsm/app/CertList.php on line 88" while reading response header from upstream, client: 198.51.100.82, server: www.boxspringsmetrology.com, request: "GET /portal/certificates.php HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock:", host: "www.boxspringsmetrology.com"
2026/07/01 17:44:05 [error] 1184#1184: *40823 FastCGI sent in stderr: "PHP message: PHP Deprecated:  Creation of dynamic property CertList::$rowClass is deprecated in /var/www/bsm/app/CertList.php on line 88" while reading response header from upstream, client: 198.51.100.82, server: www.boxspringsmetrology.com, request: "GET /portal/certificates.php?page=7 HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock:", host: "www.boxspringsmetrology.com"
2026/07/01 17:45:14 [error] 1184#1184: *40831 FastCGI sent in stderr: "PHP message: PHP Deprecated:  Creation of dynamic property CertList::$rowClass is deprecated in /var/www/bsm/app/CertList.php on line 88" while reading response header from upstream, client: 198.51.100.82, server: www.boxspringsmetrology.com, request: "GET /portal/certificates.php?page=3 HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock:", host: "www.boxspringsmetrology.com"
2026/07/01 18:37:00 [error] 1184#1184: *41057 FastCGI sent in stderr: "PHP message: PHP Deprecated:  Creation of dynamic property CertList::$rowClass is deprecated in /var/www/bsm/app/CertList.php on line 88" while reading response header from upstream, client: 198.19.245.149, server: www.boxspringsmetrology.com, request: "GET /portal/certificates.php HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock:", host: "www.boxspringsmetrology.com"
2026/07/01 19:32:53 [error] 1184#1184: *41200 FastCGI sent in stderr: "PHP message: PHP Deprecated:  Creation of dynamic property CertList::$rowClass is deprecated in /var/www/bsm/app/CertList.php on line 88" while reading response header from upstream, client: 198.51.100.136, server: www.boxspringsmetrology.com, request: "GET /portal/certificates.php?page=6 HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock:", host: "www.boxspringsmetrology.com"
2026/07/01 19:54:38 [error] 1184#1184: *41318 FastCGI sent in stderr: "PHP message: PHP Deprecated:  Creation of dynamic property CertList::$rowClass is deprecated in /var/www/bsm/app/CertList.php on line 88" while reading response header from upstream, client: 203.0.113.76, server: www.boxspringsmetrology.com, request: "GET /portal/certificates.php HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock:", host: "www.boxspringsmetrology.com"
2026/07/01 20:27:08 [error] 1184#1184: *41420 FastCGI sent in stderr: "PHP message: PHP Deprecated:  Creation of dynamic property CertList::$rowClass is deprecated in /var/www/bsm/app/CertList.php on line 88" while reading response header from upstream, client: 198.18.211.224, server: www.boxspringsmetrology.com, request: "GET /portal/certificates.php HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock:", host: "www.boxspringsmetrology.com"
2026/07/01 21:56:15 [error] 1184#1184: *41767 FastCGI sent in stderr: "PHP message: PHP Deprecated:  Creation of dynamic property CertList::$rowClass is deprecated in /var/www/bsm/app/CertList.php on line 88" while reading response header from upstream, client: 203.0.113.169, server: www.boxspringsmetrology.com, request: "GET /portal/certificates.php HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock:", host: "www.boxspringsmetrology.com"
2026/07/01 22:54:47 [error] 1184#1184: *41837 FastCGI sent in stderr: "PHP message: PHP Deprecated:  Creation of dynamic property CertList::$rowClass is deprecated in /var/www/bsm/app/CertList.php on line 88" while reading response header from upstream, client: 192.0.2.129, server: www.boxspringsmetrology.com, request: "GET /portal/certificates.php HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock:", host: "www.boxspringsmetrology.com"
2026/07/01 22:56:14 [error] 1184#1184: *41859 FastCGI sent in stderr: "PHP message: PHP Deprecated:  Creation of dynamic property CertList::$rowClass is deprecated in /var/www/bsm/app/CertList.php on line 88" while reading response header from upstream, client: 203.0.113.213, server: www.boxspringsmetrology.com, request: "GET /portal/certificates.php HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock:", host: "www.boxspringsmetrology.com"
2026/07/01 23:08:15 [error] 1184#1184: *41876 FastCGI sent in stderr: "PHP message: PHP Deprecated:  Creation of dynamic property CertList::$rowClass is deprecated in /var/www/bsm/app/CertList.php on line 88" while reading response header from upstream, client: 198.19.222.23, server: www.boxspringsmetrology.com, request: "GET /portal/certificates.php HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock:", host: "www.boxspringsmetrology.com"
2026/07/01 23:10:51 [error] 1184#1184: *41889 FastCGI sent in stderr: "PHP message: PHP Deprecated:  Creation of dynamic property CertList::$rowClass is deprecated in /var/www/bsm/app/CertList.php on line 88" while reading response header from upstream, client: 198.19.222.23, server: www.boxspringsmetrology.com, request: "GET /portal/certificates.php?page=6 HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock:", host: "www.boxspringsmetrology.com"
2026/07/01 23:19:07 [error] 1184#1184: *41900 FastCGI sent in stderr: "PHP message: PHP Deprecated:  Creation of dynamic property CertList::$rowClass is deprecated in /var/www/bsm/app/CertList.php on line 88" while reading response header from upstream, client: 198.19.202.54, server: www.boxspringsmetrology.com, request: "GET /portal/certificates.php HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock:", host: "www.boxspringsmetrology.com"

… (the rest is in the original file)
```

## php-fpm.log

[Open the file](inputs/php-fpm.log) · log, 6 KB

```
[02-Jul-2026 23:40:37] NOTICE: Reloading in progress ...
[02-Jul-2026 23:40:37] NOTICE: using inherited socket fd=8, "/run/php/php8.3-fpm.sock"
[02-Jul-2026 23:40:37] NOTICE: fpm is running, pid 1021
[02-Jul-2026 23:40:37] NOTICE: ready to handle connections
[02-Jul-2026 23:44:42] NOTICE: Reloading in progress ...
[02-Jul-2026 23:44:42] NOTICE: using inherited socket fd=8, "/run/php/php8.3-fpm.sock"
[02-Jul-2026 23:44:42] NOTICE: fpm is running, pid 1021
[02-Jul-2026 23:44:42] NOTICE: ready to handle connections
[09-Jul-2026 07:37:57] NOTICE: Terminating ...
[09-Jul-2026 07:37:57] NOTICE: exiting, bye-bye!
[09-Jul-2026 07:47:00] NOTICE: fpm is running, pid 844
[09-Jul-2026 07:47:00] NOTICE: ready to handle connections
[09-Jul-2026 07:47:00] NOTICE: systemd monitor interval set to 10000ms
[09-Jul-2026 17:17:29] WARNING: [pool www] seems busy (you may need to increase pm.start_servers, or pm.min/max_spare_servers), spawning 8 children, there are 0 idle, and 9 total children
[09-Jul-2026 17:18:23] WARNING: [pool www] server reached pm.max_children setting (12), consider raising it
[09-Jul-2026 17:23:24] WARNING: [pool www] server reached pm.max_children setting (12), consider raising it
[09-Jul-2026 21:08:56] WARNING: [pool www] seems busy (you may need to increase pm.start_servers, or pm.min/max_spare_servers), spawning 8 children, there are 0 idle, and 9 total children
[09-Jul-2026 21:10:06] WARNING: [pool www] server reached pm.max_children setting (12), consider raising it
[10-Jul-2026 15:50:30] WARNING: [pool www] seems busy (you may need to increase pm.start_servers, or pm.min/max_spare_servers), spawning 8 children, there are 0 idle, and 9 total children
[10-Jul-2026 15:51:18] WARNING: [pool www] server reached pm.max_children setting (12), consider raising it
[10-Jul-2026 15:55:39] WARNING: [pool www] server reached pm.max_children setting (12), consider raising it
[10-Jul-2026 16:00:54] WARNING: [pool www] server reached pm.max_children setting (12), consider raising it
[10-Jul-2026 18:25:48] WARNING: [pool www] seems busy (you may need to increase pm.start_servers, or pm.min/max_spare_servers), spawning 8 children, there are 0 idle, and 9 total children
[10-Jul-2026 18:26:44] WARNING: [pool www] server reached pm.max_children setting (12), consider raising it
[10-Jul-2026 18:32:14] WARNING: [pool www] server reached pm.max_children setting (12), consider raising it
[10-Jul-2026 22:06:03] WARNING: [pool www] seems busy (you may need to increase pm.start_servers, or pm.min/max_spare_servers), spawning 8 children, there are 0 idle, and 9 total children
[10-Jul-2026 22:06:56] WARNING: [pool www] server reached pm.max_children setting (12), consider raising it
[10-Jul-2026 22:13:27] WARNING: [pool www] server reached pm.max_children setting (12), consider raising it
[10-Jul-2026 22:19:16] WARNING: [pool www] server reached pm.max_children setting (12), consider raising it
[13-Jul-2026 15:35:23] WARNING: [pool www] seems busy (you may need to increase pm.start_servers, or pm.min/max_spare_servers), spawning 8 children, there are 0 idle, and 9 total children
[13-Jul-2026 15:36:11] WARNING: [pool www] server reached pm.max_children setting (12), consider raising it
[13-Jul-2026 15:41:43] WARNING: [pool www] server reached pm.max_children setting (12), consider raising it
[13-Jul-2026 18:09:25] WARNING: [pool www] seems busy (you may need to increase pm.start_servers, or pm.min/max_spare_servers), spawning 8 children, there are 0 idle, and 9 total children
[13-Jul-2026 18:09:54] WARNING: [pool www] server reached pm.max_children setting (12), consider raising it
[13-Jul-2026 18:16:08] WARNING: [pool www] server reached pm.max_children setting (12), consider raising it
[13-Jul-2026 21:21:39] WARNING: [pool www] seems busy (you may need to increase pm.start_servers, or pm.min/max_spare_servers), spawning 8 children, there are 0 idle, and 9 total children
[13-Jul-2026 21:22:19] WARNING: [pool www] server reached pm.max_children setting (12), consider raising it
[13-Jul-2026 21:28:07] WARNING: [pool www] server reached pm.max_children setting (12), consider raising it
[14-Jul-2026 15:14:55] WARNING: [pool www] seems busy (you may need to increase pm.start_servers, or pm.min/max_spare_servers), spawning 8 children, there are 0 idle, and 9 total children
[14-Jul-2026 15:15:53] WARNING: [pool www] server reached pm.max_children setting (12), consider raising it
[14-Jul-2026 15:20:58] WARNING: [pool www] server reached pm.max_children setting (12), consider raising it
[14-Jul-2026 17:06:03] WARNING: [pool www] seems busy (you may need to increase pm.start_servers, or pm.min/max_spare_servers), spawning 8 children, there are 0 idle, and 9 total children
[14-Jul-2026 17:06:30] WARNING: [pool www] server reached pm.max_children setting (12), consider raising it
[14-Jul-2026 17:12:09] WARNING: [pool www] server reached pm.max_children setting (12), consider raising it
[14-Jul-2026 17:18:53] WARNING: [pool www] server reached pm.max_children setting (12), consider raising it
[14-Jul-2026 20:30:17] WARNING: [pool www] seems busy (you may need to increase pm.start_servers, or pm.min/max_spare_servers), spawning 8 children, there are 0 idle, and 9 total children
[14-Jul-2026 20:31:06] WARNING: [pool www] server reached pm.max_children setting (12), consider raising it
[14-Jul-2026 20:36:29] WARNING: [pool www] server reached pm.max_children setting (12), consider raising it
[14-Jul-2026 20:42:54] WARNING: [pool www] server reached pm.max_children setting (12), consider raising it
[14-Jul-2026 20:48:35] WARNING: [pool www] server reached pm.max_children setting (12), consider raising it
[14-Jul-2026 22:46:58] WARNING: [pool www] seems busy (you may need to increase pm.start_servers, or pm.min/max_spare_servers), spawning 8 children, there are 0 idle, and 9 total children
[14-Jul-2026 22:47:56] WARNING: [pool www] server reached pm.max_children setting (12), consider raising it
[14-Jul-2026 22:52:49] WARNING: [pool www] server reached pm.max_children setting (12), consider raising it
```

## sar\_jul01-14.txt

[Open the file](inputs/sar_jul01-14.txt) · text, 447 KB

```
$ for d in 01 02 03 04 05 06 07 08 09 10 11 12 13 14; do S_TIME_FORMAT=ISO LC_TIME=C sar -u -q -r -f /var/log/sysstat/sa$d; done

Linux 6.8.0-64-generic (bsm-web01) 	2026-07-01 	_x86_64_	(2 CPU)

00:00:01        CPU     %user     %nice   %system   %iowait    %steal     %idle
00:10:01        all      2.52      0.00      0.81      0.42      0.10     96.15
00:20:01        all      2.39      0.00      0.84      0.35      0.05     96.37
00:30:01        all      2.29      0.00      0.77      0.34      0.04     96.56
00:40:01        all      1.80      0.00      0.85      0.31      0.05     96.99
00:50:01        all      1.96      0.00      0.73      0.35      0.04     96.92
01:00:01        all      1.66      0.00      0.83      0.34      0.04     97.13
01:10:01        all      1.93      0.00      0.74      0.37      0.00     96.96
01:20:01        all      2.19      0.00      0.87      0.37      0.07     96.50
01:30:01        all      2.17      0.00      0.81      0.37      0.05     96.60
01:40:01        all      2.24      0.00      0.79      0.38      0.06     96.53
01:50:01        all      1.88      0.00      0.83      0.37      0.07     96.85
02:00:01        all      2.12      0.00      0.76      0.34      0.02     96.76
02:10:01        all      2.21      0.00      0.87      0.35      0.07     96.50
02:20:01        all      2.07      0.00      0.80      0.35      0.05     96.73
02:30:01        all      2.24      0.00      0.70      0.37      0.08     96.61
02:40:01        all      1.81      0.00      0.81      0.36      0.06     96.96
02:50:01        all      2.05      0.00      0.72      0.36      0.03     96.84
03:00:01        all      2.19      0.00      0.75      0.35      0.04     96.67
03:10:01        all      2.07      0.00      0.74      0.32      0.05     96.82
03:20:01        all      2.18      0.00      0.73      0.38      0.02     96.69
03:30:01        all      2.24      0.00      0.82      0.36      0.09     96.49
03:40:01        all      2.36      0.00      0.76      0.41      0.02     96.45
03:50:01        all      2.26      0.00      0.73      0.32      0.07     96.62
04:00:01        all      1.92      0.00      0.89      0.45      0.02     96.72
04:10:01        all      1.93      0.00      0.82      0.36      0.05     96.84
04:20:01        all      2.54      0.00      0.71      0.38      0.09     96.28
04:30:01        all      2.13      0.00      0.78      0.33      0.04     96.72
04:40:01        all      2.05      0.00      0.75      0.37      0.04     96.79
04:50:01        all      2.11      0.00      0.79      0.38      0.04     96.68
05:00:01        all      2.28      0.00      0.79      0.37      0.07     96.49
05:10:01        all      2.03      0.00      0.78      0.36      0.03     96.80
05:20:01        all      1.91      0.00      0.78      0.36      0.00     96.95
05:30:01        all      2.02      0.00      0.83      0.36      0.05     96.74
05:40:01        all      2.17      0.00      0.81      0.33      0.04     96.65
05:50:01        all      2.10      0.00      0.78      0.36      0.01     96.75
06:00:01        all      1.98      0.00      0.81      0.37      0.06     96.78
06:10:01        all      2.11      0.00      0.74      0.34      0.10     96.71
06:20:01        all      1.63      0.00      0.79      0.38      0.02     97.18
06:30:01        all      2.07      0.00      0.79      0.39      0.02     96.73
06:40:01        all      2.25      0.00      0.79      0.41      0.07     96.48
06:50:01        all      2.30      0.00      0.68      0.33      0.05     96.64
07:00:01        all      2.36      0.00      0.84      0.39      0.01     96.40
07:10:01        all      2.22      0.00      0.80      0.42      0.10     96.46
07:20:01        all      2.03      0.00      0.73      0.35      0.02     96.87
07:30:01        all      2.24      0.00      0.73      0.35      0.08     96.60
07:40:01        all      2.27      0.00      0.86      0.39      0.08     96.40
07:50:01        all      2.40      0.00      0.81      0.35      0.06     96.38
08:00:01        all      2.44      0.00      0.78      0.34      0.04     96.40
08:10:01        all      2.57      0.00      0.79      0.34      0.01     96.29
08:20:01        all      1.96      0.00      0.75      0.33      0.06     96.90
08:30:01        all      2.34      0.00      0.74      0.37      0.04     96.51
08:40:01        all      1.94      0.00      0.81      0.35      0.06     96.84
08:50:01        all      2.02      0.00      0.78      0.32      0.01     96.87
09:00:01        all      2.23      0.00      0.76      0.40      0.04     96.57
09:10:01        all      1.87      0.00      0.73      0.36      0.03     97.01
09:20:01        all      2.24      0.00      0.80      0.36      0.11     96.49
09:30:01        all      1.96      0.00      0.76      0.32      0.04     96.92
09:40:01        all      2.06      0.00      0.80      0.43      0.05     96.66
09:50:01        all      2.29      0.00      0.78      0.35      0.05     96.53
10:00:01        all      2.46      0.00      0.81      0.40      0.04     96.29
10:10:01        all      1.97      0.00      0.82      0.34      0.03     96.84
10:20:01        all     16.54      0.00      3.09      5.84      0.05     74.48
10:30:01        all     30.54      0.00      5.26     12.05      0.01     52.14
10:40:01        all      8.24      0.00      1.62      2.40      0.07     87.67
10:50:01        all      1.76      0.00      0.78      0.35      0.05     97.06
11:00:01        all      2.40      0.00      0.73      0.37      0.07     96.43
11:10:01        all      2.19      0.00      0.78      0.37      0.06     96.60
11:20:01        all      2.23      0.00      0.74      0.33      0.05     96.65
11:30:01        all      2.27      0.00      0.81      0.34      0.00     96.58
11:40:01        all      2.32      0.00      0.80      0.35      0.00     96.53
11:50:01        all      2.03      0.00      0.80      0.35      0.09     96.73
12:00:01        all      1.79      0.00      0.71      0.36      0.02     97.12
12:10:01        all      2.47      0.00      0.87      0.38      0.06     96.22
12:20:01        all      1.76      0.00      0.79      0.39      0.03     97.03
12:30:01        all      2.21      0.00      0.76      0.37      0.02     96.64
12:40:01        all      2.41      0.00      0.80      0.38      0.04     96.37
12:50:01        all      2.23      0.00      0.80      0.33      0.01     96.63
13:00:01        all      2.29      0.00      0.84      0.39      0.04     96.44
13:10:01        all      2.39      0.00      0.72      0.36      0.06     96.47
13:20:01        all      1.96      0.00      0.84      0.38      0.12     96.70
13:30:01        all      2.59      0.00      0.89      0.38      0.06     96.08
13:40:01        all      2.41      0.00      0.89      0.37      0.05     96.28
13:50:01        all      2.88      0.00      0.89      0.39      0.08     95.76
14:00:01        all      2.63      0.00      0.93      0.36      0.05     96.03
14:10:01        all      2.81      0.00      1.00      0.39      0.00     95.80
14:20:01        all      3.54      0.00      1.03      0.42      0.01     95.00
14:30:01        all      3.84      0.00      1.13      0.45      0.05     94.53
14:40:01        all      3.94      0.00      1.12      0.42      0.06     94.46
14:50:01        all      4.53      0.00      1.22      0.43      0.08     93.74
15:00:01        all      4.98      0.00      1.39      0.48      0.08     93.07
15:10:01        all      5.51      0.00      1.45      0.50      0.04     92.50
15:20:01        all      5.19      0.00      1.51      0.53      0.05     92.72
15:30:01        all      6.78      0.00      1.63      0.50      0.06     91.03
15:40:01        all      5.95      0.00      1.69      0.56      0.01     91.79
15:50:01        all      7.42      0.00      1.76      0.55      0.07     90.20
16:00:01        all      7.46      0.00      1.82      0.57      0.01     90.14
16:10:01        all      7.52      0.00      1.94      0.60      0.05     89.89
16:20:01        all      8.74      0.00      1.95      0.58      0.03     88.70
16:30:01        all      8.98      0.00      2.10      0.64      0.04     88.24
16:40:01        all      8.64      0.00      2.01      0.66      0.06     88.63
16:50:01        all      8.87      0.00      2.13      0.71      0.05     88.24
17:00:01        all      8.90      0.00      2.05      0.63      0.06     88.36
17:10:01        all      9.25      0.00      2.12      0.59      0.04     88.00
17:20:01        all      8.17      0.00      2.18      0.60      0.07     88.98
17:30:01        all      7.98      0.00      2.09      0.59      0.03     89.31
17:40:01        all      7.84      0.00      1.99      0.61      0.07     89.49
17:50:01        all      8.30      0.00      1.93      0.60      0.09     89.08
18:00:01        all      7.15      0.00      1.86      0.57      0.01     90.41
18:10:01        all      7.31      0.00      1.78      0.56      0.07     90.28
18:20:01        all      6.87      0.00      1.80      0.56      0.05     90.72
18:30:01        all      6.75      0.00      1.70      0.56      0.05     90.94
18:40:01        all      6.17      0.00      1.63      0.54      0.04     91.62
18:50:01        all      6.68      0.00      1.73      0.52      0.04     91.03
19:00:01        all      6.36      0.00      1.64      0.51      0.03     91.46
19:10:01        all      6.85      0.00      1.68      0.56      0.05     90.86
19:20:01        all      6.72      0.00      1.68      0.55      0.03     91.02
19:30:01        all      6.32      0.00      1.68      0.57      0.04     91.39
19:40:01        all      6.96      0.00      1.69      0.57      0.06     90.72
19:50:01        all      7.51      0.00      1.76      0.56      0.00     90.17
20:00:01        all      7.71      0.00      1.84      0.57      0.06     89.82
20:10:01        all      6.94      0.00      1.88      0.56      0.02     90.60
20:20:01        all      7.67      0.00      2.04      0.56      0.02     89.71
20:30:01        all      8.40      0.00      1.94      0.64      0.05     88.97
20:40:01        all      7.66      0.00      2.03      0.64      0.02     89.65
20:50:01        all      7.75      0.00      2.08      0.61      0.05     89.51
21:00:01        all      8.74      0.00      2.00      0.59      0.05     88.62
21:10:01        all      8.97      0.00      1.96      0.59      0.04     88.44
21:20:01        all      7.90      0.00      1.91      0.57      0.00     89.62
21:30:01        all      7.50      0.00      1.99      0.61      0.04     89.86
21:40:01        all      7.36      0.00      1.90      0.62      0.04     90.08
21:50:01        all      6.99      0.00      1.79      0.55      0.01     90.66
22:00:01        all      7.17      0.00      1.74      0.52      0.04     90.53
22:10:01        all      6.30      0.00      1.58      0.54      0.03     91.55
22:20:01        all      6.02      0.00      1.71      0.55      0.07     91.65
22:30:01        all      5.40      0.00      1.35      0.53      0.03     92.69
22:40:01        all      4.63      0.00      1.33      0.52      0.02     93.50
22:50:01        all      4.61      0.00      1.26      0.44      0.06     93.63
23:00:01        all      3.97      0.00      1.24      0.43      0.05     94.31
23:10:01        all      3.84      0.00      1.12      0.47      0.05     94.52
23:20:01        all      3.47      0.00      1.14      0.41      0.13     94.85
23:30:01        all      3.24      0.00      0.89      0.41      0.04     95.42
23:40:01        all      3.25      0.00      0.92      0.38      0.03     95.42
23:50:01        all      2.66      0.00      0.92      0.35      0.03     96.04
Average:      all      4.31      0.00      1.21      0.57      0.05     93.87

00:00:01    runq-sz  plist-sz   ldavg-1   ldavg-5  ldavg-15   blocked
00:10:01          1       189      0.23      0.21      0.20         0
00:20:01          1       185      0.30      0.25      0.23         0
00:30:01          0       190      0.17      0.21      0.22         0
00:40:01          0       185      0.28      0.22      0.22         0
00:50:01          0       192      0.24      0.20      0.21         0
01:00:01          0       191      0.18      0.25      0.24         0
01:10:01          0       190      0.29      0.20      0.20         0
01:20:01          0       191      0.28      0.24      0.21         0
01:30:01          0       188      0.22      0.20      0.19         0
01:40:01          0       186      0.09      0.13      0.17         0
01:50:01          0       185      0.16      0.16      0.17         0
02:00:01          0       190      0.18      0.19      0.18         0
02:10:01          1       186      0.23      0.20      0.18         0
02:20:01          0       188      0.14      0.18      0.19         0
02:30:01          0       187      0.19      0.17      0.18         0
02:40:01          0       190      0.31      0.26      0.22         0
02:50:01          0       187      0.15      0.20      0.21         0
03:00:01          0       189      0.05      0.14      0.18         0
03:10:01          1       187      0.33      0.25      0.22         0
03:20:01          0       190      0.15      0.18      0.19         0
03:30:01          0       187      0.14      0.14      0.16         0
03:40:01          0       191      0.19      0.19      0.18         0
03:50:01          1       185      0.23      0.22      0.20         0
04:00:01          0       189      0.14      0.16      0.18         0
04:10:01          0       185      0.15      0.18      0.18         0
04:20:01          0       192      0.24      0.20      0.19         0
04:30:01          0       187      0.23      0.23      0.21         0
04:40:01          0       190      0.18      0.21      0.21         0
04:50:01          0       190      0.07      0.14      0.17         0
05:00:01          0       189      0.16      0.13      0.15         0
05:10:01          0       185      0.20      0.24      0.21         0
05:20:01          0       190      0.17      0.19      0.19         0
05:30:01          0       188      0.22      0.26      0.23         0
05:40:01          0       189      0.15      0.19      0.21         0
05:50:01          1       186      0.21      0.20      0.21         0
06:00:01          0       192      0.29      0.26      0.23         0
06:10:01          0       187      0.16      0.22      0.23         0
06:20:01          0       189      0.16      0.24      0.24         0
06:30:01          0       190      0.26      0.24      0.24         0
06:40:01          0       192      0.16      0.16      0.20         0
06:50:01          0       190      0.25      0.15      0.17         0
07:00:01          0       189      0.18      0.19      0.18         0
07:10:01          0       187      0.30      0.21      0.19         0
07:20:01          0       189      0.27      0.20      0.20         0
07:30:01          0       191      0.34      0.29      0.24         0
07:40:01          0       189      0.32      0.26      0.24         0
07:50:01          1       192      0.23      0.19      0.22         0
08:00:01          1       190      0.14      0.21      0.22         0
08:10:01          0       189      0.17      0.21      0.22         0
08:20:01          0       189      0.18      0.24      0.23         0
08:30:01          0       186      0.19      0.18      0.21         0
08:40:01          0       189      0.30      0.24      0.22         0
08:50:01          0       189      0.22      0.19      0.20         0
09:00:01          0       190      0.31      0.23      0.21         0
09:10:01          1       190      0.13      0.16      0.18         0
09:20:01          0       192      0.13      0.17      0.17         0
09:30:01          0       185      0.30      0.22      0.19         0
09:40:01          0       185      0.09      0.15      0.18         0
09:50:01          0       186      0.24      0.19      0.18         0
10:00:01          0       190      0.15      0.22      0.21         0
10:10:01          0       190      0.16      0.17      0.18         0
10:20:01          0       190      0.06      0.19      0.20         0
10:30:01          0       186      0.08      0.17      0.19         0
10:40:01          0       190      0.06      0.11      0.16         0
10:50:01          0       190      0.33      0.23      0.19         0
11:00:01          0       186      0.26      0.24      0.20         0
11:10:01          0       192      0.27      0.24      0.21         0
11:20:01          0       192      0.11      0.15      0.18         0
11:30:01          0       190      0.15      0.19      0.19         0
11:40:01          0       186      0.33      0.23      0.20         0
11:50:01          0       190      0.28      0.18      0.18         0
12:00:01          1       187      0.17      0.15      0.16         0
12:10:01          0       192      0.26      0.19      0.18         0
12:20:01          0       191      0.18      0.18      0.18         0
12:30:01          0       188      0.07      0.14      0.18         0
12:40:01          0       191      0.34      0.28      0.23         0
12:50:01          0       186      0.23      0.26      0.24         0
13:00:01          0       189      0.14      0.20      0.21         0
13:10:01          0       192      0.18      0.14      0.17         0
13:20:01          0       188      0.16      0.18      0.17         0
13:30:01          0       187      0.28      0.23      0.21         0
13:40:01          0       190      0.07      0.18      0.20         0
13:50:01          0       191      0.23      0.23      0.22         0
14:00:01          0       185      0.25      0.23      0.23         0
14:10:01          0       186      0.11      0.16      0.20         0
14:20:01          0       188      0.30      0.28      0.24         0
14:30:01          0       188      0.41      0.29      0.26         0
14:40:01          0       191      0.43      0.30      0.28         0
14:50:01          0       190      0.29      0.25      0.26         0
15:00:01          0       185      0.36      0.29      0.27         0
15:10:01          0       192      0.23      0.40      0.35         0
15:20:01          1       190      0.42      0.38      0.36         0
15:30:01          0       185      0.15      0.30      0.33         0
15:40:01          1       186      0.62      0.41      0.37         0
15:50:01          0       189      0.27      0.32      0.35         0
16:00:01          0       190      0.72      0.50      0.41         0
16:10:01          0       189      0.70      0.51      0.44         0
16:20:01          1       189      0.67      0.47      0.43         0
16:30:01          0       189      0.70      0.59      0.50         0
16:40:01          0       185      0.23      0.43      0.48         0
16:50:01          0       192      0.82      0.59      0.51         0
17:00:01          1       189      0.80      0.68      0.58         0
17:10:01          0       192      0.74      0.73      0.64         0
17:20:01          0       192      0.48      0.57      0.59         0
17:30:01          0       191      0.15      0.37      0.49         0
17:40:01          0       192      0.49      0.46      0.50         0
17:50:01          0       193      0.80      0.66      0.56         0
18:00:01          0       189      0.64      0.55      0.53         0
18:10:01          0       189      0.27      0.45      0.49         0
18:20:01          0       191      0.17      0.35      0.43         0
18:30:01          0       188      0.43      0.39      0.41         0
18:40:01          0       191      0.48      0.41      0.41         0
18:50:01          0       188      0.13      0.22      0.32         0
19:00:01          1       192      0.41      0.27      0.29         0
19:10:01          0       186      0.31      0.37      0.36         0
19:20:01          0       186      0.43      0.48      0.43         0

… (the rest is in the original file)
```

## server\_notes.md

[Open the file](inputs/server_notes.md) · text, 2 KB

# bsm-web01 notes (Ravi)

Last updated 14 Jul 2026

## Stack

- Corvane Managed VPS 2, Ubuntu 24.04, nginx, PHP 8.3 (FPM), MySQL 8.0. Server clock is UTC.
- Main site, customer portal and quote form all run from `/var/www/bsm`. Pages are PHP. No CDN or proxy in front.
- `/portal/cert.php` reads the stored certificate, stamps the download date on it and sends the PDF.
- `/healthz.php` prints `ok` and exits. It loads none of our code and makes no database call.
- PHP-FPM: `pm = dynamic`, `pm.max_children = 12`. nginx `fastcgi_read_timeout 60s`. Both set by Corvane when the server was built (Mar 2025), not touched since.

## Logs

Copied 14 Jul, about 5:10 pm. They cover 1 Jul 00:00 to 14 Jul 23:59 UTC.

| File | What it is |
|---|---|
| `access.log` | nginx access log, UTC. Static files and `/healthz.php` are not logged |
| `error.log` | nginx error log, includes PHP messages, UTC |
| `php-fpm.log` | PHP-FPM service log, UTC |
| `sar_jul01-14.txt` | sysstat CPU, load and memory, 10 minute averages, UTC. The time on each line is the end of the interval |
| `uptime_monitor_incidents.csv` | Outside monitor, all incidents 1 to 14 Jul. Our account is set to Pacific time |

End of each access log line: `rt` = total request time in seconds, `urt` = time waiting for PHP, `rid` = request ID. The log line is written when the request finishes.

`k=` in a `cert.php` address is the download token. Whoever has the link can open that certificate for 30 days, no login.

## Deployments and changes, 2026

| Date (Pacific) | Change |
|---|---|
| 12 May | Portal 3.6: due list page |
| 9 Jun | Accreditation page, new scope PDF |
| 2 Jul, 4:40 to 4:44 pm | Portal 3.7: certificate list paging. Site in maintenance mode (503) during the deployment |

Nothing since 2 Jul. No changes to cron, database schema or settings.

## Scheduled jobs (ours)

| Time (UTC) | Job |
|---|---|
| 10:15 daily | Database and certificate store backup to off-site storage |

## To do

- `CertList.php` line 88, dynamic property notice. There since we moved here from PHP 7.4 in Mar 2025. Harmless, the page still loads. Fix goes in portal 3.8 (August).

## ticket\_CV-448217.pdf

[Open the file](inputs/ticket_CV-448217.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Corvane Hosting support portal. Printed 15 Jul 2026, 15:40 UTC
Page 1
Ticket CV-448217
Website slow and 504 errors
Account
Box Springs Metrology, Inc. (BSM-2291), Riverside, CA
Service
Managed VPS 2 (2 vCPU / 8 GB / 160 GB NVMe), $168.00 per month
Server
bsm-web01, LAX, currently on hypervisor hv-lax-31
Authorized contacts
Susan Little, Operations Manager (account owner); Ravi Mejia, Web Developer (technical)
Other users
Brittany Murphy (can open and read tickets)
Priority
P3 Normal
Assigned
Lars Mitchell, Support Tier 1
Status
Waiting on customer. Closes automatically Fri 17 Jul 2026, 17:20 UTC if there is no reply.
Brittany Murphy
Fri 10 Jul 2026, 16:21 UTC
Hi, our website has been really slow since yesterday and this morning customers are telling us they get a page
that says 504 Gateway Time-out when they try to get their calibration certificates. It comes and goes. Can you
please fix? Thank you, Brittany
Lars Mitchell, Corvane Support
Fri 10 Jul 2026, 17:48 UTC
Hi Brittany, thanks for getting in touch. I checked bsm-web01 just now and the site loads normally for me, and all
services are running. Could you tell me the times it happened and which pages? Regards, Lars
Brittany Murphy
Mon 13 Jul 2026, 18:34 UTC
Hi Lars, it just did it again, about 11 to 11:20 this morning our time. It's the customer portal, people can't log in or it
just spins. It was also bad Friday afternoon. Thanks
Lars Mitchell, Corvane Support
Tue 14 Jul 2026, 17:20 UTC
Hi Brittany, I have been through the server and this looks like an application and capacity issue and not a hosting
fault. What I found:
•
The web server error log has repeated PHP Deprecated messages from your code (CertList.php line 88). Your
developer should fix these.
•
PHP-FPM has logged "server reached pm.max_children setting (12)" many times. That means more
requests are arriving than the plan can handle, so your traffic has outgrown Managed VPS 2.
•
Host monitoring for hv-lax-31 is green.
I recommend moving to Managed VPS 4 (4 vCPU / 16 GB, $296.00 per month). We can do the resize on the
same host with one short restart.
If you think it is something else, please send us:
1.
Exact times of the failures in UTC, with a few request IDs we can trace.
2.
Which pages are affected: the whole site, or only the certificate downloads?
3.
Is it everyone, or only certain users or networks?

--- page 2 of 2 ---
Corvane Hosting support portal. Printed 15 Jul 2026, 15:40 UTC
Page 2
4.
Has anything been deployed or changed on your side since the start of July?
5.
Do you want to go ahead with the upgrade? Either way, when may we restart the server if we need to?
Without a reply this ticket will close on Friday. Regards, Lars
Notices for this service
MN-20260709-LAX: Server relocation, hv-lax-14 to hv-lax-31
Posted
Wed 1 Jul 2026, 18:00 UTC
Window
Thu 9 Jul 2026, 07:00 to 09:00 UTC
Affects
bsm-web01 (and other servers on hv-lax-14)
Reason
hv-lax-14 has reached end of life and is being retired.
What happens
Your server is shut down, moved to hv-lax-31 and started again. Expect up to 15 minutes offline. Your
IP address, disk contents and configuration do not change. You do not need to do anything.
Update (UTC)
Detail
9 Jul 07:02
Maintenance started.
9 Jul 07:38
bsm-web01 shut down for relocation.
9 Jul 07:47
bsm-web01 started on hv-lax-31. Services checked.
9 Jul 08:51
All relocations complete. Maintenance closed.
10 Jul 22:30
hv-lax-14 powered off and removed from service.
Earlier notices
Notice
Date
Summary
MN-20260616-LAX
16 Jun 2026
Control panel update. No server impact.
MN-20260421-ALL
21 Apr 2026
Kernel and PHP security updates, managed servers. One restart.
```

## uptime\_monitor\_incidents.csv

[Open the file](inputs/uptime_monitor_incidents.csv) · CSV table, 2 KB

| Incident ID | Monitor | Check URL | Check interval | Started (America/Los\_Angeles) | Resolved (America/Los\_Angeles) | Duration (min) | Cause | Failing locations |
|---|---|---|---|---|---|---|---|---|
| INC-88875 | BSM website | https://www.boxspringsmetrology.com/healthz.php | 60 s | 2026-07-02 16:40:57 | 2026-07-02 16:44:57 | 4 | HTTP 503 | Los Angeles; Dallas |
| INC-88951 | BSM website | https://www.boxspringsmetrology.com/healthz.php | 60 s | 2026-07-09 00:38:06 | 2026-07-09 00:47:06 | 9 | Connection refused | Los Angeles; Dallas |
| INC-89586 | BSM website | https://www.boxspringsmetrology.com/healthz.php | 60 s | 2026-07-09 10:14:08 | 2026-07-09 10:26:08 | 12 | Timeout (30 s) | Los Angeles; Dallas |
| INC-90323 | BSM website | https://www.boxspringsmetrology.com/healthz.php | 60 s | 2026-07-09 14:06:08 | 2026-07-09 14:15:08 | 9 | Timeout (30 s) | Los Angeles; Dallas |
| INC-90525 | BSM website | https://www.boxspringsmetrology.com/healthz.php | 60 s | 2026-07-10 08:47:26 | 2026-07-10 09:01:26 | 14 | Timeout (30 s) | Los Angeles; Dallas |
| INC-91006 | BSM website | https://www.boxspringsmetrology.com/healthz.php | 60 s | 2026-07-10 11:22:56 | 2026-07-10 11:33:56 | 11 | Timeout (30 s) | Los Angeles; Dallas |
| INC-91699 | BSM website | https://www.boxspringsmetrology.com/healthz.php | 60 s | 2026-07-10 15:03:13 | 2026-07-10 15:20:13 | 17 | Timeout (30 s) | Los Angeles; Dallas |
| INC-92141 | BSM website | https://www.boxspringsmetrology.com/healthz.php | 60 s | 2026-07-11 10:31:50 | 2026-07-11 10:37:50 | 6 | Timeout (30 s) | Los Angeles; Dallas |
| INC-93003 | BSM website | https://www.boxspringsmetrology.com/healthz.php | 60 s | 2026-07-13 08:32:54 | 2026-07-13 08:45:54 | 13 | Timeout (30 s) | Los Angeles; Dallas |
| INC-93783 | BSM website | https://www.boxspringsmetrology.com/healthz.php | 60 s | 2026-07-13 11:05:45 | 2026-07-13 11:21:45 | 16 | Timeout (30 s) | Los Angeles; Dallas |
| INC-94344 | BSM website | https://www.boxspringsmetrology.com/healthz.php | 60 s | 2026-07-13 14:18:57 | 2026-07-13 14:30:57 | 12 | Timeout (30 s) | Los Angeles; Dallas |
| INC-94764 | BSM website | https://www.boxspringsmetrology.com/healthz.php | 60 s | 2026-07-14 08:11:22 | 2026-07-14 08:26:22 | 15 | Timeout (30 s) | Los Angeles; Dallas |
| INC-95361 | BSM website | https://www.boxspringsmetrology.com/healthz.php | 60 s | 2026-07-14 10:02:19 | 2026-07-14 10:21:19 | 19 | Timeout (30 s) | Los Angeles; Dallas |
| INC-95856 | BSM website | https://www.boxspringsmetrology.com/healthz.php | 60 s | 2026-07-14 13:27:41 | 2026-07-14 13:48:41 | 21 | Timeout (30 s) | Los Angeles; Dallas |
| INC-96410 | BSM website | https://www.boxspringsmetrology.com/healthz.php | 60 s | 2026-07-14 15:44:16 | 2026-07-14 15:55:16 | 11 | Timeout (30 s) | Los Angeles; Dallas |
