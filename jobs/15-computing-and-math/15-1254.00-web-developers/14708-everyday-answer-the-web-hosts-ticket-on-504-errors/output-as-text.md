# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CV-448217\_1\_outages.csv

[Open the file](output/CV-448217_1_outages.csv) · CSV table, 3 KB

| incident\_id | start\_utc | end\_utc | minutes | counted\_in\_credit\_request | cause\_or\_reason | monitor\_result | failing\_locations | peak\_steal\_pct\_10min | highest\_steal\_pct\_60min\_avg | peak\_load\_1min | http\_504\_count | visitor\_gave\_up\_499\_count | max\_children\_warnings | sample\_rid | sample\_page |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| INC-88875 | 2026-07-02 23:40:57 | 2026-07-02 23:44:57 | 4 | no | Our own deployment (maintenance mode, HTTP 503) | HTTP 503 | Los Angeles; Dallas |   |   |   |   |   |   |   |   |
| INC-88951 | 2026-07-09 07:38:06 | 2026-07-09 07:47:06 | 9 | no | Announced maintenance MN-20260709-LAX, inside its window | Connection refused | Los Angeles; Dallas |   |   |   |   |   |   |   |   |
| INC-89586 | 2026-07-09 17:14:08 | 2026-07-09 17:26:08 | 12 | yes | CPU steal on host | Timeout (30 s) | Los Angeles; Dallas | 78.92 | 29.8 | 14.83 | 16 | 5 | 2 | 17f04e552e493e91002336bb8a1acf97 | /portal/cert.php |
| INC-90323 | 2026-07-09 21:06:08 | 2026-07-09 21:15:08 | 9 | yes | CPU steal on host | Timeout (30 s) | Los Angeles; Dallas | 70.01 | 25.1 | 13.93 | 4 | 0 | 1 | 5dd31ddbf1284afd1357ad66ceeac8d4 | /portal/login.php |
| INC-90525 | 2026-07-10 15:47:26 | 2026-07-10 16:01:26 | 14 | yes | CPU steal on host | Timeout (30 s) | Los Angeles; Dallas | 86.86 | 32.0 | 15.0 | 2 | 2 | 3 | d7ef68719537f43014af4d91243e2849 | / |
| INC-91006 | 2026-07-10 18:22:56 | 2026-07-10 18:33:56 | 11 | yes | CPU steal on host | Timeout (30 s) | Los Angeles; Dallas | 88.37 | 27.9 | 14.98 | 12 | 2 | 2 | 7378511c0425c25be7ab17ea5ce7539d | /portal/cert.php |
| INC-91699 | 2026-07-10 22:03:13 | 2026-07-10 22:20:13 | 17 | yes | CPU steal on host | Timeout (30 s) | Los Angeles; Dallas | 85.91 | 35.4 | 15.0 | 6 | 1 | 3 | 6f9372fb64315628182e55ce45f1b87d | /portal/cert.php |
| INC-92141 | 2026-07-11 17:31:50 | 2026-07-11 17:37:50 | 6 | yes | CPU steal on host | Timeout (30 s) | Los Angeles; Dallas | 86.21 | 18.6 | 14.99 | 3 | 0 | 0 | 538df79fe546dd0b2602547c080b9a34 | /portal/cert.php |
| INC-93003 | 2026-07-13 15:32:54 | 2026-07-13 15:45:54 | 13 | yes | CPU steal on host | Timeout (30 s) | Los Angeles; Dallas | 86.88 | 30.5 | 14.98 | 6 | 2 | 2 | 242e9669736dcab9f0da345b22483038 | /portal/due-list.php |
| INC-93783 | 2026-07-13 18:05:45 | 2026-07-13 18:21:45 | 16 | yes | CPU steal on host | Timeout (30 s) | Los Angeles; Dallas | 87.18 | 34.4 | 15.0 | 20 | 9 | 2 | 7333d8f758aac96d6756b2ca8a35fa02 | /portal/cert.php |
| INC-94344 | 2026-07-13 21:18:57 | 2026-07-13 21:30:57 | 12 | yes | CPU steal on host | Timeout (30 s) | Los Angeles; Dallas | 86.72 | 29.3 | 15.0 | 4 | 0 | 2 | feb5a74510d0788e10517ec46ca8ebc6 | /portal/login.php |
| INC-94764 | 2026-07-14 15:11:22 | 2026-07-14 15:26:22 | 15 | yes | CPU steal on host | Timeout (30 s) | Los Angeles; Dallas | 86.88 | 32.5 | 14.99 | 8 | 2 | 2 | d17706ae684aefed59bcc9ab2f519b31 | /portal/cert.php |
| INC-95361 | 2026-07-14 17:02:19 | 2026-07-14 17:21:19 | 19 | yes | CPU steal on host | Timeout (30 s) | Los Angeles; Dallas | 86.9 | 43.9 | 15.0 | 8 | 2 | 3 | c80e81eecf1bb5a7531a6456e1aabb6d | /portal/cert.php |
| INC-95856 | 2026-07-14 20:27:41 | 2026-07-14 20:48:41 | 21 | yes | CPU steal on host | Timeout (30 s) | Los Angeles; Dallas | 87.65 | 41.6 | 15.0 | 32 | 4 | 4 | 14a2c6391690e817b474cc9014cf1a13 | /portal/cert.php |
| INC-96410 | 2026-07-14 22:44:16 | 2026-07-14 22:55:16 | 11 | yes | CPU steal on host | Timeout (30 s) | Los Angeles; Dallas | 71.69 | 27.2 | 14.83 | 8 | 1 | 2 | e44e0052b6a4184a11370f237c218652 | /portal/cert.php |

… (more columns in the original file)

## CV-448217\_2\_access\_extract.log

[Open the file](output/CV-448217_2_access_extract.log) · log, 91 KB

```
# bsm-web01 nginx access log, extract for ticket CV-448217. All times UTC.
# Every logged request in progress during the 13 outages of 9 to 14 July 2026, plus 2 minutes either side.
# Query strings removed. Last part of visitor IP addresses masked with x. Nothing else changed.
# rt = total request time (s), urt = time waiting for PHP (s), rid = request ID. A line is written when the request ends,
# so a 504 logged at 17:17:46 with rt=60 started at 17:16:46.

# INC-89586  09 Jul 17:14:08 to 17:26:08 UTC
198.19.211.x - - [09/Jul/2026:17:15:36 +0000] "GET /portal/login.php HTTP/2.0" 200 4210 "https://www.boxspringsmetrology.com/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0" rt=9.773 urt=9.773 rid=42784a812084a9efea5bfdbfe8698bb7
198.19.211.x - - [09/Jul/2026:17:16:06 +0000] "POST /portal/login.php HTTP/2.0" 302 0 "https://www.boxspringsmetrology.com/portal/login.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0" rt=17.168 urt=17.168 rid=f13eef43c323eb75353faa3a184331f1
198.19.211.x - - [09/Jul/2026:17:16:18 +0000] "GET /portal/certificates.php HTTP/2.0" 200 8807 "https://www.boxspringsmetrology.com/portal/login.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0" rt=11.933 urt=11.933 rid=de3c301a670d71491454e9d458be72e1
198.19.211.x - - [09/Jul/2026:17:17:46 +0000] "GET /portal/cert.php HTTP/2.0" 504 562 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0" rt=60.009 urt=60.009 rid=17f04e552e493e91002336bb8a1acf97
203.0.113.x - - [09/Jul/2026:17:17:47 +0000] "GET /portal/login.php HTTP/2.0" 504 562 "https://www.boxspringsmetrology.com/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=60.004 urt=60.004 rid=d583049a983789fb1b519e455fb6bf79
198.19.206.x - - [09/Jul/2026:17:18:39 +0000] "GET / HTTP/2.0" 504 562 "https://www.google.com/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=60.029 urt=60.029 rid=2fa3654ae30d5cbe115a4503978e46d9
203.0.113.x - - [09/Jul/2026:17:18:58 +0000] "POST /portal/login.php HTTP/2.0" 504 562 "https://www.boxspringsmetrology.com/portal/login.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=60.029 urt=60.029 rid=84939d470d1ae0a2acfb2a89dd9e6439
198.19.211.x - - [09/Jul/2026:17:19:25 +0000] "GET /portal/cert.php HTTP/2.0" 504 562 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0" rt=60.038 urt=60.038 rid=e7ab6849968e4278d7ae795a0e9dcf11
198.19.206.x - - [09/Jul/2026:17:19:52 +0000] "GET /services/electrical/ HTTP/2.0" 504 562 "https://www.boxspringsmetrology.com/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=60.045 urt=60.045 rid=732674aa15dabf03444066dfc29818ec
203.0.113.x - - [09/Jul/2026:17:19:58 +0000] "GET /portal/certificates.php HTTP/2.0" 504 562 "https://www.boxspringsmetrology.com/portal/login.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=60.018 urt=60.018 rid=890debc6442732d56911a21f77d4fcb8
203.0.113.x - - [09/Jul/2026:17:20:16 +0000] "GET /portal/certificates.php HTTP/2.0" 499 0 "https://www.boxspringsmetrology.com/portal/login.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=9.250 urt=9.250 rid=de3985fada9b39468ad6faeea2357319
198.19.206.x - - [09/Jul/2026:17:20:20 +0000] "GET /services/electrical/ HTTP/2.0" 200 12498 "https://www.boxspringsmetrology.com/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=17.650 urt=17.650 rid=4f8355568e1c9bfc98f0a98291ac4157
198.19.211.x - - [09/Jul/2026:17:20:40 +0000] "GET /portal/certificates.php HTTP/2.0" 200 7715 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0" rt=37.513 urt=37.513 rid=03f2b3d2408cd26344a09730163ec47e
198.19.199.x - - [09/Jul/2026:17:21:02 +0000] "GET /portal/login.php HTTP/2.0" 504 562 "https://www.boxspringsmetrology.com/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=60.005 urt=60.005 rid=5efcb0bdabbf8263aa512b66a2021809
198.19.211.x - - [09/Jul/2026:17:21:35 +0000] "GET /portal/cert.php HTTP/2.0" 499 0 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0" rt=46.198 urt=46.198 rid=df9e5c6a677f1f75ca24a9fd520af0ca
198.19.199.x - - [09/Jul/2026:17:21:50 +0000] "POST /portal/login.php HTTP/2.0" 499 0 "https://www.boxspringsmetrology.com/portal/login.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=34.271 urt=34.271 rid=fffd4378537fd6c16906b9c8b3a02bba
203.0.113.x - - [09/Jul/2026:17:22:11 +0000] "GET /portal/cert.php HTTP/2.0" 504 562 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=60.042 urt=60.042 rid=e0767083b73eab2a98ad14a29977eb17
198.19.211.x - - [09/Jul/2026:17:22:48 +0000] "GET /portal/cert.php HTTP/2.0" 504 562 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0" rt=60.053 urt=60.053 rid=65a375ed24c33ba5abc88438df2821e2
198.19.199.x - - [09/Jul/2026:17:22:50 +0000] "GET /portal/certificates.php HTTP/2.0" 504 562 "https://www.boxspringsmetrology.com/portal/login.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=60.011 urt=60.011 rid=e96c7b2e8cf80e3b6b64aa96916085d6
198.18.123.x - - [09/Jul/2026:17:23:38 +0000] "GET /.git/config HTTP/1.1" 404 146 "-" "Mozilla/5.0 (compatible; CensusScan/1.1)" rt=0.000 urt=- rid=db1df6eb2a01bc77bc63d24c7e568da1
198.19.211.x - - [09/Jul/2026:17:23:46 +0000] "GET /portal/cert.php HTTP/2.0" 499 0 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0" rt=23.169 urt=23.169 rid=2605d0921e2107afec2f5d6215cc6b67
203.0.113.x - - [09/Jul/2026:17:23:59 +0000] "GET /portal/cert.php HTTP/2.0" 504 562 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=60.010 urt=60.010 rid=da5c711639dc7917b1e456c96ff8280e
198.19.199.x - - [09/Jul/2026:17:24:04 +0000] "GET /portal/certificates.php HTTP/2.0" 504 562 "https://www.boxspringsmetrology.com/portal/login.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=60.004 urt=60.004 rid=92779d25fa85458dcd98bf515864820d
203.0.113.x - - [09/Jul/2026:17:24:49 +0000] "GET /portal/cert.php HTTP/2.0" 499 0 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=10.310 urt=10.310 rid=a2708c6505ad97b20b977bc4b9f07aed
198.19.211.x - - [09/Jul/2026:17:25:24 +0000] "GET /portal/cert.php HTTP/2.0" 504 562 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0" rt=60.057 urt=60.057 rid=425e535cf39d98b9f93aa3cb0e9a1cb0
198.19.211.x - - [09/Jul/2026:17:25:52 +0000] "GET /portal/certificates.php HTTP/2.0" 200 26722 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0" rt=14.951 urt=14.951 rid=e3795d5f653de8bf542f29de2f160dc9
198.19.199.x - - [09/Jul/2026:17:25:56 +0000] "GET /portal/cert.php HTTP/2.0" 504 562 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=60.024 urt=60.024 rid=1d2e681edcc46d8c8ccf7fc82ad4590c
203.0.113.x - - [09/Jul/2026:17:26:02 +0000] "GET /portal/certificates.php HTTP/2.0" 200 17546 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=42.311 urt=42.311 rid=b5bbf663b36c93b83d022f1bf19a962c
198.19.199.x - - [09/Jul/2026:17:26:28 +0000] "GET /portal/certificates.php HTTP/2.0" 200 19500 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=15.474 urt=15.474 rid=69537e7e0a5d72956d674c3c7648c9d2
198.19.74.x - - [09/Jul/2026:17:26:49 +0000] "GET /portal/login.php HTTP/2.0" 504 562 "https://www.boxspringsmetrology.com/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:151.0) Gecko/20100101 Firefox/151.0" rt=60.003 urt=60.003 rid=7c8b43ba9c27fccd2306327486116d70
203.0.113.x - - [09/Jul/2026:17:26:50 +0000] "GET /portal/cert.php HTTP/2.0" 200 594316 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36" rt=19.980 urt=19.980 rid=0595f340660ae343b72225163eef55fe
198.19.211.x - - [09/Jul/2026:17:26:54 +0000] "GET /portal/cert.php HTTP/2.0" 200 153012 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0" rt=47.624 urt=47.624 rid=d3f21dad6e7006430a98ef9c1f908087
198.19.74.x - - [09/Jul/2026:17:27:08 +0000] "POST /portal/login.php HTTP/2.0" 302 0 "https://www.boxspringsmetrology.com/portal/login.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:151.0) Gecko/20100101 Firefox/151.0" rt=3.503 urt=3.503 rid=57c3055fc395f63a78912744d19a13a6
198.19.74.x - - [09/Jul/2026:17:27:17 +0000] "GET /portal/certificates.php HTTP/2.0" 200 9229 "https://www.boxspringsmetrology.com/portal/login.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:151.0) Gecko/20100101 Firefox/151.0" rt=8.966 urt=8.966 rid=01524d24f7efc1e48a3070bd11cdc871
198.19.211.x - - [09/Jul/2026:17:27:27 +0000] "GET /portal/certificates.php HTTP/2.0" 200 17801 "https://www.boxspringsmetrology.com/portal/certificates.php" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0" rt=11.666 urt=11.666 rid=ac1bb0966f6bac8fdaa6a124a4f51c41
203.0.113.x - - [09/Jul/2026:17:27:34 +0000] "GET / HTTP/2.0" 200 18422 "https://www.bing.com/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0" rt=3.450 urt=3.450 rid=dde89204dad1b05152a00b675998207e

… (the rest is in the original file)
```

## CV-448217\_3\_error\_extract.log

[Open the file](output/CV-448217_3_error_extract.log) · log, 49 KB

```
# bsm-web01 nginx error log and PHP-FPM log, extract for ticket CV-448217. All times UTC.
# Query strings removed. Last part of visitor IP addresses masked with x.

# PART 1. Count per day, 1 to 14 July 2026
# date     PHP Deprecated (CertList.php:88)   upstream timed out (504)   max_children warnings
  01 Jul                  28                             0                       0
  02 Jul                  35                             0                       0
  03 Jul                  23                             0                       0
  04 Jul                  13                             0                       0
  05 Jul                   4                             0                       0
  06 Jul                  31                             0                       0
  07 Jul                  46                             0                       0
  08 Jul                  28                             0                       0
  09 Jul                  29                            20                       3
  10 Jul                  39                            20                       8
  11 Jul                   6                             3                       0
  12 Jul                   6                             0                       0
  13 Jul                  24                            30                       6
  14 Jul                  32                            56                      11

# PART 2. PHP-FPM service log, 1 to 14 July 2026, complete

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

# PART 3. nginx error log, every "upstream timed out" line, 1 to 14 July 2026 (129 lines)

2026/07/09 17:17:46 [error] 967#967: *52277 upstream timed out (110: Connection timed out) while reading response header from upstream, client: 198.19.211.x, server: www.boxspringsmetrology.com, request: "GET /portal/cert.php HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock", host: "www.boxspringsmetrology.com"
2026/07/09 17:17:47 [error] 967#967: *52316 upstream timed out (110: Connection timed out) while reading response header from upstream, client: 203.0.113.x, server: www.boxspringsmetrology.com, request: "GET /portal/login.php HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock", host: "www.boxspringsmetrology.com"
2026/07/09 17:18:39 [error] 967#967: *52354 upstream timed out (110: Connection timed out) while reading response header from upstream, client: 198.19.206.x, server: www.boxspringsmetrology.com, request: "GET / HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock", host: "www.boxspringsmetrology.com"
2026/07/09 17:18:58 [error] 967#967: *52319 upstream timed out (110: Connection timed out) while reading response header from upstream, client: 203.0.113.x, server: www.boxspringsmetrology.com, request: "POST /portal/login.php HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock", host: "www.boxspringsmetrology.com"
2026/07/09 17:19:25 [error] 967#967: *52281 upstream timed out (110: Connection timed out) while reading response header from upstream, client: 198.19.211.x, server: www.boxspringsmetrology.com, request: "GET /portal/cert.php HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock", host: "www.boxspringsmetrology.com"
2026/07/09 17:19:52 [error] 967#967: *52360 upstream timed out (110: Connection timed out) while reading response header from upstream, client: 198.19.206.x, server: www.boxspringsmetrology.com, request: "GET /services/electrical/ HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock", host: "www.boxspringsmetrology.com"
2026/07/09 17:19:58 [error] 967#967: *52323 upstream timed out (110: Connection timed out) while reading response header from upstream, client: 203.0.113.x, server: www.boxspringsmetrology.com, request: "GET /portal/certificates.php HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock", host: "www.boxspringsmetrology.com"
2026/07/09 17:21:02 [error] 967#967: *52367 upstream timed out (110: Connection timed out) while reading response header from upstream, client: 198.19.199.x, server: www.boxspringsmetrology.com, request: "GET /portal/login.php HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock", host: "www.boxspringsmetrology.com"
2026/07/09 17:22:11 [error] 967#967: *52327 upstream timed out (110: Connection timed out) while reading response header from upstream, client: 203.0.113.x, server: www.boxspringsmetrology.com, request: "GET /portal/cert.php HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock", host: "www.boxspringsmetrology.com"
2026/07/09 17:22:48 [error] 967#967: *52290 upstream timed out (110: Connection timed out) while reading response header from upstream, client: 198.19.211.x, server: www.boxspringsmetrology.com, request: "GET /portal/cert.php HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock", host: "www.boxspringsmetrology.com"
2026/07/09 17:22:50 [error] 967#967: *52373 upstream timed out (110: Connection timed out) while reading response header from upstream, client: 198.19.199.x, server: www.boxspringsmetrology.com, request: "GET /portal/certificates.php HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock", host: "www.boxspringsmetrology.com"
2026/07/09 17:23:59 [error] 967#967: *52332 upstream timed out (110: Connection timed out) while reading response header from upstream, client: 203.0.113.x, server: www.boxspringsmetrology.com, request: "GET /portal/cert.php HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock", host: "www.boxspringsmetrology.com"
2026/07/09 17:24:04 [error] 967#967: *52377 upstream timed out (110: Connection timed out) while reading response header from upstream, client: 198.19.199.x, server: www.boxspringsmetrology.com, request: "GET /portal/certificates.php HTTP/2.0", upstream: "fastcgi://unix:/run/php/php8.3-fpm.sock", host: "www.boxspringsmetrology.com"

… (the rest is in the original file)
```

## CV-448217\_4\_sar\_cpu\_extract.txt

[Open the file](output/CV-448217_4_sar_cpu_extract.txt) · text, 82 KB

```
# bsm-web01 sysstat (sar) extract for ticket CV-448217. All times UTC. The time on each line is the END of the 10 minute interval.

# PART 1. Summary per day, worked out from the 10 minute readings

  date         avg steal %   max steal %   max steal %, any 60 min   max user+system %   max memory used %   max load (1 min)
  2026-07-01         0.05          0.13                  0.07                35.80               42.71              0.82
  2026-07-02         0.04          0.13                  0.07                34.93               42.62              0.72
  2026-07-03         0.05          0.14                  0.07                34.61               42.52              0.47
  2026-07-04         0.04          0.11                  0.07                34.41               42.74              0.43
  2026-07-05         0.04          0.12                  0.07                34.98               43.04              0.42
  2026-07-06         0.04          0.15                  0.08                35.64               42.83              0.79
  2026-07-07         0.05          0.10                  0.07                35.56               42.87              0.79
  2026-07-08         0.05          0.15                  0.07                34.54               42.65              0.73
  2026-07-09         5.87         78.92                 29.75                27.63               44.81             14.83
  2026-07-10         7.77         88.37                 35.36                28.31               44.16             15.00
  2026-07-11         4.14         86.21                 18.61                27.31               44.07             14.99
  2026-07-12         3.51         38.91                 20.16                27.13               42.91              1.94
  2026-07-13         7.77         87.18                 34.37                27.56               44.71             15.00
  2026-07-14         9.77         87.65                 43.85                28.59               44.78             15.00

  bsm-web01 was moved from hv-lax-14 to hv-lax-31 on 2026-07-09, off 07:38, on 07:47 UTC (MN-20260709-LAX).
  The highest user+system reading each day is our nightly backup, 10:15 to about 10:40 UTC.

# PART 2. CPU (sar -u) as recorded, 8 July (last full day before the move) to 14 July

Linux 6.8.0-64-generic (bsm-web01) 	2026-07-08 	_x86_64_	(2 CPU)

00:00:01        CPU     %user     %nice   %system   %iowait    %steal     %idle
00:10:01        all      2.34      0.00      0.89      0.34      0.05     96.38
00:20:01        all      2.12      0.00      0.88      0.34      0.00     96.66
00:30:01        all      2.22      0.00      0.83      0.40      0.09     96.46
00:40:01        all      2.20      0.00      0.82      0.39      0.08     96.51
00:50:01        all      2.16      0.00      0.77      0.39      0.05     96.63
01:00:01        all      2.59      0.00      0.79      0.40      0.01     96.21
01:10:01        all      2.13      0.00      0.69      0.38      0.07     96.73
01:20:01        all      1.97      0.00      0.84      0.36      0.04     96.79
01:30:01        all      2.43      0.00      0.75      0.36      0.06     96.40
01:40:01        all      2.49      0.00      0.77      0.36      0.07     96.31
01:50:01        all      1.99      0.00      0.76      0.39      0.04     96.82
02:00:01        all      2.16      0.00      0.85      0.35      0.03     96.61
02:10:01        all      2.17      0.00      0.80      0.38      0.04     96.61
02:20:01        all      1.99      0.00      0.70      0.40      0.01     96.90
02:30:01        all      1.96      0.00      0.86      0.33      0.01     96.84
02:40:01        all      2.27      0.00      0.80      0.39      0.05     96.49
02:50:01        all      1.96      0.00      0.82      0.39      0.08     96.75
03:00:01        all      2.02      0.00      0.78      0.36      0.08     96.76
03:10:01        all      1.88      0.00      0.76      0.35      0.02     96.99
03:20:01        all      1.57      0.00      0.84      0.37      0.02     97.20
03:30:01        all      2.35      0.00      0.79      0.35      0.05     96.46
03:40:01        all      1.93      0.00      0.74      0.35      0.04     96.94
03:50:01        all      2.21      0.00      0.79      0.34      0.05     96.61
04:00:01        all      2.26      0.00      0.73      0.34      0.04     96.63
04:10:01        all      2.48      0.00      0.82      0.39      0.02     96.29
04:20:01        all      2.15      0.00      0.78      0.36      0.05     96.66
04:30:01        all      2.18      0.00      0.73      0.39      0.04     96.66
04:40:01        all      2.05      0.00      0.75      0.39      0.05     96.76
04:50:01        all      2.21      0.00      0.77      0.36      0.12     96.54
05:00:01        all      2.30      0.00      0.83      0.33      0.03     96.51
05:10:01        all      1.86      0.00      0.87      0.42      0.04     96.81
05:20:01        all      1.94      0.00      0.84      0.39      0.00     96.83
05:30:01        all      1.82      0.00      0.76      0.37      0.00     97.05
05:40:01        all      1.91      0.00      0.76      0.39      0.07     96.87
05:50:01        all      2.21      0.00      0.72      0.35      0.03     96.69
06:00:01        all      2.52      0.00      0.87      0.39      0.04     96.18
06:10:01        all      1.98      0.00      0.77      0.38      0.09     96.78
06:20:01        all      2.30      0.00      0.77      0.40      0.03     96.50
06:30:01        all      1.98      0.00      0.81      0.34      0.04     96.83
06:40:01        all      2.33      0.00      0.82      0.37      0.02     96.46
06:50:01        all      2.05      0.00      0.69      0.36      0.01     96.89
07:00:01        all      2.45      0.00      0.86      0.32      0.01     96.36
07:10:01        all      2.21      0.00      0.82      0.37      0.03     96.57
07:20:01        all      2.07      0.00      0.76      0.36      0.02     96.79
07:30:01        all      2.19      0.00      0.78      0.35      0.04     96.64
07:40:01        all      2.25      0.00      0.88      0.35      0.08     96.44
07:50:01        all      2.31      0.00      0.73      0.35      0.04     96.57
08:00:01        all      1.98      0.00      0.81      0.33      0.04     96.84
08:10:01        all      1.76      0.00      0.75      0.38      0.05     97.06
08:20:01        all      1.66      0.00      0.86      0.33      0.04     97.11
08:30:01        all      2.15      0.00      0.73      0.37      0.00     96.75
08:40:01        all      2.30      0.00      0.74      0.39      0.05     96.52
08:50:01        all      2.21      0.00      0.80      0.33      0.07     96.59
09:00:01        all      2.37      0.00      0.83      0.37      0.06     96.37
09:10:01        all      2.10      0.00      0.75      0.35      0.09     96.71
09:20:01        all      2.26      0.00      0.86      0.34      0.07     96.47
09:30:01        all      2.04      0.00      0.73      0.36      0.03     96.84
09:40:01        all      2.04      0.00      0.77      0.37      0.01     96.81
09:50:01        all      2.01      0.00      0.81      0.36      0.04     96.78
10:00:01        all      2.19      0.00      0.80      0.37      0.02     96.62
10:10:01        all      1.83      0.00      0.78      0.38      0.09     96.92
10:20:01        all     16.71      0.00      3.06      5.52      0.04     74.67
10:30:01        all     29.30      0.00      5.24     11.67      0.08     53.71
10:40:01        all      7.90      0.00      1.70      2.81      0.03     87.56
10:50:01        all      1.93      0.00      0.80      0.34      0.03     96.90
11:00:01        all      2.36      0.00      0.76      0.35      0.07     96.46
11:10:01        all      1.90      0.00      0.83      0.34      0.02     96.91
11:20:01        all      1.94      0.00      0.87      0.34      0.03     96.82
11:30:01        all      2.12      0.00      0.75      0.33      0.06     96.74
11:40:01        all      2.14      0.00      0.74      0.37      0.09     96.66
11:50:01        all      2.29      0.00      0.84      0.37      0.02     96.48
12:00:01        all      2.07      0.00      0.80      0.37      0.00     96.76
12:10:01        all      2.24      0.00      0.77      0.38      0.02     96.59
12:20:01        all      2.26      0.00      0.79      0.35      0.05     96.55
12:30:01        all      2.17      0.00      0.74      0.36      0.03     96.70
12:40:01        all      2.30      0.00      0.75      0.33      0.06     96.56
12:50:01        all      2.01      0.00      0.84      0.39      0.08     96.68
13:00:01        all      2.33      0.00      0.84      0.37      0.04     96.42
13:10:01        all      2.21      0.00      0.79      0.35      0.02     96.63
13:20:01        all      2.12      0.00      0.72      0.35      0.06     96.75
13:30:01        all      2.55      0.00      0.84      0.37      0.06     96.18
13:40:01        all      2.41      0.00      0.80      0.38      0.03     96.38
13:50:01        all      2.89      0.00      0.97      0.36      0.07     95.71
14:00:01        all      2.89      0.00      0.87      0.37      0.04     95.83
14:10:01        all      3.21      0.00      0.97      0.38      0.05     95.39
14:20:01        all      3.24      0.00      0.98      0.43      0.06     95.29
14:30:01        all      3.79      0.00      1.09      0.41      0.07     94.64
14:40:01        all      3.65      0.00      1.18      0.45      0.00     94.72
14:50:01        all      4.19      0.00      1.32      0.45      0.07     93.97
15:00:01        all      5.24      0.00      1.36      0.45      0.03     92.92
15:10:01        all      4.92      0.00      1.38      0.47      0.15     93.08
15:20:01        all      5.67      0.00      1.51      0.46      0.03     92.33
15:30:01        all      6.23      0.00      1.66      0.52      0.08     91.51
15:40:01        all      6.01      0.00      1.68      0.56      0.06     91.69
15:50:01        all      6.96      0.00      1.75      0.56      0.05     90.68
16:00:01        all      6.57      0.00      1.84      0.58      0.08     90.93
16:10:01        all      8.75      0.00      1.99      0.59      0.05     88.62
16:20:01        all      9.44      0.00      2.11      0.59      0.01     87.85
16:30:01        all      8.75      0.00      2.12      0.62      0.05     88.46
16:40:01        all      9.10      0.00      2.15      0.61      0.08     88.06
16:50:01        all      9.22      0.00      2.11      0.61      0.12     87.94
17:00:01        all      8.89      0.00      2.13      0.68      0.05     88.25
17:10:01        all      8.65      0.00      2.10      0.63      0.08     88.54
17:20:01        all      8.42      0.00      2.09      0.66      0.05     88.78
17:30:01        all      8.61      0.00      2.09      0.60      0.05     88.65
17:40:01        all      8.20      0.00      2.06      0.66      0.00     89.08
17:50:01        all      7.85      0.00      1.91      0.63      0.01     89.60
18:00:01        all      7.10      0.00      1.88      0.55      0.02     90.45
18:10:01        all      7.14      0.00      1.86      0.57      0.03     90.40
18:20:01        all      6.95      0.00      1.79      0.54      0.03     90.69
18:30:01        all      7.26      0.00      1.69      0.54      0.02     90.49
18:40:01        all      6.36      0.00      1.64      0.60      0.05     91.35
18:50:01        all      6.33      0.00      1.67      0.58      0.05     91.37
19:00:01        all      6.96      0.00      1.68      0.51      0.06     90.79
19:10:01        all      5.79      0.00      1.66      0.54      0.02     91.99
19:20:01        all      6.94      0.00      1.58      0.51      0.02     90.95
19:30:01        all      6.87      0.00      1.71      0.52      0.05     90.85
19:40:01        all      6.78      0.00      1.84      0.56      0.10     90.72
19:50:01        all      6.35      0.00      1.78      0.58      0.08     91.21
20:00:01        all      6.96      0.00      1.81      0.59      0.04     90.60
20:10:01        all      7.64      0.00      1.86      0.57      0.04     89.89
20:20:01        all      7.68      0.00      1.94      0.57      0.04     89.77
20:30:01        all      7.98      0.00      1.94      0.62      0.02     89.44
20:40:01        all      7.85      0.00      2.05      0.56      0.04     89.50
20:50:01        all      8.00      0.00      2.02      0.64      0.10     89.24
21:00:01        all      7.59      0.00      2.10      0.59      0.04     89.68
21:10:01        all      8.51      0.00      2.02      0.63      0.06     88.78
21:20:01        all      8.05      0.00      2.06      0.59      0.02     89.28
21:30:01        all      7.78      0.00      1.95      0.59      0.02     89.66
21:40:01        all      7.97      0.00      1.96      0.58      0.01     89.48
21:50:01        all      6.90      0.00      1.87      0.61      0.02     90.60
22:00:01        all      6.72      0.00      1.77      0.52      0.07     90.92
22:10:01        all      6.45      0.00      1.67      0.54      0.06     91.28
22:20:01        all      5.99      0.00      1.43      0.54      0.06     91.98
22:30:01        all      5.78      0.00      1.47      0.52      0.03     92.20
22:40:01        all      4.87      0.00      1.36      0.45      0.02     93.30
22:50:01        all      4.77      0.00      1.18      0.45      0.02     93.58
23:00:01        all      5.00      0.00      1.16      0.46      0.02     93.36
23:10:01        all      4.06      0.00      1.11      0.41      0.01     94.41
23:20:01        all      3.68      0.00      1.10      0.42      0.02     94.78
23:30:01        all      3.44      0.00      0.97      0.40      0.09     95.10
23:40:01        all      2.93      0.00      0.95      0.42      0.06     95.64
23:50:01        all      2.48      0.00      0.97      0.38      0.05     96.12
Average:      all      4.30      0.00      1.21      0.57      0.05     93.88

Linux 6.8.0-64-generic (bsm-web01) 	2026-07-09 	_x86_64_	(2 CPU)

00:00:01        CPU     %user     %nice   %system   %iowait    %steal     %idle
00:10:01        all      2.08      0.00      0.87      0.42      0.04     96.59
00:20:01        all      1.76      0.00      0.90      0.33      0.03     96.98
00:30:01        all      2.37      0.00      0.74      0.39      0.03     96.47
00:40:01        all      1.84      0.00      0.77      0.37      0.03     96.99
00:50:01        all      2.45      0.00      0.72      0.34      0.01     96.48
01:00:01        all      2.15      0.00      0.71      0.42      0.10     96.62
01:10:01        all      1.92      0.00      0.83      0.39      0.03     96.83
01:20:01        all      2.30      0.00      0.78      0.35      0.02     96.55
01:30:01        all      1.81      0.00      0.84      0.33      0.06     96.96
01:40:01        all      2.18      0.00      0.80      0.37      0.07     96.58
01:50:01        all      2.18      0.00      0.77      0.35      0.00     96.70
02:00:01        all      2.03      0.00      0.73      0.35      0.06     96.83
02:10:01        all      2.29      0.00      0.76      0.35      0.04     96.56
02:20:01        all      2.06      0.00      0.84      0.36      0.08     96.66
02:30:01        all      2.13      0.00      0.76      0.36      0.03     96.72
02:40:01        all      2.04      0.00      0.80      0.36      0.07     96.73
02:50:01        all      2.01      0.00      0.79      0.37      0.03     96.80
03:00:01        all      2.04      0.00      0.71      0.35      0.02     96.88
03:10:01        all      2.36      0.00      0.80      0.37      0.05     96.42
03:20:01        all      2.43      0.00      0.85      0.38      0.04     96.30
03:30:01        all      1.85      0.00      0.78      0.37      0.05     96.95
03:40:01        all      2.23      0.00      0.85      0.34      0.03     96.55
03:50:01        all      2.05      0.00      0.91      0.41      0.02     96.61
04:00:01        all      2.22      0.00      0.69      0.35      0.01     96.73
04:10:01        all      2.11      0.00      0.74      0.37      0.03     96.75
04:20:01        all      2.17      0.00      0.79      0.33      0.06     96.65
04:30:01        all      2.26      0.00      0.77      0.34      0.10     96.53
04:40:01        all      2.24      0.00      0.81      0.38      0.04     96.53
04:50:01        all      2.21      0.00      0.79      0.35      0.05     96.60
05:00:01        all      2.23      0.00      0.73      0.36      0.06     96.62
05:10:01        all      2.02      0.00      0.75      0.32      0.05     96.86
05:20:01        all      1.93      0.00      0.73      0.35      0.05     96.94
05:30:01        all      2.56      0.00      0.80      0.38      0.05     96.21
05:40:01        all      2.20      0.00      0.67      0.40      0.06     96.67
05:50:01        all      2.10      0.00      0.71      0.33      0.02     96.84
06:00:01        all      2.11      0.00      0.73      0.36      0.07     96.73
06:10:01        all      2.06      0.00      0.77      0.33      0.04     96.80
06:20:01        all      2.20      0.00      0.81      0.35      0.03     96.61
06:30:01        all      2.36      0.00      0.75      0.32      0.06     96.51
06:40:01        all      1.85      0.00      0.76      0.34      0.09     96.96
06:50:01        all      2.58      0.00      0.74      0.37      0.04     96.27
07:00:01        all      2.07      0.00      0.78      0.40      0.02     96.73
07:10:01        all      2.05      0.00      0.85      0.36      0.10     96.64
07:20:01        all      2.02      0.00      0.84      0.33      0.05     96.76
07:30:01        all      2.32      0.00      0.73      0.38      0.02     96.55

07:46:42     LINUX RESTART	(2 CPU)

08:00:01        CPU     %user     %nice   %system   %iowait    %steal     %idle
08:10:01        all      1.86      0.00      0.78      0.36      2.25     94.75
08:20:01        all      2.21      0.00      0.75      0.39      2.54     94.11
08:30:01        all      2.10      0.00      0.86      0.33      2.55     94.16
08:40:01        all      2.01      0.00      0.74      0.36      2.65     94.24
08:50:01        all      1.95      0.00      0.82      0.32      2.41     94.50
09:00:01        all      2.25      0.00      0.80      0.37      2.42     94.16
09:10:01        all      2.40      0.00      0.83      0.38      2.91     93.48
09:20:01        all      1.72      0.00      0.82      0.33      2.72     94.41
09:30:01        all      1.98      0.00      0.73      0.35      2.20     94.74
09:40:01        all      2.25      0.00      0.86      0.36      2.42     94.11
09:50:01        all      2.36      0.00      0.80      0.36      3.13     93.35
10:00:01        all      1.94      0.00      0.79      0.34      2.40     94.53
10:10:01        all      2.37      0.00      0.74      0.36      2.46     94.07
10:20:01        all     11.16      0.00      3.11      6.23      8.42     71.08
10:30:01        all     22.29      0.00      5.34     11.59     14.25     46.53
10:40:01        all     19.28      0.00      4.44      9.01     10.26     57.01
10:50:01        all      2.14      0.00      0.77      0.34      2.56     94.19
11:00:01        all      2.19      0.00      0.84      0.36      2.36     94.25
11:10:01        all      1.83      0.00      0.74      0.35      2.98     94.10
11:20:01        all      1.89      0.00      0.85      0.37      2.87     94.02
11:30:01        all      2.39      0.00      0.78      0.35      2.83     93.65
11:40:01        all      2.15      0.00      0.84      0.36      2.63     94.02
11:50:01        all      2.05      0.00      0.87      0.37      2.45     94.26
12:00:01        all      2.23      0.00      0.89      0.35      1.99     94.54
12:10:01        all      1.77      0.00      0.76      0.38      2.33     94.76
12:20:01        all      2.33      0.00      0.79      0.36      2.21     94.31
12:30:01        all      2.61      0.00      0.82      0.35      1.96     94.26
12:40:01        all      1.90      0.00      0.77      0.41      3.14     93.78
12:50:01        all      2.13      0.00      0.75      0.40      2.63     94.09
13:00:01        all      2.38      0.00      0.75      0.36      3.41     93.10
13:10:01        all      2.11      0.00      0.84      0.37      2.59     94.09
13:20:01        all      2.32      0.00      0.77      0.33      2.52     94.06
13:30:01        all      2.34      0.00      0.79      0.39      3.04     93.44
13:40:01        all      2.60      0.00      0.83      0.37      2.91     93.29
13:50:01        all      2.91      0.00      0.85      0.41      3.00     92.83
14:00:01        all      2.91      0.00      0.89      0.40      3.03     92.77
14:10:01        all      2.68      0.00      1.03      0.37      3.37     92.55
14:20:01        all      2.95      0.00      1.01      0.43      3.44     92.17
14:30:01        all      4.13      0.00      1.07      0.43      3.62     90.75
14:40:01        all      3.88      0.00      1.16      0.42      3.74     90.80
14:50:01        all      3.92      0.00      1.22      0.46      4.18     90.22
15:00:01        all      4.61      0.00      1.29      0.50      4.36     89.24
15:10:01        all      4.97      0.00      1.38      0.47      4.50     88.68
15:20:01        all      6.39      0.00      1.46      0.52      4.97     86.66
15:30:01        all      6.07      0.00      1.58      0.56      5.08     86.71
15:40:01        all      6.80      0.00      1.73      0.54      6.13     84.80
15:50:01        all      7.71      0.00      1.83      0.54      6.32     83.60
16:00:01        all      7.26      0.00      1.90      0.55      6.22     84.07
16:10:01        all      7.95      0.00      1.98      0.62     34.79     54.66
16:20:01        all      7.55      0.00      2.06      0.61     38.05     51.73
16:30:01        all      8.61      0.00      2.00      0.60      7.08     81.71
16:40:01        all      8.74      0.00      2.17      0.67      7.41     81.01
16:50:01        all      8.50      0.00      2.11      0.66      7.16     81.57
17:00:01        all      9.34      0.00      2.16      0.60      6.81     81.09
17:10:01        all      8.88      0.00      2.20      0.63      6.95     81.34
17:20:01        all      9.43      0.00      2.24      0.33     71.28     16.72
17:30:01        all      9.46      0.00      2.35      0.30     78.92      8.97
17:40:01        all      7.84      0.00      2.05      0.59      6.67     82.85
17:50:01        all      7.68      0.00      2.03      0.58      6.11     83.60
18:00:01        all      7.74      0.00      1.89      0.57      6.46     83.34
18:10:01        all      7.23      0.00      1.79      0.59      5.70     84.69
18:20:01        all      6.84      0.00      1.81      0.58      5.74     85.03
18:30:01        all      7.13      0.00      1.71      0.54      6.06     84.56
18:40:01        all      6.78      0.00      1.74      0.53      5.46     85.49
18:50:01        all      6.00      0.00      1.72      0.52      5.62     86.14
19:00:01        all      6.34      0.00      1.64      0.55      6.11     85.36
19:10:01        all      6.49      0.00      1.71      0.55      5.24     86.01
19:20:01        all      5.81      0.00      1.64      0.59      5.76     86.20
19:30:01        all      7.17      0.00      1.63      0.55      5.40     85.25
19:40:01        all      7.21      0.00      1.67      0.55      6.26     84.31
19:50:01        all      7.13      0.00      1.70      0.56      6.53     84.08
20:00:01        all      7.01      0.00      1.77      0.57      5.90     84.75
20:10:01        all      7.69      0.00      1.93      0.57      5.80     84.01
20:20:01        all      7.44      0.00      1.91      0.65      6.82     83.18
20:30:01        all      8.11      0.00      2.03      0.63      6.56     82.67
20:40:01        all      8.08      0.00      2.02      0.56      6.47     82.87
20:50:01        all      7.94      0.00      2.06      0.62      6.63     82.75
21:00:01        all      8.04      0.00      2.03      0.57      6.43     82.93
21:10:01        all      9.07      0.00      2.32      0.39     54.77     33.45
21:20:01        all      9.92      0.00      2.36      0.34     70.01     17.37
21:30:01        all      7.68      0.00      1.98      0.61      6.10     83.63
21:40:01        all      6.91      0.00      1.82      0.58      6.14     84.55
21:50:01        all      8.02      0.00      1.78      0.61      6.10     83.49
22:00:01        all      7.22      0.00      1.75      0.53      5.83     84.67
22:10:01        all      6.32      0.00      1.62      0.51      5.60     85.95
22:20:01        all      6.11      0.00      1.59      0.52      4.91     86.87
22:30:01        all      5.43      0.00      1.45      0.49      5.16     87.47
22:40:01        all      5.03      0.00      1.39      0.46      5.02     88.10
22:50:01        all      4.36      0.00      1.28      0.47      3.98     89.91
23:00:01        all      4.54      0.00      1.20      0.46      4.01     89.79
23:10:01        all      3.89      0.00      1.16      0.43      3.63     90.89
23:20:01        all      3.18      0.00      1.02      0.37     34.36     61.07
23:30:01        all      3.13      0.00      1.02      0.41     36.92     58.52
23:40:01        all      3.20      0.00      0.94      0.37      3.24     92.25
23:50:01        all      2.70      0.00      0.92      0.39      2.72     93.27
Average:      all      4.36      0.00      1.25      0.61      5.87     87.91

Linux 6.8.0-64-generic (bsm-web01) 	2026-07-10 	_x86_64_	(2 CPU)

00:00:01        CPU     %user     %nice   %system   %iowait    %steal     %idle
00:10:01        all      2.23      0.00      0.80      0.33      2.68     93.96
00:20:01        all      2.08      0.00      0.75      0.38      2.19     94.60
00:30:01        all      2.56      0.00      0.80      0.33      2.52     93.79
00:40:01        all      2.30      0.00      0.84      0.34      2.82     93.70
00:50:01        all      2.28      0.00      0.75      0.38      2.74     93.85
01:00:01        all      1.85      0.00      0.79      0.36      2.96     94.04
01:10:01        all      2.13      0.00      0.82      0.37      2.32     94.36
01:20:01        all      2.31      0.00      0.85      0.34      2.72     93.78
01:30:01        all      1.93      0.00      0.82      0.34      2.61     94.30
01:40:01        all      2.38      0.00      0.79      0.35      2.84     93.64
01:50:01        all      2.01      0.00      0.74      0.38      2.44     94.43
02:00:01        all      2.24      0.00      0.83      0.40      2.80     93.73
02:10:01        all      2.29      0.00      0.82      0.35      2.67     93.87
02:20:01        all      2.55      0.00      0.91      0.35      2.58     93.61
02:30:01        all      1.89      0.00      0.81      0.32      2.32     94.66
02:40:01        all      2.20      0.00      0.71      0.37      2.78     93.94
02:50:01        all      2.35      0.00      0.84      0.31      2.58     93.92
03:00:01        all      1.90      0.00      0.83      0.37      2.84     94.06
03:10:01        all      1.93      0.00      0.82      0.34      2.76     94.15
03:20:01        all      2.09      0.00      0.85      0.40      2.40     94.26
03:30:01        all      2.13      0.00      0.72      0.33      2.69     94.13
03:40:01        all      2.16      0.00      0.69      0.36      2.44     94.35
03:50:01        all      1.98      0.00      0.73      0.35      2.63     94.31
04:00:01        all      2.09      0.00      0.75      0.35      2.98     93.83
04:10:01        all      2.16      0.00      0.80      0.37      2.37     94.30
04:20:01        all      1.69      0.00      0.80      0.40      2.51     94.60
04:30:01        all      2.08      0.00      0.78      0.37      2.21     94.56
04:40:01        all      1.67      0.00      0.80      0.37      2.40     94.76
04:50:01        all      2.04      0.00      0.77      0.36      2.40     94.43
05:00:01        all      1.89      0.00      0.76      0.33      2.79     94.23
05:10:01        all      2.12      0.00      0.73      0.36      2.70     94.09
05:20:01        all      2.19      0.00      0.85      0.33      2.54     94.09
05:30:01        all      1.99      0.00      0.79      0.39      2.21     94.62
05:40:01        all      2.28      0.00      0.75      0.35      2.69     93.93
05:50:01        all      2.03      0.00      0.75      0.37      2.38     94.47
06:00:01        all      2.76      0.00      0.77      0.37      3.03     93.07
06:10:01        all      2.25      0.00      0.78      0.34      2.19     94.44
06:20:01        all      2.23      0.00      0.81      0.37      2.85     93.74
06:30:01        all      2.03      0.00      0.81      0.37      2.40     94.39
06:40:01        all      1.64      0.00      0.84      0.38      2.42     94.72
06:50:01        all      2.15      0.00      0.79      0.37      2.92     93.77
07:00:01        all      1.70      0.00      0.85      0.34      3.36     93.75
07:10:01        all      2.24      0.00      0.75      0.37      2.55     94.09
07:20:01        all      2.12      0.00      0.85      0.37      2.94     93.72
07:30:01        all      1.82      0.00      0.76      0.37      2.41     94.64
07:40:01        all      2.44      0.00      0.82      0.40      2.89     93.45
07:50:01        all      2.30      0.00      0.78      0.36      2.63     93.93
08:00:01        all      1.83      0.00      0.78      0.37      2.66     94.36
08:10:01        all      2.08      0.00      0.82      0.40      3.06     93.64
08:20:01        all      2.29      0.00      0.81      0.34      2.47     94.09
08:30:01        all      2.09      0.00      0.86      0.40      2.35     94.30
08:40:01        all      2.53      0.00      0.80      0.40      2.96     93.31
08:50:01        all      2.32      0.00      0.88      0.38      2.57     93.85
09:00:01        all      1.89      0.00      0.80      0.38      2.53     94.40
09:10:01        all      1.88      0.00      0.74      0.43      2.83     94.12
09:20:01        all      2.17      0.00      0.79      0.39      2.68     93.97
09:30:01        all      2.48      0.00      0.88      0.39      2.83     93.42
09:40:01        all      2.09      0.00      0.78      0.34      2.73     94.06
09:50:01        all      2.07      0.00      0.79      0.34      2.76     94.04
10:00:01        all      2.11      0.00      0.75      0.32      2.54     94.28
10:10:01        all      1.93      0.00      0.77      0.35      2.80     94.15
10:20:01        all     12.50      0.00      3.04      5.80      7.99     70.67
10:30:01        all     23.02      0.00      5.29     11.23     13.68     46.78
10:40:01        all     19.26      0.00      4.42      9.04     10.28     57.00
10:50:01        all      2.06      0.00      0.76      0.41      2.52     94.25
11:00:01        all      2.39      0.00      0.78      0.37      2.58     93.88
11:10:01        all      1.99      0.00      0.81      0.37      2.63     94.20
11:20:01        all      2.23      0.00      0.80      0.36      2.49     94.12
11:30:01        all      2.29      0.00      0.81      0.34      2.99     93.57
11:40:01        all      2.05      0.00      0.82      0.35      2.40     94.38
11:50:01        all      2.14      0.00      0.69      0.39      2.84     93.94
12:00:01        all      2.41      0.00      0.73      0.37      2.88     93.61
12:10:01        all      2.24      0.00      0.75      0.38      3.29     93.34
12:20:01        all      1.53      0.00      0.78      0.34      2.49     94.86
12:30:01        all      2.05      0.00      0.83      0.35      2.82     93.95
12:40:01        all      2.07      0.00      0.76      0.35      2.69     94.13
12:50:01        all      2.07      0.00      0.85      0.38      2.63     94.07
13:00:01        all      2.23      0.00      0.82      0.36      3.15     93.44
13:10:01        all      2.30      0.00      0.85      0.36      2.42     94.07
13:20:01        all      2.18      0.00      0.89      0.36      2.02     94.55
13:30:01        all      2.06      0.00      0.77      0.36      2.68     94.13
13:40:01        all      2.73      0.00      0.83      0.35      2.94     93.15
13:50:01        all      2.53      0.00      0.90      0.40      2.51     93.66
14:00:01        all      2.51      0.00      0.91      0.40      3.31     92.87
14:10:01        all      3.17      0.00      0.98      0.37      3.65     91.83
14:20:01        all      3.29      0.00      1.02      0.40      3.23     92.06
14:30:01        all      3.88      0.00      1.17      0.44      3.69     90.82
14:40:01        all      3.77      0.00      1.20      0.43      3.58     91.02
14:50:01        all      4.28      0.00      1.21      0.43      4.39     89.69
15:00:01        all      4.99      0.00      1.39      0.50      3.96     89.16
15:10:01        all      5.25      0.00      1.36      0.54      5.45     87.40
15:20:01        all      6.42      0.00      1.49      0.54      5.25     86.30
15:30:01        all      5.84      0.00      1.57      0.52      5.33     86.74
15:40:01        all      6.02      0.00      1.72      0.56      6.36     85.34
15:50:01        all      8.47      0.00      2.14      0.45     46.00     42.94
16:00:01        all      9.39      0.00      2.35      0.26     86.86      1.14
16:10:01        all      8.20      0.00      2.03      0.49     39.03     50.25
16:20:01        all      8.76      0.00      1.94      0.65      6.37     82.28
16:30:01        all      8.98      0.00      2.06      0.64      6.96     81.36
16:40:01        all      8.97      0.00      2.08      0.64      6.78     81.53
16:50:01        all      8.36      0.00      2.12      0.63      7.04     81.85
17:00:01        all      9.05      0.00      2.16      0.61      7.04     81.14
17:10:01        all      8.68      0.00      2.10      0.63     35.98     52.61
17:20:01        all      8.30      0.00      2.02      0.60     39.09     49.99
17:30:01        all      7.99      0.00      2.11      0.66     19.69     69.55
17:40:01        all      8.73      0.00      1.96      0.63      6.72     81.96
17:50:01        all      7.61      0.00      1.90      0.59      6.45     83.45
18:00:01        all      7.20      0.00      1.92      0.59      6.35     83.94
18:10:01        all      6.77      0.00      1.92      0.59      6.19     84.53
18:20:01        all      6.93      0.00      1.79      0.51      5.66     85.11
18:30:01        all      8.38      0.00      1.98      0.23     88.37      1.04
18:40:01        all      8.79      0.00      2.13      0.36     54.12     34.60
18:50:01        all      6.46      0.00      1.68      0.50      5.20     86.16
19:00:01        all      6.74      0.00      1.70      0.56      5.97     85.03
19:10:01        all      6.66      0.00      1.62      0.54      5.54     85.64
19:20:01        all      6.17      0.00      1.62      0.51      5.33     86.37
19:30:01        all      6.53      0.00      1.67      0.52      5.15     86.13
19:40:01        all      6.63      0.00      1.68      0.56      5.37     85.76
19:50:01        all      7.58      0.00      1.73      0.55      6.39     83.75
20:00:01        all      7.56      0.00      1.81      0.58      5.71     84.34
20:10:01        all      7.58      0.00      1.84      0.62      6.53     83.43
20:20:01        all      7.92      0.00      1.90      0.60      5.89     83.69
20:30:01        all      7.83      0.00      1.98      0.58      6.69     82.92
20:40:01        all      7.43      0.00      1.98      0.56      6.43     83.60
20:50:01        all      8.27      0.00      1.99      0.56      6.83     82.35
21:00:01        all      8.19      0.00      1.92      0.60      6.95     82.34
21:10:01        all      8.13      0.00      1.98      0.63      6.68     82.58
21:20:01        all      8.39      0.00      1.89      0.59      6.43     82.70
21:30:01        all      7.57      0.00      1.86      0.56      6.02     83.99
21:40:01        all      8.46      0.00      1.91      0.54      6.18     82.91
21:50:01        all      7.13      0.00      1.79      0.58      6.03     84.47
22:00:01        all      7.43      0.00      1.75      0.56      5.80     84.46
22:10:01        all      8.86      0.00      2.17      0.29     78.55     10.13
22:20:01        all     10.41      0.00      2.43      0.28     85.91      0.97
22:30:01        all      6.23      0.00      1.62      0.44     29.66     62.05
22:40:01        all      5.35      0.00      1.40      0.48      4.86     87.91
22:50:01        all      4.77      0.00      1.26      0.47      3.81     89.69
23:00:01        all      4.15      0.00      1.16      0.45      3.99     90.25
23:10:01        all      3.71      0.00      1.20      0.45      3.50     91.14
23:20:01        all      3.62      0.00      1.02      0.40      3.18     91.78
23:30:01        all      2.96      0.00      0.91      0.42      3.56     92.15
23:40:01        all      2.61      0.00      0.97      0.40      3.30     92.72
23:50:01        all      2.54      0.00      0.97      0.41      2.80     93.28
Average:      all      4.40      0.00      1.25      0.60      7.77     85.99

Linux 6.8.0-64-generic (bsm-web01) 	2026-07-11 	_x86_64_	(2 CPU)

00:00:01        CPU     %user     %nice   %system   %iowait    %steal     %idle
00:10:01        all      2.65      0.00      0.89      0.37      2.77     93.32
00:20:01        all      2.22      0.00      0.73      0.37      2.31     94.37
00:30:01        all      1.97      0.00      0.75      0.37      2.69     94.22
00:40:01        all      1.85      0.00      0.77      0.36      2.85     94.17
00:50:01        all      1.81      0.00      0.80      0.37      2.61     94.41
01:00:01        all      1.99      0.00      0.83      0.36      2.57     94.25
01:10:01        all      2.17      0.00      0.79      0.40      2.54     94.10
01:20:01        all      2.11      0.00      0.78      0.35      2.45     94.31
01:30:01        all      2.18      0.00      0.76      0.36      2.65     94.05
01:40:01        all      2.11      0.00      0.82      0.39      2.59     94.09
01:50:01        all      2.24      0.00      0.71      0.34      2.97     93.74
02:00:01        all      1.79      0.00      0.85      0.34      2.50     94.52
02:10:01        all      2.28      0.00      0.77      0.40      2.89     93.66
02:20:01        all      2.26      0.00      0.82      0.34      2.45     94.13
02:30:01        all      2.21      0.00      0.82      0.42      3.26     93.29
02:40:01        all      2.22      0.00      0.73      0.35      2.51     94.19
02:50:01        all      1.91      0.00      0.84      0.38      2.69     94.18
03:00:01        all      2.23      0.00      0.75      0.35      2.06     94.61
03:10:01        all      2.30      0.00      0.77      0.38      2.81     93.74
03:20:01        all      2.15      0.00      0.81      0.37      3.03     93.64
03:30:01        all      1.90      0.00      0.81      0.38      2.92     93.99
03:40:01        all      1.97      0.00      0.79      0.32      2.78     94.14
03:50:01        all      2.27      0.00      0.85      0.36      3.04     93.48
04:00:01        all      1.70      0.00      0.82      0.34      2.82     94.32
04:10:01        all      2.33      0.00      0.72      0.36      2.45     94.14
04:20:01        all      2.37      0.00      0.76      0.35      2.73     93.79
04:30:01        all      2.16      0.00      0.81      0.38      2.69     93.96
04:40:01        all      2.32      0.00      0.77      0.38      3.15     93.38
04:50:01        all      1.96      0.00      0.69      0.33      2.64     94.38
05:00:01        all      2.24      0.00      0.74      0.37      2.70     93.95
05:10:01        all      2.12      0.00      0.82      0.36      2.76     93.94
05:20:01        all      1.98      0.00      0.80      0.39      2.52     94.31
05:30:01        all      1.86      0.00      0.81      0.36      2.59     94.38

… (the rest is in the original file)
```

## CV-448217\_5\_steal\_chart.png

[Open the file](output/CV-448217_5_steal_chart.png) · picture, 178 KB

Picture, 1408 x 1035 pixels (178 KB).

## CV-448217\_reply.docx

[Open the file](output/CV-448217_reply.docx) · Word document, 40 KB

Hi Lars,

I'm Ravi Mejia, web developer at Box Springs Metrology and technical contact on this account. I'm taking this ticket over from Brittany.

In short: www.boxspringsmetrology.com keeps going down. Pages hang, then show 504 Gateway Time-out after 60 seconds, and it clears by itself. Since you moved bsm-web01 to hv-lax-31 on 9 July (MN-20260709-LAX), the host has not been giving it the CPU it needs. The site has gone down 13 times, 176 minutes in total. CPU steal has averaged up to 43.9% over 60 minutes. Section 2 of your support guide treats anything above 10% as a platform fault, not a plan limit. We don't want the upgrade.

WHAT WE NEED FROM YOU

1\. Pass this ticket to Infrastructure today. It meets two of the tests in section 6: steal above the limit, and a fault that began with your maintenance.

2\. Move bsm-web01 to a different host with CPU to spare. Approved times are under question 5.

3\. Raise the ticket to P2. The site fails several times each working day and we have no workaround. Our customers use it to get their calibration certificates, and one has an auditor on site next week.

4\. Apply the service credit (details below).

5\. Keep the ticket open until we have had 5 working days without a repeat after the move.

WHAT WE CHECKED

\- Steal, from sar on the server: never above 0.15% in any 10 minutes from 1 July until the move. Since the move it has never been below 1.8%, and it peaked at 70% to 88% in every outage.

\- Our own load: everything running on the server used less than 13% of the CPU during the outages. Memory never passed 45%. Our busiest hour in the two weeks was on 6 July, before the move: 115 page requests and no errors.

\- Outside monitor: it calls /healthz.php, which loads none of our code and makes no database call. It timed out from both Los Angeles and Dallas in all 13 outages.

YOUR FINDINGS

\- pm.max_children: this is a result of the fault. All 28 warnings fall inside the outages, and there were none from 1 July to the move. Without CPU, each request holds a PHP process for up to 60 seconds instead of about 2 or less, so the 12 fill up. On 11 July the site went down on 5 page requests, with no such warning.

\- PHP Deprecated, CertList.php line 88: this is ours and we will fix it in our next release. It is harmless. 211 of the 344 notices were logged before the move, when there were no 504s.

\- hv-lax-31 green: we can't see the host, so we can't say what is using its CPU. Please check its load and the other servers on it. Your check on 10 July at 17:48 fell between two outages.

YOUR QUESTIONS

1\. Times, all UTC, July 2026:

Thu 9: 17:14-17:26, 21:06-21:15

Fri 10: 15:47-16:01, 18:22-18:33, 22:03-22:20

Sat 11: 17:31-17:37

Mon 13: 15:32-15:45, 18:05-18:21, 21:18-21:30

Tue 14: 15:11-15:26, 17:02-17:21, 20:27-20:48, 22:44-22:55

Slow but not down, steal peaking at 33% to 39% (times to the nearest 10 minutes):

Thu 9: 16:00-16:20, 23:10-23:30

Fri 10: 17:00-17:30

Sat 11: 21:00-21:30

Sun 12: 18:00-18:40

Mon 13: 17:00-17:20, 23:20-23:40

Tue 14: 16:20-16:40, 19:10-19:30

Request IDs (the time is when the 504 was logged, 60 seconds after the request began):

9 Jul 17:17:46 /portal/cert.php 17f04e552e493e91002336bb8a1acf97

10 Jul 15:57:14 / (home page) d7ef68719537f43014af4d91243e2849

13 Jul 21:27:08 /portal/login.php feb5a74510d0788e10517ec46ca8ebc6

14 Jul 20:29:50 /portal/cert.php 14a2c6391690e817b474cc9014cf1a13

File 1 has one for every outage.

2\. Pages: the whole site. The 129 504s include certificate downloads (43), portal login (43), other portal pages (25), and the home, services, about and quote pages (18).

3\. Who: everyone. The 504s hit 30 visitor addresses on 19 networks, and the monitor failed from both cities. No PHP page finished in under 9 seconds during an outage.

4\. Changes on our side: one. We deployed Portal 3.7 (certificate list paging) on 2 July, 23:40 to 23:44 UTC. The site then ran for over six days with no 504s. Nothing has changed since: no code, cron, database schema or settings. The only change on 9 July was your move.

5\. Upgrade: no. Adding vCPUs on the same host would not fix a shortage of CPU on that host.

Restart: I approve taking bsm-web01 offline once, to move it to a different host, in any of these windows (UTC):

\- Thu 16 July, 03:00 to 12:00 (tonight, our time)

\- Sat 18 July, 03:00 to 12:00, or the same hours on any later day

DO NOT restart or move it on Fri 17 July, 03:00 to 12:00 UTC. We have an overnight job that must not be interrupted. Please also avoid 10:00 to 11:00 UTC on any day, when our backup runs.

Please tell us here which window you will use. If tonight isn't possible, tell us what you can do on hv-lax-31 until Saturday.

SERVICE CREDIT

Please credit July under section 8. Downtime to the end of 14 July is the 13 outages above: 176 of 44,640 minutes, or 99.61% availability. That is below 99.9%, so 10% of \$168.00, or \$16.80, is due so far. Please add any further outages before the fix; below 99.5% the credit is 25%. We have left out our 2 July deployment (4 minutes) and your announced 9 July maintenance (9 minutes).

ATTACHED

1_outages.csv, 2_access_extract.log, 3_error_extract.log, 4_sar_cpu_extract.txt, 5_steal_chart.png (each name starts CV-448217\_)

Regards,

Ravi Mejia

Box Springs Metrology, Inc.
