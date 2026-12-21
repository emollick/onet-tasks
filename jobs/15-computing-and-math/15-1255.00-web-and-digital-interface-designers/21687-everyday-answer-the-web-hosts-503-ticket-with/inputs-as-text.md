# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TSH\_plans\_and\_support\_terms.pdf

[Open the file](inputs/TSH_plans_and_support_terms.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Tryon Street Hosting  |  MW-04  |  March 2026
Page 1
Managed WordPress: Plans and Support Terms
Tryon Street Hosting, Charlotte, NC  |  Document MW-04, effective March 1, 2026
1. Plans
Basic
Plus
Pro
Monthly fee
$39
$79
$189
PHP workers (simultaneous PHP requests)
4
12
24
PHP memory limit, per request
128 MB
256 MB
512 MB
PHP max execution time
60 s
120 s
300 s
Max upload size
32 MB
128 MB
256 MB
OPcache memory
64 MB
128 MB
256 MB
Persistent object cache (Redis)
Not included
Included, 128 MB
Included, 512 MB
Storage (SSD)
20 GB
60 GB
150 GB
Nightly backup, kept
7 days
14 days
30 days
Staging site
No
Yes
Yes
PHP and cache settings are applied by us, per account, from the plan profile. They cannot be changed from the
customer panel, and higher values placed in wp-config.php, .htaccess or .user.ini are ignored. Applying a profile to
an account needs a PHP restart of a few seconds and no downtime window.
How workers behave. Every page that is not served from cache needs one PHP worker until it finishes. When all
of an account's workers are busy, new requests wait in line. A request still waiting after 20 seconds is returned to
the visitor as a 503.
2. Support tickets
The ticket reply field takes plain text only, up to 5,000 characters. Formatting is stripped. Attachments: PDF, PNG,
CSV or TXT, up to 5 files, 10 MB each.
Severity
Use it when
First engineer response
Sev 1
The site is down now for all visitors
30 minutes, 24/7
Sev 2
The site is up but failing repeatedly, or a paid function does not work
4 hours, 24/7
Sev 3
Slow pages, questions, routine changes
1 business day
Tier 1 staff can restart services and read account graphs. They cannot change server or account configuration. Only
Tier 2 (Systems) can. To go to Tier 2, a ticket needs:
•
account name, domain and server
•
when the problem began, and the times it has happened, in UTC
•
at least five failing requests with UTC time, URL, status code and request ID (the rid value in the access log)
•
what changed on the site in the 30 days before it began
•
what has already been tried
•
the specific change or check you are asking us to make
A ticket waiting on the customer closes 72 hours after our last reply. Any reply stops the clock.
What we support: servers, network, PHP, database, caches, and account configuration. What we do not support:
the code of third-party or custom themes and plugins.

--- page 2 of 2 ---
Tryon Street Hosting  |  MW-04  |  March 2026
Page 2
3. Uptime and service credits
We commit to 99.9% uptime in each calendar month for Plus and Pro accounts. If a month falls below that, we
credit 5% of the monthly plan fee for each full 15 minutes of qualifying downtime, added together across the
month, up to 50% of the fee.
Qualifying downtime is any continuous period of 5 minutes or more in which the site returns 5xx errors or does not
respond within 15 seconds, as shown by our monitoring or by an outside monitor that checks at least once a minute.
Maintenance inside a window we announced at least 5 days ahead does not count. Periods under 5 minutes do not
count.
Ask for credit in the open ticket for the issue, within 30 days of the downtime. List the start and end of each period in
UTC. A request can be made during the month and updated later. Credits go on the next invoice.
```

## access\_5xx\_2026-07-01\_to\_07-21.log

[Open the file](inputs/access_5xx_2026-07-01_to_07-21.log) · log, 715 KB

```
# balsamgapmaps.com  access log, status 500-599 only  2026-07-01 00:00:00 to 2026-07-21 23:59:59 UTC
# Visitor IPs have the last octet zeroed. rt=seconds at the web server, php=seconds in PHP ("-" = request never reached a PHP worker)
99.134.48.0 - - [06/Jul/2026:04:01:01 +0000] "GET / HTTP/2.0" 502 157 "-" "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Mobile Safari/537.36" web07 rt=0.004 php=- rid=e146a9affc5e3a2f
98.204.133.0 - - [06/Jul/2026:04:01:02 +0000] "GET /trail-status/ HTTP/2.0" 502 157 "-" "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Mobile Safari/537.36" web07 rt=0.004 php=- rid=a5c34f434ac4dc80
127.0.0.1 - - [06/Jul/2026:04:01:03 +0000] "GET /wp-cron.php?doing_wp_cron HTTP/2.0" 502 157 "-" "WordPress/6.9.4; https://balsamgapmaps.com" web07 rt=0.004 php=- rid=50002464e989fb9c
68.136.166.0 - - [08/Jul/2026:11:58:56 +0000] "GET /custom-map/render/?sheet=24x36&order=20423 HTTP/2.0" 500 2611 "-" "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Mobile Safari/537.36" web12 rt=4.281 php=4.281 rid=bc4c38c8257677ec
76.187.34.0 - - [08/Jul/2026:13:27:45 +0000] "GET /custom-map/render/?sheet=24x36&order=20427 HTTP/2.0" 500 2611 "-" "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Mobile Safari/537.36" web12 rt=3.491 php=3.491 rid=ec16e4b902549e96
68.138.165.0 - - [08/Jul/2026:19:54:26 +0000] "GET /custom-map/render/?sheet=24x36&order=20431 HTTP/2.0" 500 2611 "-" "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Mobile Safari/537.36" web12 rt=3.645 php=3.645 rid=58ff47df8838b637
68.188.118.0 - - [08/Jul/2026:22:02:38 +0000] "GET /custom-map/render/?sheet=24x36&order=20436 HTTP/2.0" 500 2611 "-" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1" web12 rt=4.625 php=4.625 rid=46ac34e8b2726162
24.200.67.0 - - [09/Jul/2026:10:33:05 +0000] "GET /checkout/ HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" web12 rt=20.004 php=- rid=43de12e11666dd93
174.74.225.0 - - [09/Jul/2026:10:33:06 +0000] "GET /product/great-balsams-map/ HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Mobile Safari/537.36" web12 rt=20.004 php=- rid=e7d5c8bad69aa0fd
98.32.188.0 - - [09/Jul/2026:10:33:06 +0000] "GET /trail-status/?region=pisgah HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1" web12 rt=20.001 php=- rid=b281235f0b62893d
47.91.143.0 - - [09/Jul/2026:10:33:11 +0000] "POST /?wc-ajax=get_refreshed_fragments HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1" web12 rt=20.002 php=- rid=41f478fc0a5dc9c4
71.133.172.0 - - [09/Jul/2026:10:33:18 +0000] "GET /trail-status/ HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1" web12 rt=20.003 php=- rid=80a8745be08b0a62
73.34.201.0 - - [09/Jul/2026:10:33:18 +0000] "GET /trail-status/?region=linville HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Mobile Safari/537.36" web12 rt=20.000 php=- rid=560d8570f1267532
47.166.82.0 - - [09/Jul/2026:10:33:19 +0000] "POST /?wc-ajax=get_refreshed_fragments HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1" web12 rt=20.001 php=- rid=123e05ca85bd9f26
174.169.26.0 - - [09/Jul/2026:10:33:20 +0000] "GET /trail-status/?region=pisgah HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" web12 rt=20.003 php=- rid=dff25306586fd1d0
174.88.97.0 - - [09/Jul/2026:10:33:20 +0000] "POST /?wc-ajax=get_refreshed_fragments HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Mobile Safari/537.36" web12 rt=20.002 php=- rid=04374888434ff961
76.146.57.0 - - [09/Jul/2026:10:33:21 +0000] "GET /trail-status/?region=pisgah HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1" web12 rt=20.003 php=- rid=dc856672cece5035
107.189.16.0 - - [09/Jul/2026:10:33:21 +0000] "GET /trail-status/?region=pisgah HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1" web12 rt=20.001 php=- rid=c5e3566d4cc4c404
71.182.39.0 - - [09/Jul/2026:10:33:27 +0000] "POST /wp-admin/admin-ajax.php HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1" web12 rt=20.004 php=- rid=cf1e2a727dfe5fd6
104.119.109.0 - - [09/Jul/2026:10:33:27 +0000] "GET /cart/ HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1" web12 rt=20.002 php=- rid=c7847c0cace1aa7d
75.41.155.0 - - [09/Jul/2026:10:33:29 +0000] "POST /?wc-ajax=get_refreshed_fragments HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" web12 rt=20.001 php=- rid=608937964dbb5d4b
73.73.228.0 - - [09/Jul/2026:10:33:31 +0000] "POST /wp-admin/admin-ajax.php HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1" web12 rt=20.000 php=- rid=10b11a53fbd65ac6
66.119.35.0 - - [09/Jul/2026:10:33:31 +0000] "GET /trail-status/?region=linville HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" web12 rt=20.002 php=- rid=9fb0f8fe0399417f
172.104.242.0 - - [09/Jul/2026:10:33:33 +0000] "GET /trail-status/ HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1" web12 rt=20.001 php=- rid=3a58ec966dc9399f
174.160.56.0 - - [09/Jul/2026:10:33:33 +0000] "GET /trail-status/?region=pisgah HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" web12 rt=20.002 php=- rid=83123494b949c558
99.67.172.0 - - [09/Jul/2026:10:33:35 +0000] "POST /?wc-ajax=get_refreshed_fragments HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15" web12 rt=20.001 php=- rid=62e48c7719358122
98.120.58.0 - - [09/Jul/2026:10:33:35 +0000] "GET /trail-status/?region=pisgah HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:151.0) Gecko/20100101 Firefox/151.0" web12 rt=20.000 php=- rid=7dae566e989eac54
76.91.206.0 - - [09/Jul/2026:10:33:35 +0000] "POST /?wc-ajax=get_refreshed_fragments HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1" web12 rt=20.003 php=- rid=8bd56989f136dac1
172.61.92.0 - - [09/Jul/2026:10:33:36 +0000] "POST /?wc-ajax=get_refreshed_fragments HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15" web12 rt=20.003 php=- rid=2a732dfe72981bca
45.79.210.0 - - [09/Jul/2026:10:33:37 +0000] "GET /trail-status/ HTTP/2.0" 503 1874 "-" "PingHollow/2.4 (uptime check)" web12 rt=20.004 php=- rid=a275c2a74dd65e4d
66.186.30.0 - - [09/Jul/2026:10:33:37 +0000] "GET /trail-status/ HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Mobile Safari/537.36" web12 rt=20.002 php=- rid=230fe6bfd0d51e56
172.181.43.0 - - [09/Jul/2026:10:33:38 +0000] "POST /?wc-ajax=get_refreshed_fragments HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Mobile Safari/537.36" web12 rt=20.002 php=- rid=09949b6a9ad92e68
104.152.109.0 - - [09/Jul/2026:10:33:38 +0000] "GET /trail-status/?region=nantahala HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:151.0) Gecko/20100101 Firefox/151.0" web12 rt=20.000 php=- rid=854fa5db4b5f1fc2
47.209.192.0 - - [09/Jul/2026:10:33:39 +0000] "GET /trail-status/?region=pisgah HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Mobile Safari/537.36" web12 rt=20.003 php=- rid=c8f420ca6aea9e27
76.42.38.0 - - [09/Jul/2026:10:33:39 +0000] "GET /product/pisgah-ranger-district-map/ HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Mobile Safari/537.36" web12 rt=20.003 php=- rid=f05df10524123b3b
71.194.107.0 - - [09/Jul/2026:10:33:40 +0000] "GET /trail-status/ HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Mobile Safari/537.36" web12 rt=20.001 php=- rid=21f01908c3837d1a
76.39.134.0 - - [09/Jul/2026:10:33:41 +0000] "GET /trail-status/?region=linville HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:151.0) Gecko/20100101 Firefox/151.0" web12 rt=20.001 php=- rid=2563241bad8a47ba
71.123.246.0 - - [09/Jul/2026:10:33:41 +0000] "GET /trail-status/ HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1" web12 rt=20.000 php=- rid=146702630202f177
174.115.244.0 - - [09/Jul/2026:10:33:41 +0000] "POST /?wc-ajax=get_refreshed_fragments HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" web12 rt=20.002 php=- rid=ec981b461ee53d54
68.59.108.0 - - [09/Jul/2026:10:33:42 +0000] "GET /trail-status/ HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15" web12 rt=20.003 php=- rid=64ae3cc0ff0035b8
98.207.33.0 - - [09/Jul/2026:10:33:43 +0000] "GET /product/linville-gorge-map/ HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1" web12 rt=20.004 php=- rid=5b97f578e0d54686
98.192.51.0 - - [09/Jul/2026:10:33:43 +0000] "GET / HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Mobile Safari/537.36" web12 rt=20.003 php=- rid=8eafb6195c8737df
174.33.160.0 - - [09/Jul/2026:10:33:43 +0000] "GET /product/mountains-to-sea-west/ HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1" web12 rt=20.004 php=- rid=6968fa57ca1a46d1
66.133.160.0 - - [09/Jul/2026:10:33:43 +0000] "GET /trail-status/ HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Mobile Safari/537.36" web12 rt=20.001 php=- rid=74f651216b47125e
75.207.127.0 - - [09/Jul/2026:10:33:45 +0000] "GET /trail-status/?region=pisgah HTTP/2.0" 503 1874 "-" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1" web12 rt=20.003 php=- rid=3a77e898659cc008

… (the rest is in the original file)
```

## php\_pool\_and\_error\_2026-07.log

[Open the file](inputs/php_pool_and_error_2026-07.log) · log, 201 KB

```
[01-Jul-2026 04:01:00 UTC] NOTICE: Reloading in progress ...
[01-Jul-2026 04:01:01 UTC] NOTICE: [pool balsamgap] ready to handle connections
[01-Jul-2026 13:30:11 UTC] PHP Deprecated:  Optional parameter $region declared before required parameter $trail_id is implicitly treated as a required parameter in /home/balsamgap/public_html/wp-content/themes/balsamgap-2024/functions.php on line 418
[01-Jul-2026 14:22:39 UTC] PHP Warning:  Undefined array key "closure_end" in /home/balsamgap/public_html/wp-content/themes/balsamgap-2024/template-parts/trail-row.php on line 57
[01-Jul-2026 18:02:22 UTC] PHP Warning:  Undefined array key "closure_end" in /home/balsamgap/public_html/wp-content/themes/balsamgap-2024/template-parts/trail-row.php on line 57
[01-Jul-2026 18:02:55 UTC] PHP Warning:  Undefined array key "closure_end" in /home/balsamgap/public_html/wp-content/themes/balsamgap-2024/template-parts/trail-row.php on line 57
[01-Jul-2026 19:16:08 UTC] PHP Deprecated:  Optional parameter $region declared before required parameter $trail_id is implicitly treated as a required parameter in /home/balsamgap/public_html/wp-content/themes/balsamgap-2024/functions.php on line 418
[02-Jul-2026 04:01:00 UTC] NOTICE: Reloading in progress ...
[02-Jul-2026 04:01:01 UTC] NOTICE: [pool balsamgap] ready to handle connections
[02-Jul-2026 11:44:50 UTC] PHP Deprecated:  Optional parameter $region declared before required parameter $trail_id is implicitly treated as a required parameter in /home/balsamgap/public_html/wp-content/themes/balsamgap-2024/functions.php on line 418
[02-Jul-2026 23:06:02 UTC] PHP Deprecated:  Optional parameter $region declared before required parameter $trail_id is implicitly treated as a required parameter in /home/balsamgap/public_html/wp-content/themes/balsamgap-2024/functions.php on line 418
[03-Jul-2026 04:01:00 UTC] NOTICE: Reloading in progress ...
[03-Jul-2026 04:01:01 UTC] NOTICE: [pool balsamgap] ready to handle connections
[03-Jul-2026 11:20:48 UTC] PHP Warning:  Undefined array key "closure_end" in /home/balsamgap/public_html/wp-content/themes/balsamgap-2024/template-parts/trail-row.php on line 57
[03-Jul-2026 12:21:52 UTC] PHP Warning:  Undefined array key "closure_end" in /home/balsamgap/public_html/wp-content/themes/balsamgap-2024/template-parts/trail-row.php on line 57
[03-Jul-2026 17:22:35 UTC] PHP Deprecated:  Optional parameter $region declared before required parameter $trail_id is implicitly treated as a required parameter in /home/balsamgap/public_html/wp-content/themes/balsamgap-2024/functions.php on line 418
[03-Jul-2026 19:35:28 UTC] PHP Deprecated:  Optional parameter $region declared before required parameter $trail_id is implicitly treated as a required parameter in /home/balsamgap/public_html/wp-content/themes/balsamgap-2024/functions.php on line 418
[04-Jul-2026 04:01:00 UTC] NOTICE: Reloading in progress ...
[04-Jul-2026 04:01:01 UTC] NOTICE: [pool balsamgap] ready to handle connections
[04-Jul-2026 11:33:31 UTC] PHP Deprecated:  Optional parameter $region declared before required parameter $trail_id is implicitly treated as a required parameter in /home/balsamgap/public_html/wp-content/themes/balsamgap-2024/functions.php on line 418
[04-Jul-2026 16:56:51 UTC] PHP Warning:  Undefined array key "closure_end" in /home/balsamgap/public_html/wp-content/themes/balsamgap-2024/template-parts/trail-row.php on line 57
[05-Jul-2026 04:01:00 UTC] NOTICE: Reloading in progress ...
[05-Jul-2026 04:01:01 UTC] NOTICE: [pool balsamgap] ready to handle connections
[05-Jul-2026 11:03:58 UTC] PHP Warning:  Undefined array key "closure_end" in /home/balsamgap/public_html/wp-content/themes/balsamgap-2024/template-parts/trail-row.php on line 57
[05-Jul-2026 19:32:02 UTC] PHP Warning:  Undefined array key "closure_end" in /home/balsamgap/public_html/wp-content/themes/balsamgap-2024/template-parts/trail-row.php on line 57
[05-Jul-2026 23:25:07 UTC] PHP Warning:  Undefined array key "closure_end" in /home/balsamgap/public_html/wp-content/themes/balsamgap-2024/template-parts/trail-row.php on line 57
[06-Jul-2026 04:01:00 UTC] NOTICE: Reloading in progress ...
[06-Jul-2026 04:01:01 UTC] NOTICE: [pool balsamgap] ready to handle connections
[06-Jul-2026 10:59:45 UTC] PHP Deprecated:  Optional parameter $region declared before required parameter $trail_id is implicitly treated as a required parameter in /home/balsamgap/public_html/wp-content/themes/balsamgap-2024/functions.php on line 418
[06-Jul-2026 12:22:13 UTC] PHP Warning:  Undefined array key "closure_end" in /home/balsamgap/public_html/wp-content/themes/balsamgap-2024/template-parts/trail-row.php on line 57
[06-Jul-2026 16:11:50 UTC] PHP Deprecated:  Optional parameter $region declared before required parameter $trail_id is implicitly treated as a required parameter in /home/balsamgap/public_html/wp-content/themes/balsamgap-2024/functions.php on line 418
[06-Jul-2026 18:03:35 UTC] PHP Warning:  Undefined array key "closure_end" in /home/balsamgap/public_html/wp-content/themes/balsamgap-2024/template-parts/trail-row.php on line 57
[06-Jul-2026 18:07:33 UTC] PHP Warning:  Undefined array key "closure_end" in /home/balsamgap/public_html/wp-content/themes/balsamgap-2024/template-parts/trail-row.php on line 57
[07-Jul-2026 04:01:00 UTC] NOTICE: Reloading in progress ...
[07-Jul-2026 04:01:01 UTC] NOTICE: [pool balsamgap] ready to handle connections
[07-Jul-2026 15:25:04 UTC] PHP Warning:  Undefined array key "closure_end" in /home/balsamgap/public_html/wp-content/themes/balsamgap-2024/template-parts/trail-row.php on line 57
[07-Jul-2026 21:47:22 UTC] PHP Warning:  Undefined array key "closure_end" in /home/balsamgap/public_html/wp-content/themes/balsamgap-2024/template-parts/trail-row.php on line 57
[07-Jul-2026 23:31:41 UTC] PHP Warning:  Undefined array key "closure_end" in /home/balsamgap/public_html/wp-content/themes/balsamgap-2024/template-parts/trail-row.php on line 57
[08-Jul-2026 04:01:00 UTC] NOTICE: Reloading in progress ...
[08-Jul-2026 04:01:01 UTC] NOTICE: [pool balsamgap] ready to handle connections
[08-Jul-2026 06:12:00 UTC] NOTICE: Finishing ...
[08-Jul-2026 06:12:01 UTC] NOTICE: exiting, bye-bye!
[08-Jul-2026 07:29:44 UTC] NOTICE: fpm is running, pid 2207
[08-Jul-2026 07:29:44 UTC] NOTICE: [pool balsamgap] ready to handle connections
[08-Jul-2026 10:31:13 UTC] PHP Deprecated:  Optional parameter $region declared before required parameter $trail_id is implicitly treated as a required parameter in /home/balsamgap/public_html/wp-content/themes/balsamgap-2024/functions.php on line 418
[08-Jul-2026 10:37:18 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 10:44:18 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 11:12:40 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 11:19:12 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 11:21:16 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 11:31:08 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 11:42:17 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 11:58:27 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 11:58:56 UTC] PHP Fatal error:  Allowed memory size of 134217728 bytes exhausted (tried to allocate 20971520 bytes) in /home/balsamgap/public_html/wp-content/plugins/bg-custom-map/includes/render.php on line 212
[08-Jul-2026 12:05:02 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 12:06:18 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 12:08:26 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 12:13:03 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 12:15:38 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 12:19:14 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 12:30:25 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 12:32:56 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 12:35:31 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 12:38:18 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 12:51:15 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 12:57:09 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 13:05:45 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 13:15:04 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 13:18:04 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 13:26:15 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 13:27:45 UTC] PHP Fatal error:  Allowed memory size of 134217728 bytes exhausted (tried to allocate 16777216 bytes) in /home/balsamgap/public_html/wp-content/plugins/bg-custom-map/includes/render.php on line 212
[08-Jul-2026 13:33:18 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 13:44:47 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 13:51:51 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 13:55:27 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 14:09:16 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 14:32:50 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 14:37:33 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 14:45:23 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 14:49:04 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 14:56:19 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 15:20:27 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 15:57:27 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 16:04:17 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 16:13:56 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 17:15:18 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 17:34:01 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 17:58:19 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it
[08-Jul-2026 18:03:00 UTC] WARNING: [pool balsamgap] server reached pm.max_children setting (4), consider raising it

… (the rest is in the original file)
```

## site\_health\_snapshots.txt

[Open the file](inputs/site_health_snapshots.txt) · text, 4 KB

```
Site Health exports, balsamgapmaps.com. I save one after each monthly update round. JH

==================================================================
Saved Wed 24 Jun 2026, 2:10 PM ET, after the June updates

### wp-core ###

version: 6.9.4
site_language: en_US
timezone: America/New_York
permalink: /%postname%/
https_status: true
multisite: false
environment_type: production
user_count: 9

### wp-active-theme ###

name: Balsam Gap 2024 (balsamgap-2024)
version: 2.3.1
author: Jordan Hall
parent_theme: none

### wp-plugins-active (11) ###

Balsam Gap Custom Map: version: 1.4.0, author: Balsam Gap Maps
Balsam Gap Trail Status: version: 3.1.2, author: Balsam Gap Maps
Page Cache: version: 2.8.6
Redis Object Cache: version: 2.7.0
Related Products Carousel: version: 4.2.1
Simple Redirects: version: 5.5.2
SEO Basics: version: 12.0.3
Stripe Gateway: version: 10.4.0
Trailhead Weather Widget: version: 1.9.0
WooCommerce: version: 10.6.1
WP Mail Relay: version: 4.7.1

### wp-server ###

hostname: web07.tryonstreethosting.net
server_architecture: Linux x86_64
httpd_software: nginx/1.28.2
php_version: 8.3.30 64bit
php_sapi: fpm-fcgi
max_input_variables: 3000
time_limit: 120
memory_limit: 256M
max_input_time: 60
upload_max_filesize: 128M
php_post_max_size: 128M
curl_version: 8.5.0 OpenSSL/3.0.13
imagick_availability: true
opcache_enabled: true
opcache_memory_consumption: 128

### wp-database ###

extension: mysqli
server_version: 10.11.14-MariaDB
database_size: 412.6 MB
max_allowed_packet: 67108864

### wp-constants ###

WP_MEMORY_LIMIT: 256M
WP_MAX_MEMORY_LIMIT: 256M
WP_DEBUG: false
WP_CACHE: true
DISABLE_WP_CRON: true

### redis-object-cache ###

status: Connected
client: PhpRedis (6.1.0)
drop_in: Valid
disabled: No
ping: 1
errors: []
maxmemory: 128M
hit_ratio: 94.1%

### wp-filesystem ###

wordpress: writable
wp-content: writable
uploads: writable
disk_free: 31.2 GB

==================================================================
Saved Mon 20 Jul 2026, 10:05 AM ET

### wp-core ###

version: 6.9.4
site_language: en_US
timezone: America/New_York
permalink: /%postname%/
https_status: true
multisite: false
environment_type: production
user_count: 9

### wp-active-theme ###

name: Balsam Gap 2024 (balsamgap-2024)
version: 2.3.1
author: Jordan Hall
parent_theme: none

### wp-plugins-active (11) ###

Balsam Gap Custom Map: version: 1.4.0, author: Balsam Gap Maps
Balsam Gap Trail Status: version: 3.1.2, author: Balsam Gap Maps
Page Cache: version: 2.8.6
Redis Object Cache: version: 2.7.0
Related Products Carousel: version: 4.2.1
Simple Redirects: version: 5.5.2
SEO Basics: version: 12.0.3
Stripe Gateway: version: 10.4.0
Trailhead Weather Widget: version: 1.9.0
WooCommerce: version: 10.6.1
WP Mail Relay: version: 4.7.1

### wp-server ###

hostname: web12.tryonstreethosting.net
server_architecture: Linux x86_64
httpd_software: nginx/1.28.2
php_version: 8.3.30 64bit
php_sapi: fpm-fcgi
max_input_variables: 3000
time_limit: 60
memory_limit: 128M
max_input_time: 60
upload_max_filesize: 32M
php_post_max_size: 32M
curl_version: 8.5.0 OpenSSL/3.0.13
imagick_availability: true
opcache_enabled: true
opcache_memory_consumption: 64

### wp-database ###

extension: mysqli
server_version: 10.11.14-MariaDB
database_size: 412.6 MB
max_allowed_packet: 67108864

### wp-constants ###

WP_MEMORY_LIMIT: 256M
WP_MAX_MEMORY_LIMIT: 256M
WP_DEBUG: false
WP_CACHE: true
DISABLE_WP_CRON: true

### redis-object-cache ###

status: Not connected
client: PhpRedis (6.1.0)
drop_in: Valid
disabled: No
ping: false
errors: ["Connection refused"]
maxmemory: n/a
hit_ratio: n/a

### wp-filesystem ###

wordpress: writable
wp-content: writable
uploads: writable
disk_free: 30.8 GB
```

## ticket\_TSH-48213.pdf

[Open the file](inputs/ticket_TSH-48213.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
TSH-48213
Page 1
Ticket TSH-48213
Printed from the customer panel, Wed Jul 22, 2026, 8:31 AM ET
Account
Domain
Server
Plan
Severity
Status
balsamgap
balsamgapmaps.com
web12
Plus ($79/mo, since Feb 2023)
Sev 3
Waiting on
customer
Benjamin Warren, Tryon Street Hosting, Migrations
Fri Jun 26, 2026 11:02 AM ET
Scheduled maintenance: your account is moving to new hardware
Hello,
We are retiring web07. Your account (balsamgap, balsamgapmaps.com) will move to web12, a newer and faster
server, on Wednesday, July 8, between 2:00 and 4:00 AM Eastern (06:00 to 08:00 UTC). Expect the site to be
offline for part of that window.
Your plan, PHP version and account settings carry over like for like. DNS is with us, so there is nothing for you to
do.
Benjamin Warren
Benjamin Warren, Tryon Street Hosting, Migrations
Wed Jul 8, 2026 3:46 AM ET
Migration complete
Your account is live on web12 as of 3:31 AM Eastern. Files and database were checked against web07. Please
look the site over and open a ticket if anything seems off. web07 will be wiped on July 31.
Benjamin Warren
Jordan Hall, Balsam Gap Maps
Thu Jul 9, 2026 8:05 AM ET
Ticket TSH-48213 opened: site giving 503 errors this morning
Hi. Our trail status page and most of the rest of the site were giving 503s this morning from a bit after 6:30 until
about 7:00. Our weekly newsletter goes out at 6:30 on Thursdays so a lot of people saw it. It is loading now but
feels slow, and has since the move yesterday. Can you take a look?
Jordan
Lucas Mendoza, Tryon Street Hosting, Support Tier 1
Thu Jul 9, 2026 1:34 PM ET
Hi Jordan,
I restarted PHP on your account and the site is loading fine on my end. 503s on WordPress are most often caused
by a slow plugin. Please disable plugins you don't need and see if it comes back.
Lucas M.

--- page 2 of 2 ---
TSH-48213
Page 2
Jordan Hall, Balsam Gap Maps
Fri Jul 10, 2026 3:28 PM ET
Turned off two that aren't essential (the weather widget and the related products carousel). Will leave them off over
the weekend and see.
Jordan
Jordan Hall, Balsam Gap Maps
Mon Jul 13, 2026 9:24 AM ET
No difference. Saturday morning it went down again around 8:20 with both plugins off. I have turned them back on.
Second problem: our custom map tool now fails on the largest sheet size, 24x36, every time. 11x17 and 18x24 are
fine. This is a paid product and Deepa in our office has been refunding people. It worked before the move.
Jordan
Lucas Mendoza, Tryon Street Hosting, Support Tier 1
Tue Jul 14, 2026 10:51 AM ET
Hi Jordan,
Errors from custom plugins are outside our support scope, so you would need your developer for the map tool. For
the 503s, I see no hardware alerts on web12. Is there any more detail you can share?
Lucas M.
Jordan Hall, Balsam Gap Maps
Thu Jul 16, 2026 7:12 AM ET
Down again during this morning's newsletter, same as last week. We didn't have this before the move. Can
someone look at the server side please?
Jordan
Lucas Mendoza, Tryon Street Hosting, Support Tier 1
Fri Jul 17, 2026 2:20 PM ET
Hi Jordan,
I am pulling the account graphs and will get back to you early next week.
Lucas M.
Lucas Mendoza, Tryon Street Hosting, Support Tier 1
Tue Jul 21, 2026 4:12 PM ET
Status changed to: Waiting on customer
Hi Jordan,
Our graphs show your account hitting its PHP process limit at each of the times you reported. That points to more
traffic than the account can handle, most likely combined with a slow plugin. web12 itself is healthy.
You can optimize the site, or we can move you to Pro ($189/mo), which has more PHP capacity.
If you believe this is a server problem we would need specific evidence. Otherwise this ticket will close in 72 hours.
Lucas M.
Tryon Street Hosting, Support
```

## tsh\_panel\_hourly\_stats\_2026-07.csv

[Open the file](inputs/tsh_panel_hourly_stats_2026-07.csv) · CSV table, 28 KB

| hour\_utc | server | all\_requests | php\_requests | php\_2xx | php\_4xx | php\_500 | php\_502 | php\_503 | php\_exec\_avg\_ms | php\_exec\_p95\_ms | php\_workers\_peak |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-07-01 00:00 | web07 | 5645 | 842 | 840 | 2 | 0 | 0 | 0 | 618 | 1301 | 3 |
| 2026-07-01 01:00 | web07 | 4576 | 785 | 782 | 3 | 0 | 0 | 0 | 584 | 1194 | 3 |
| 2026-07-01 02:00 | web07 | 3511 | 557 | 556 | 1 | 0 | 0 | 0 | 580 | 1138 | 3 |
| 2026-07-01 03:00 | web07 | 2127 | 324 | 324 | 0 | 0 | 0 | 0 | 558 | 1135 | 2 |
| 2026-07-01 04:00 | web07 | 1398 | 216 | 214 | 2 | 0 | 0 | 0 | 626 | 1244 | 3 |
| 2026-07-01 05:00 | web07 | 982 | 145 | 144 | 1 | 0 | 0 | 0 | 640 | 1239 | 2 |
| 2026-07-01 06:00 | web07 | 869 | 130 | 127 | 3 | 0 | 0 | 0 | 625 | 1277 | 2 |
| 2026-07-01 07:00 | web07 | 677 | 100 | 100 | 0 | 0 | 0 | 0 | 602 | 1284 | 2 |
| 2026-07-01 08:00 | web07 | 843 | 155 | 153 | 2 | 0 | 0 | 0 | 578 | 1135 | 2 |
| 2026-07-01 09:00 | web07 | 1629 | 269 | 269 | 0 | 0 | 0 | 0 | 588 | 1170 | 3 |
| 2026-07-01 10:00 | web07 | 3468 | 566 | 563 | 3 | 0 | 0 | 0 | 575 | 1102 | 2 |
| 2026-07-01 11:00 | web07 | 4447 | 809 | 809 | 0 | 0 | 0 | 0 | 605 | 1220 | 4 |
| 2026-07-01 12:00 | web07 | 5024 | 929 | 929 | 0 | 0 | 0 | 0 | 581 | 1178 | 3 |
| 2026-07-01 13:00 | web07 | 5675 | 854 | 853 | 1 | 0 | 0 | 0 | 604 | 1221 | 5 |
| 2026-07-01 14:00 | web07 | 5816 | 846 | 845 | 1 | 0 | 0 | 0 | 582 | 1188 | 3 |
| 2026-07-01 15:00 | web07 | 5320 | 809 | 808 | 1 | 0 | 0 | 0 | 573 | 1183 | 3 |
| 2026-07-01 16:00 | web07 | 4181 | 712 | 710 | 2 | 0 | 0 | 0 | 579 | 1165 | 3 |
| 2026-07-01 17:00 | web07 | 3894 | 603 | 603 | 0 | 0 | 0 | 0 | 576 | 1195 | 3 |
| 2026-07-01 18:00 | web07 | 3123 | 534 | 532 | 2 | 0 | 0 | 0 | 576 | 1255 | 3 |
| 2026-07-01 19:00 | web07 | 3828 | 588 | 586 | 2 | 0 | 0 | 0 | 578 | 1117 | 3 |
| 2026-07-01 20:00 | web07 | 4393 | 755 | 754 | 1 | 0 | 0 | 0 | 566 | 1167 | 3 |
| 2026-07-01 21:00 | web07 | 4115 | 626 | 626 | 0 | 0 | 0 | 0 | 573 | 1147 | 5 |
| 2026-07-01 22:00 | web07 | 4989 | 725 | 723 | 2 | 0 | 0 | 0 | 564 | 1112 | 3 |
| 2026-07-01 23:00 | web07 | 6445 | 937 | 934 | 3 | 0 | 0 | 0 | 584 | 1235 | 3 |
| 2026-07-02 00:00 | web07 | 7073 | 1052 | 1052 | 0 | 0 | 0 | 0 | 577 | 1111 | 3 |
| 2026-07-02 01:00 | web07 | 7141 | 1055 | 1054 | 1 | 0 | 0 | 0 | 594 | 1309 | 3 |
| 2026-07-02 02:00 | web07 | 4924 | 762 | 761 | 1 | 0 | 0 | 0 | 612 | 1259 | 3 |
| 2026-07-02 03:00 | web07 | 2991 | 480 | 479 | 1 | 0 | 0 | 0 | 577 | 1196 | 3 |
| 2026-07-02 04:00 | web07 | 1485 | 219 | 217 | 2 | 0 | 0 | 0 | 599 | 1126 | 2 |
| 2026-07-02 05:00 | web07 | 996 | 180 | 177 | 3 | 0 | 0 | 0 | 627 | 1389 | 2 |
| 2026-07-02 06:00 | web07 | 923 | 155 | 154 | 1 | 0 | 0 | 0 | 602 | 1317 | 2 |
| 2026-07-02 07:00 | web07 | 744 | 118 | 117 | 1 | 0 | 0 | 0 | 605 | 1225 | 2 |
| 2026-07-02 08:00 | web07 | 868 | 142 | 142 | 0 | 0 | 0 | 0 | 604 | 1388 | 2 |
| 2026-07-02 09:00 | web07 | 1897 | 288 | 288 | 0 | 0 | 0 | 0 | 558 | 1143 | 2 |
| 2026-07-02 10:00 | web07 | 24432 | 4292 | 4292 | 0 | 0 | 0 | 0 | 567 | 1192 | 8 |
| 2026-07-02 11:00 | web07 | 17078 | 3109 | 3108 | 1 | 0 | 0 | 0 | 567 | 1123 | 5 |
| 2026-07-02 12:00 | web07 | 9452 | 1691 | 1688 | 3 | 0 | 0 | 0 | 578 | 1175 | 4 |
| 2026-07-02 13:00 | web07 | 8589 | 1255 | 1253 | 2 | 0 | 0 | 0 | 584 | 1214 | 6 |
| 2026-07-02 14:00 | web07 | 6080 | 1086 | 1086 | 0 | 0 | 0 | 0 | 565 | 1177 | 5 |
| 2026-07-02 15:00 | web07 | 5480 | 955 | 951 | 4 | 0 | 0 | 0 | 578 | 1204 | 4 |
| 2026-07-02 16:00 | web07 | 5470 | 917 | 917 | 0 | 0 | 0 | 0 | 581 | 1182 | 4 |
| 2026-07-02 17:00 | web07 | 5365 | 847 | 845 | 2 | 0 | 0 | 0 | 582 | 1168 | 3 |
| 2026-07-02 18:00 | web07 | 4660 | 709 | 709 | 0 | 0 | 0 | 0 | 569 | 1123 | 4 |
| 2026-07-02 19:00 | web07 | 4182 | 758 | 757 | 1 | 0 | 0 | 0 | 561 | 1172 | 3 |
| 2026-07-02 20:00 | web07 | 4968 | 731 | 730 | 1 | 0 | 0 | 0 | 577 | 1184 | 3 |
| 2026-07-02 21:00 | web07 | 5974 | 913 | 913 | 0 | 0 | 0 | 0 | 581 | 1143 | 4 |
| 2026-07-02 22:00 | web07 | 5640 | 959 | 958 | 1 | 0 | 0 | 0 | 586 | 1141 | 4 |
| 2026-07-02 23:00 | web07 | 7104 | 1250 | 1249 | 1 | 0 | 0 | 0 | 573 | 1165 | 3 |
| 2026-07-03 00:00 | web07 | 8962 | 1424 | 1424 | 0 | 0 | 0 | 0 | 574 | 1216 | 4 |
| 2026-07-03 01:00 | web07 | 7374 | 1172 | 1171 | 1 | 0 | 0 | 0 | 591 | 1204 | 5 |
| 2026-07-03 02:00 | web07 | 5400 | 931 | 931 | 0 | 0 | 0 | 0 | 565 | 1110 | 3 |
| 2026-07-03 03:00 | web07 | 3505 | 620 | 620 | 0 | 0 | 0 | 0 | 590 | 1195 | 3 |
| 2026-07-03 04:00 | web07 | 1925 | 294 | 293 | 1 | 0 | 0 | 0 | 552 | 1126 | 2 |
| 2026-07-03 05:00 | web07 | 1256 | 196 | 194 | 2 | 0 | 0 | 0 | 586 | 1302 | 3 |
| 2026-07-03 06:00 | web07 | 1036 | 157 | 156 | 1 | 0 | 0 | 0 | 566 | 1200 | 2 |
| 2026-07-03 07:00 | web07 | 813 | 142 | 141 | 1 | 0 | 0 | 0 | 627 | 1203 | 2 |
| 2026-07-03 08:00 | web07 | 1128 | 174 | 173 | 1 | 0 | 0 | 0 | 574 | 1080 | 3 |
| 2026-07-03 09:00 | web07 | 1835 | 333 | 333 | 0 | 0 | 0 | 0 | 593 | 1272 | 2 |
| 2026-07-03 10:00 | web07 | 4956 | 916 | 914 | 2 | 0 | 0 | 0 | 573 | 1116 | 4 |

… (445 more rows in the original file)

## uptime\_monitor\_incidents\_2026-07.csv

[Open the file](inputs/uptime_monitor_incidents_2026-07.csv) · CSV table, 2 KB

| incident\_id | monitor | check\_url | check\_interval | down\_utc | up\_utc | duration\_min | cause |
|---|---|---|---|---|---|---|---|
| 88140 | Balsam Gap - trail status | https://balsamgapmaps.com/trail-status/ | 1 min | 2026-07-05 17:26 | 2026-07-05 17:28 | 2 | DNS lookup timeout |
| 88204 | Balsam Gap - trail status | https://balsamgapmaps.com/trail-status/ | 1 min | 2026-07-08 06:12 | 2026-07-08 07:31 | 79 | Connection refused |
| 88250 | Balsam Gap - trail status | https://balsamgapmaps.com/trail-status/ | 1 min | 2026-07-08 11:21 | 2026-07-08 11:22 | 1 | No response within 15 s |
| 88318 | Balsam Gap - trail status | https://balsamgapmaps.com/trail-status/ | 1 min | 2026-07-09 10:33 | 2026-07-09 11:00 | 27 | No response within 15 s |
| 88359 | Balsam Gap - trail status | https://balsamgapmaps.com/trail-status/ | 1 min | 2026-07-11 12:22 | 2026-07-11 12:31 | 9 | No response within 15 s |
| 88428 | Balsam Gap - trail status | https://balsamgapmaps.com/trail-status/ | 1 min | 2026-07-14 22:17 | 2026-07-14 22:23 | 6 | No response within 15 s |
| 88460 | Balsam Gap - trail status | https://balsamgapmaps.com/trail-status/ | 1 min | 2026-07-15 20:57 | 2026-07-15 20:58 | 1 | No response within 15 s |
| 88527 | Balsam Gap - trail status | https://balsamgapmaps.com/trail-status/ | 1 min | 2026-07-16 10:32 | 2026-07-16 10:50 | 18 | No response within 15 s |
| 88573 | Balsam Gap - trail status | https://balsamgapmaps.com/trail-status/ | 1 min | 2026-07-16 10:53 | 2026-07-16 10:56 | 3 | No response within 15 s |
| 88638 | Balsam Gap - trail status | https://balsamgapmaps.com/trail-status/ | 1 min | 2026-07-18 12:42 | 2026-07-18 12:54 | 12 | No response within 15 s |
| 88675 | Balsam Gap - trail status | https://balsamgapmaps.com/trail-status/ | 1 min | 2026-07-19 14:08 | 2026-07-19 14:13 | 5 | No response within 15 s |
| 88736 | Balsam Gap - trail status | https://balsamgapmaps.com/trail-status/ | 1 min | 2026-07-21 20:51 | 2026-07-21 20:56 | 5 | No response within 15 s |

## website\_change\_log\_2026.xlsx

[Open the file](inputs/website_change_log_2026.xlsx) · Excel workbook, 7 KB

**Sheet: Change log**

| Date | Time (ET) | Who | Type | What | Notes |
|---|---|---|---|---|---|
| 2026-01-14 | 2:00 PM | JH | Update | Monthly updates: WordPress core, WooCommerce, 4 plugins | Backup taken first. No issues. |
| 2026-01-29 | 11:15 AM | JH | Content | New product: Linville Gorge Map, 4th ed. |   |
| 2026-02-11 | 1:30 PM | JH | Update | Monthly updates: WooCommerce, Stripe Gateway |   |
| 2026-02-20 | 10:00 AM | JH | Theme | Theme 2.3.0: larger tap targets in shop filters, new footer |   |
| 2026-03-11 | 2:15 PM | JH | Update | Monthly updates: core 6.9.4, 3 plugins |   |
| 2026-03-18 | 4:40 PM | JulieH | Content | Region list edited: Nantahala split into N and S on trail status |   |
| 2026-04-08 | 1:50 PM | JH | Update | Monthly updates: WooCommerce 10.6.1, Page Cache |   |
| 2026-04-22 | 9:30 AM | JH | Theme | Theme 2.3.1: fixed header overlap on iPad landscape |   |
| 2026-05-06 | 3:20 PM | JH | Plugin | Custom Map 1.4.0 live: adds 24x36 sheet | Peak PHP memory on test renders: 11x17 64 MB, 18x24 97 MB, 24x36 171 MB. OK under our 256. |
| 2026-05-13 | 2:00 PM | JH | Update | Monthly updates: SEO Basics, Simple Redirects |   |
| 2026-05-21 | 8:45 AM | DeepaC | Content | Shipping rates updated in WooCommerce |   |
| 2026-06-04 | 6:30 AM | JH | Newsletter | Weekly trail newsletter | 18,240 sent |
| 2026-06-11 | 6:30 AM | JH | Newsletter | Weekly trail newsletter | 18,305 sent |
| 2026-06-18 | 6:30 AM | JH | Newsletter | Weekly trail newsletter | 18,377 sent |
| 2026-06-24 | 1:15 PM | JH | Update | Monthly updates: Redis Object Cache 2.7.0, WP Mail Relay 4.7.1 | Last code change before the move. Site Health saved after. |
| 2026-06-25 | 6:30 AM | JH | Newsletter | Weekly trail newsletter | 18,420 sent |
| 2026-07-01 | 9:00 AM | DeepaC | Content | June custom map sales for the file: 74 orders, 31 of them 24x36 | No failed renders reported in June. |
| 2026-07-02 | 6:30 AM | JH | Newsletter | Weekly trail newsletter, July 4 weekend issue | 18,466 sent. Biggest click count this year. |
| 2026-07-04 | 9:05 AM | JulieH | Alert | Closure alert: Graveyard Fields lot full, shared on Facebook |   |
| 2026-07-07 | 5:40 PM | JulieH | Alert | Closure alert: storm damage, Art Loeb section 2, shared on Facebook |   |
| 2026-07-08 | 2:00 AM | host | Hosting | Tryon Street moved us web07 to web12 | No change on our side. |
| 2026-07-09 | 6:30 AM | JH | Newsletter | Weekly trail newsletter | 18,502 sent. Site gave 503s. Ticket opened. |
| 2026-07-10 | 3:20 PM | JH | Plugin | Turned OFF Trailhead Weather Widget and Related Products Carousel | Test asked for by host |
| 2026-07-11 | 8:20 AM | JulieH | Alert | Closure alert: Looking Glass trailhead road, shared on Facebook | 503s again |
| 2026-07-13 | 9:00 AM | JH | Plugin | Turned both plugins back ON, same versions | Test made no difference |
| 2026-07-13 | 9:10 AM | JH | Test | Custom map test renders: 11x17 OK, 18x24 OK, 24x36 gives a 500 | Same on three tries |
| 2026-07-14 | 6:15 PM | JulieH | Alert | Closure alert: flash flooding, Davidson River, shared on Facebook | 503s again |
| 2026-07-16 | 6:30 AM | JH | Newsletter | Weekly trail newsletter | 18,531 sent. 503s again. |
| 2026-07-18 | 8:40 AM | JulieH | Alert | Closure alert: bear activity, Shining Rock, shared on Facebook | 503s again |
| 2026-07-19 | 10:05 AM | JulieH | Alert | Alert lifted: Shining Rock, shared on Facebook | 503s, short |
| 2026-07-20 | 11:30 AM | DeepaC | Content | Refunds for failed 24x36 custom maps, Jul 8 to 19: 17 orders, \$612.00 | \$36.00 each |
| 2026-07-21 | 4:50 PM | JulieH | Alert | Closure alert: rockslide, NC 215, shared on Facebook | 503s again |
| Standing note: /trail-status/ is kept out of the page cache on purpose (since 2024) so closures show right away. Shop, cart and checkout are out too. |   |   |   |   |   |
