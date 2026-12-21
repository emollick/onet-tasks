# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## gary-notes.txt

[Open the file](inputs/gary-notes.txt) · text, 8 KB

```
harrowcreek - notes for Carl
Gary Chavez, server ops, Wed 11/18/2026

What's in the folder and where it lives on web-03

  harrowcreek.conf            /etc/nginx/sites-available/harrowcreek.conf
  harrowcreek-redirects.conf  /etc/nginx/snippets/harrowcreek-redirects.conf
  harrowcreek-pool.conf       /etc/php/8.3/fpm/pool.d/harrowcreek.conf
  hc-calendar.php             /var/www/harrowcreek/public/wp-content/plugins/hc-calendar/hc-calendar.php
  harrowcreek-access.log      Mon 11/16 midnight to Wed 11/18 noon
  harrowcreek-error.log       same
  website-move-tracker.xlsx   Malia's

Visitor addresses in the logs went through our scrubber, so they all show as 10.x. Same visitor
keeps the same number. Last two fields in the access log are $request_time and
$upstream_response_time in seconds.

The box
  Ubuntu 24.04, nginx 1.24.0, PHP 8.3 (php8.3-fpm), MariaDB on the same VM. 4 vCPU, 8 GB.
  Two other districts live on it, loganridge and stclair. Each has its own pool, max_children 20.
  They were fine Tuesday. Please leave their files and nginx.conf alone.
  nginx.conf sets nothing for body size or map hash sizes, so those are at the nginx defaults.

  $ free -m   (Wed 11:40, normal load)
                 total        used        free      shared  buff/cache   available
  Mem:            7941        2688         702          61        4551        5253
  Swap:           2047           0        2047

  $ ps, php-fpm workers, count and average resident size
  harrowcreek    3    74 MB
  loganridge     6    76 MB
  stclair        5    73 MB

  I like to keep about 1 GB free for MariaDB when every pool is full.

The old district web server
  Windows box, 10.40.8.21. I shut it off Sunday 11/15 around noon, after the move. It's been wiped.
  Being Windows it never cared about upper or lower case in an address. It also answered
  /Page/58 for the same page as /site/Default.aspx?PageID=58, and people linked to both.
  /site/Default.aspx with nothing after it was the home page.

Calendar
  The district calendar was on that old box. It's on our calendar server now, same events,
  one feed each:
      whole district   https://cal.swhesc.org/feeds/harrowcreek/all.ics
      elementary       https://cal.swhesc.org/feeds/harrowcreek/hces.ics
      middle           https://cal.swhesc.org/feeds/harrowcreek/hcms.ics
      high school      https://cal.swhesc.org/feeds/harrowcreek/hchs.ics
  Buildings update it a few times a day at most. From web-03:

  $ curl -s -o all.ics -w '%{http_code} %{content_type} %{time_total}\n' https://cal.swhesc.org/feeds/harrowcreek/all.ics
  200 text/calendar; charset=utf-8 0.213

  $ head -22 all.ics
  BEGIN:VCALENDAR
  VERSION:2.0
  PRODID:-//SWHESC//Calendar 4.2//EN
  X-WR-CALNAME:Harrow Creek Local Schools
  X-WR-TIMEZONE:America/New_York
  BEGIN:VEVENT
  UID:hc-20261119-0418@cal.swhesc.org
  DTSTAMP:20261116T143002Z
  DTSTART;TZID=America/New_York:20261119T183000
  DTEND;TZID=America/New_York:20261119T200000
  SUMMARY:Board of Education regular meeting
  LOCATION:High School Media Center\, Room 112
  END:VEVENT
  BEGIN:VEVENT
  UID:hc-20261125-0421@cal.swhesc.org
  DTSTAMP:20261116T143002Z
  DTSTART;VALUE=DATE:20261125
  DTEND;VALUE=DATE:20261128
  SUMMARY:No school - Thanksgiving break
  END:VEVENT
  BEGIN:VEVENT
  UID:hc-20261201-0430@cal.swhesc.org

PHP side, Tuesday morning
  $ grep -v NOTICE /var/log/php8.3-fpm.log     (first few, the max_children line is in there 47 times, 5:46 to 7:01)
  [17-Nov-2026 05:45:17] WARNING: [pool harrowcreek] child 21915, script '/var/www/harrowcreek/public/index.php' (request: "GET /index.php") executing too slow (5.744358 sec), logging
  [17-Nov-2026 05:45:24] WARNING: [pool harrowcreek] child 21877, script '/var/www/harrowcreek/public/index.php' (request: "GET /index.php") executing too slow (5.236286 sec), logging
  [17-Nov-2026 05:45:48] WARNING: [pool harrowcreek] child 21902, script '/var/www/harrowcreek/public/index.php' (request: "GET /index.php") executing too slow (5.848720 sec), logging
  [17-Nov-2026 05:45:56] WARNING: [pool harrowcreek] child 21915, script '/var/www/harrowcreek/public/index.php' (request: "GET /index.php") executing too slow (5.024050 sec), logging
  [17-Nov-2026 05:46:07] WARNING: [pool harrowcreek] child 21877, script '/var/www/harrowcreek/public/index.php' (request: "GET /index.php") executing too slow (5.576979 sec), logging
  [17-Nov-2026 05:46:11] WARNING: [pool harrowcreek] server reached pm.max_children setting (5), consider raising it
  [17-Nov-2026 05:46:11] WARNING: [pool harrowcreek] child 21875, script '/var/www/harrowcreek/public/index.php' (request: "GET /index.php") executing too slow (5.234968 sec), logging
  [17-Nov-2026 05:46:15] WARNING: [pool harrowcreek] child 21902, script '/var/www/harrowcreek/public/index.php' (request: "GET /index.php") executing too slow (5.245301 sec), logging
  [17-Nov-2026 05:46:25] WARNING: [pool harrowcreek] child 21915, script '/var/www/harrowcreek/public/index.php' (request: "GET /index.php") executing too slow (5.149172 sec), logging
  [17-Nov-2026 05:46:33] WARNING: [pool harrowcreek] child 21874, script '/var/www/harrowcreek/public/index.php' (request: "GET /index.php") executing too slow (5.261387 sec), logging
  [17-Nov-2026 05:46:37] WARNING: [pool harrowcreek] child 21875, script '/var/www/harrowcreek/public/index.php' (request: "GET /index.php") executing too slow (5.780722 sec), logging
  [17-Nov-2026 05:46:49] WARNING: [pool harrowcreek] child 21877, script '/var/www/harrowcreek/public/index.php' (request: "GET /index.php") executing too slow (5.864870 sec), logging
  [17-Nov-2026 05:46:50] WARNING: [pool harrowcreek] child 21915, script '/var/www/harrowcreek/public/index.php' (request: "GET /index.php") executing too slow (5.763828 sec), logging
  [17-Nov-2026 05:47:04] WARNING: [pool harrowcreek] child 21902, script '/var/www/harrowcreek/public/index.php' (request: "GET /index.php") executing too slow (5.335781 sec), logging

  harrowcreek-slow.log has 1,484 entries since Monday midnight. I looked through a bunch and they are all
  this same one. Two of them:

  [17-Nov-2026 05:54:21]  [pool harrowcreek] pid 21874
  script_filename = /var/www/harrowcreek/public/index.php
  [0x00007f3c2ec1e71a] curl_exec() /var/www/harrowcreek/public/wp-includes/Requests/src/Transport/Curl.php:205
  [0x00007f3c2ec15298] request() /var/www/harrowcreek/public/wp-includes/Requests/src/Requests.php:469
  [0x00007f3c2ec17769] request() /var/www/harrowcreek/public/wp-includes/class-wp-http.php:396
  [0x00007f3c2ec19c37] request() /var/www/harrowcreek/public/wp-includes/class-wp-http.php:615
  [0x00007f3c2ec184f1] get() /var/www/harrowcreek/public/wp-includes/http.php:179
  [0x00007f3c2ec11623] wp_remote_get() /var/www/harrowcreek/public/wp-content/plugins/hc-calendar/hc-calendar.php:28
  [0x00007f3c2ec12982] hc_calendar_fetch() /var/www/harrowcreek/public/wp-content/plugins/hc-calendar/hc-calendar.php:94
  [0x00007f3c2ec117b7] hc_calendar_shortcode() /var/www/harrowcreek/public/wp-includes/shortcodes.php:434
  [0x00007f3c2ec1ece3] do_shortcode_tag() /var/www/harrowcreek/public/wp-includes/shortcodes.php:273
  
  [18-Nov-2026 11:58:43]  [pool harrowcreek] pid 21902
  script_filename = /var/www/harrowcreek/public/index.php
  [0x00007f3c2ec18f94] curl_exec() /var/www/harrowcreek/public/wp-includes/Requests/src/Transport/Curl.php:205
  [0x00007f3c2ec1f146] request() /var/www/harrowcreek/public/wp-includes/Requests/src/Requests.php:469
  [0x00007f3c2ec1af89] request() /var/www/harrowcreek/public/wp-includes/class-wp-http.php:396
  [0x00007f3c2ec14a45] request() /var/www/harrowcreek/public/wp-includes/class-wp-http.php:615
  [0x00007f3c2ec16422] get() /var/www/harrowcreek/public/wp-includes/http.php:179
  [0x00007f3c2ec12204] wp_remote_get() /var/www/harrowcreek/public/wp-content/plugins/hc-calendar/hc-calendar.php:28
  [0x00007f3c2ec1d359] hc_calendar_fetch() /var/www/harrowcreek/public/wp-content/plugins/hc-calendar/hc-calendar.php:94
  [0x00007f3c2ec167c4] hc_calendar_shortcode() /var/www/harrowcreek/public/wp-includes/shortcodes.php:434
  [0x00007f3c2ec1e1de] do_shortcode_tag() /var/www/harrowcreek/public/wp-includes/shortcodes.php:273

Friday 11/20, 5:30 am
  I copy your four files over the ones above, run nginx -t, then reload nginx and php8.3-fpm.
  Keep the names the same and I can't get it wrong. No new plugins or packages please.
  There's no object cache or page cache on this site, it's plain WordPress 6.8.
```

## harrowcreek-access.log

[Open the file](inputs/harrowcreek-access.log) · log, 2.1 MB

```
10.66.0.16 - - [16/Nov/2026:00:03:09 -0500] "GET /Downloads/HCHS/HCHS%20Map.pdf HTTP/2.0" 404 162 "-" "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)" rt=0.000 urt=-
10.64.109.248 - - [16/Nov/2026:00:03:16 -0500] "GET /high-school/ HTTP/2.0" 200 22621 "-" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Mobile/15E148 Safari/604.1" rt=20.406 urt=20.406
10.63.92.46 - - [16/Nov/2026:00:10:52 -0500] "GET /enrollment/open-enrollment/ HTTP/2.0" 200 28866 "-" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Mobile/15E148 Safari/604.1" rt=0.184 urt=0.184
10.63.92.46 - - [16/Nov/2026:00:11:54 -0500] "GET / HTTP/2.0" 200 17000 "https://www.harrowcreeklocal.org/high-school/" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Mobile/15E148 Safari/604.1" rt=0.432 urt=0.432
10.63.92.46 - - [16/Nov/2026:00:11:57 -0500] "GET /high-school/ HTTP/2.0" 200 22625 "https://www.harrowcreeklocal.org/enrollment/open-enrollment/" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Mobile/15E148 Safari/604.1" rt=20.406 urt=20.406
10.66.0.11 - - [16/Nov/2026:00:17:53 -0500] "GET /site/Default.aspx?PageID=59 HTTP/2.0" 404 12109 "-" "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)" rt=0.210 urt=0.210
10.66.0.14 - - [16/Nov/2026:00:20:08 -0500] "GET /high-school/ HTTP/2.0" 200 22664 "-" "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)" rt=20.223 urt=20.223
10.66.0.15 - - [16/Nov/2026:00:39:57 -0500] "GET /enrollment/open-enrollment/ HTTP/2.0" 200 28817 "-" "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)" rt=0.242 urt=0.242
10.66.0.14 - - [16/Nov/2026:00:51:32 -0500] "GET /food-services/ HTTP/2.0" 200 18750 "-" "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)" rt=0.414 urt=0.414
10.66.1.20 - - [16/Nov/2026:01:09:19 -0500] "GET /Page/94 HTTP/2.0" 404 12180 "-" "Mozilla/5.0 (compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm)" rt=0.258 urt=0.258
10.62.58.58 - - [16/Nov/2026:01:25:38 -0500] "GET /families/handbooks/ HTTP/2.0" 200 14754 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36" rt=0.187 urt=0.187
10.62.58.58 - - [16/Nov/2026:01:26:35 -0500] "GET /food-services/menus/ HTTP/2.0" 200 28983 "https://www.harrowcreeklocal.org/families/handbooks/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36" rt=0.411 urt=0.411
10.62.58.58 - - [16/Nov/2026:01:26:39 -0500] "GET /wp-content/uploads/menus/elementary-lunch-menu.pdf HTTP/2.0" 200 412338 "https://www.harrowcreeklocal.org/food-services/menus/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36" rt=0.352 urt=-
10.62.58.58 - - [16/Nov/2026:01:27:42 -0500] "GET /food-services/menus/ HTTP/2.0" 200 28990 "https://www.harrowcreeklocal.org/food-services/menus/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36" rt=0.467 urt=0.467
10.62.58.58 - - [16/Nov/2026:01:28:17 -0500] "GET /academics/special-education/ HTTP/2.0" 200 23505 "https://www.harrowcreeklocal.org/food-services/menus/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36" rt=0.313 urt=0.313
10.62.23.211 - - [16/Nov/2026:01:43:29 -0500] "GET /about/superintendent/ HTTP/2.0" 200 23175 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36" rt=0.202 urt=0.202
10.61.80.34 - - [16/Nov/2026:01:59:41 -0500] "GET / HTTP/2.0" 200 16994 "-" "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Mobile Safari/537.36" rt=0.255 urt=0.255
10.62.196.115 - - [16/Nov/2026:02:10:17 -0500] "GET /academics/ HTTP/2.0" 200 28144 "-" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Mobile/15E148 Safari/604.1" rt=0.268 urt=0.268
10.66.0.16 - - [16/Nov/2026:03:01:19 -0500] "GET /Page/20 HTTP/2.0" 404 12169 "-" "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)" rt=0.237 urt=0.237
10.67.9.14 - - [16/Nov/2026:03:12:09 -0500] "GET /wp-login.php HTTP/2.0" 200 43510 "-" "python-requests/2.32.3" rt=0.287 urt=0.287
10.67.9.14 - - [16/Nov/2026:03:12:10 -0500] "GET /xmlrpc.php HTTP/2.0" 405 42 "-" "python-requests/2.32.3" rt=0.465 urt=0.465
10.64.255.60 - - [16/Nov/2026:03:13:48 -0500] "GET /transportation/ HTTP/2.0" 200 25512 "-" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Mobile/15E148 Safari/604.1" rt=0.463 urt=0.463
10.66.1.20 - - [16/Nov/2026:03:52:01 -0500] "GET /Downloads/HCHS/BellSchedule.pdf HTTP/2.0" 404 162 "-" "Mozilla/5.0 (compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm)" rt=0.000 urt=-
10.64.220.24 - - [16/Nov/2026:04:12:42 -0500] "GET / HTTP/2.0" 200 17028 "-" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Mobile/15E148 Safari/604.1" rt=0.176 urt=0.176
10.64.220.24 - - [16/Nov/2026:04:13:08 -0500] "GET /food-services/menus/ HTTP/2.0" 200 28969 "https://www.harrowcreeklocal.org/" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Mobile/15E148 Safari/604.1" rt=0.314 urt=0.314
10.64.220.24 - - [16/Nov/2026:04:13:13 -0500] "GET /wp-content/uploads/menus/elementary-lunch-menu.pdf HTTP/2.0" 200 412338 "https://www.harrowcreeklocal.org/food-services/menus/" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Mobile/15E148 Safari/604.1" rt=0.162 urt=-
10.64.220.24 - - [16/Nov/2026:04:13:31 -0500] "GET /food-services/menus/ HTTP/2.0" 200 29004 "https://www.harrowcreeklocal.org/food-services/menus/" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Mobile/15E148 Safari/604.1" rt=0.241 urt=0.241
10.66.0.12 - - [16/Nov/2026:04:13:38 -0500] "GET /site/Default.aspx?PageID=64 HTTP/2.0" 404 12112 "-" "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)" rt=0.256 urt=0.256
10.64.220.24 - - [16/Nov/2026:04:14:01 -0500] "GET /families/ HTTP/2.0" 200 22289 "https://www.harrowcreeklocal.org/food-services/menus/" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Mobile/15E148 Safari/604.1" rt=0.172 urt=0.172
10.66.0.12 - - [16/Nov/2026:04:20:59 -0500] "GET /Downloads/Tech/AUP.pdf HTTP/2.0" 404 162 "-" "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)" rt=0.000 urt=-
10.63.16.102 - - [16/Nov/2026:04:36:06 -0500] "GET / HTTP/2.0" 200 16991 "-" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Mobile/15E148 Safari/604.1" rt=0.470 urt=0.470
10.63.16.102 - - [16/Nov/2026:04:37:02 -0500] "GET / HTTP/2.0" 200 17036 "https://www.harrowcreeklocal.org/" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Mobile/15E148 Safari/604.1" rt=0.355 urt=0.355
10.64.250.205 - - [16/Nov/2026:04:46:35 -0500] "GET / HTTP/2.0" 200 17003 "-" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36" rt=0.390 urt=0.390
10.66.0.11 - - [16/Nov/2026:04:51:38 -0500] "GET /Downloads/HCHS/HCHS%20Map.pdf HTTP/2.0" 404 162 "-" "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)" rt=0.000 urt=-
10.66.0.13 - - [16/Nov/2026:05:03:56 -0500] "GET /high-school/contact/ HTTP/2.0" 200 16351 "-" "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)" rt=0.302 urt=0.302
10.66.1.20 - - [16/Nov/2026:05:04:59 -0500] "GET /site/Default.aspx?PageID=59 HTTP/2.0" 404 12126 "-" "Mozilla/5.0 (compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm)" rt=0.193 urt=0.193
10.63.212.216 - - [16/Nov/2026:05:09:41 -0500] "GET /enrollment/ HTTP/2.0" 200 15043 "-" "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Mobile Safari/537.36" rt=0.444 urt=0.444
10.61.223.85 - - [16/Nov/2026:05:09:57 -0500] "GET /transportation/delays-closings/ HTTP/2.0" 200 22384 "-" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Mobile/15E148 Safari/604.1" rt=0.315 urt=0.315
10.61.106.151 - - [16/Nov/2026:05:15:49 -0500] "GET / HTTP/2.0" 200 16967 "-" "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Mobile Safari/537.36" rt=0.217 urt=0.217
10.61.106.151 - - [16/Nov/2026:05:16:20 -0500] "GET /families/forms/ HTTP/2.0" 200 23829 "https://www.harrowcreeklocal.org/" "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Mobile Safari/537.36" rt=0.370 urt=0.370
10.62.1.47 - - [16/Nov/2026:05:16:22 -0500] "GET /food-services/menus/ HTTP/2.0" 200 29027 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0" rt=0.249 urt=0.249
10.61.106.151 - - [16/Nov/2026:05:16:34 -0500] "GET /wp-content/uploads/2026/11/student-parent-handbook-2026-27.pdf HTTP/2.0" 200 935240 "https://www.harrowcreeklocal.org/families/forms/" "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Mobile Safari/537.36" rt=0.753 urt=-
10.62.139.254 - - [16/Nov/2026:05:16:47 -0500] "GET /elementary/ HTTP/2.0" 200 29765 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36" rt=20.239 urt=20.239
10.62.26.28 - - [16/Nov/2026:05:17:07 -0500] "GET / HTTP/2.0" 200 16987 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36" rt=0.336 urt=0.336
10.62.139.254 - - [16/Nov/2026:05:17:07 -0500] "GET /about/staff-directory/ HTTP/2.0" 200 28436 "https://www.harrowcreeklocal.org/elementary/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36" rt=0.359 urt=0.359
10.62.26.28 - - [16/Nov/2026:05:17:37 -0500] "GET /calendar/ HTTP/2.0" 200 28256 "https://www.harrowcreeklocal.org/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36" rt=20.343 urt=20.343
10.62.139.254 - - [16/Nov/2026:05:17:46 -0500] "GET / HTTP/2.0" 200 17035 "https://www.harrowcreeklocal.org/about/staff-directory/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36" rt=0.365 urt=0.365
10.62.26.28 - - [16/Nov/2026:05:18:31 -0500] "GET /high-school/ HTTP/2.0" 200 22608 "https://www.harrowcreeklocal.org/calendar/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36" rt=20.170 urt=20.170
10.63.176.246 - - [16/Nov/2026:05:22:18 -0500] "GET /high-school/ HTTP/2.0" 200 22661 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36" rt=20.254 urt=20.254
10.64.201.117 - - [16/Nov/2026:05:27:05 -0500] "GET /news/ HTTP/2.0" 200 14016 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36" rt=0.327 urt=0.327
10.64.120.64 - - [16/Nov/2026:05:27:56 -0500] "GET /news/ HTTP/2.0" 200 13988 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36" rt=0.391 urt=0.391

… (the rest is in the original file)
```

## harrowcreek-error.log

[Open the file](inputs/harrowcreek-error.log) · log, 643 KB

```
2026/11/16 00:03:09 [error] 1182#1182: *48213 open() "/var/www/harrowcreek/public/Downloads/HCHS/HCHS Map.pdf" failed (2: No such file or directory), client: 10.66.0.16, server: www.harrowcreeklocal.org, request: "GET /Downloads/HCHS/HCHS%20Map.pdf HTTP/2.0", host: "www.harrowcreeklocal.org"
2026/11/16 00:03:16 [error] 1182#1182: *48212 FastCGI sent in stderr: "PHP message: hc-calendar: cal 16 failed: cURL error 28: Connection timed out after 20001 milliseconds" while reading response header from upstream, client: 10.64.109.248, server: www.harrowcreeklocal.org, request: "GET /high-school/ HTTP/2.0", upstream: "fastcgi://unix:/run/php/harrowcreek.sock", host: "www.harrowcreeklocal.org"
2026/11/16 00:11:57 [error] 1182#1182: *48219 FastCGI sent in stderr: "PHP message: hc-calendar: cal 16 failed: cURL error 28: Connection timed out after 20002 milliseconds" while reading response header from upstream, client: 10.63.92.46, server: www.harrowcreeklocal.org, request: "GET /high-school/ HTTP/2.0", upstream: "fastcgi://unix:/run/php/harrowcreek.sock", host: "www.harrowcreeklocal.org", referrer: "https://www.harrowcreeklocal.org/enrollment/open-enrollment/"
2026/11/16 00:20:08 [error] 1182#1182: *48226 FastCGI sent in stderr: "PHP message: hc-calendar: cal 16 failed: cURL error 28: Connection timed out after 20001 milliseconds" while reading response header from upstream, client: 10.66.0.14, server: www.harrowcreeklocal.org, request: "GET /high-school/ HTTP/2.0", upstream: "fastcgi://unix:/run/php/harrowcreek.sock", host: "www.harrowcreeklocal.org"
2026/11/16 03:52:01 [error] 1182#1182: *48260 open() "/var/www/harrowcreek/public/Downloads/HCHS/BellSchedule.pdf" failed (2: No such file or directory), client: 10.66.1.20, server: www.harrowcreeklocal.org, request: "GET /Downloads/HCHS/BellSchedule.pdf HTTP/2.0", host: "www.harrowcreeklocal.org"
2026/11/16 04:20:59 [error] 1182#1182: *48274 open() "/var/www/harrowcreek/public/Downloads/Tech/AUP.pdf" failed (2: No such file or directory), client: 10.66.0.12, server: www.harrowcreeklocal.org, request: "GET /Downloads/Tech/AUP.pdf HTTP/2.0", host: "www.harrowcreeklocal.org"
2026/11/16 04:51:38 [error] 1182#1182: *48282 open() "/var/www/harrowcreek/public/Downloads/HCHS/HCHS Map.pdf" failed (2: No such file or directory), client: 10.66.0.11, server: www.harrowcreeklocal.org, request: "GET /Downloads/HCHS/HCHS%20Map.pdf HTTP/2.0", host: "www.harrowcreeklocal.org"
2026/11/16 05:16:47 [error] 1182#1182: *48301 FastCGI sent in stderr: "PHP message: hc-calendar: cal 14 failed: cURL error 28: Connection timed out after 20002 milliseconds" while reading response header from upstream, client: 10.62.139.254, server: www.harrowcreeklocal.org, request: "GET /elementary/ HTTP/2.0", upstream: "fastcgi://unix:/run/php/harrowcreek.sock", host: "www.harrowcreeklocal.org"
2026/11/16 05:17:37 [error] 1182#1182: *48310 FastCGI sent in stderr: "PHP message: hc-calendar: cal 12 failed: cURL error 28: Connection timed out after 20002 milliseconds" while reading response header from upstream, client: 10.62.26.28, server: www.harrowcreeklocal.org, request: "GET /calendar/ HTTP/2.0", upstream: "fastcgi://unix:/run/php/harrowcreek.sock", host: "www.harrowcreeklocal.org", referrer: "https://www.harrowcreeklocal.org/"
2026/11/16 05:18:31 [error] 1182#1182: *48316 FastCGI sent in stderr: "PHP message: hc-calendar: cal 16 failed: cURL error 28: Connection timed out after 20002 milliseconds" while reading response header from upstream, client: 10.62.26.28, server: www.harrowcreeklocal.org, request: "GET /high-school/ HTTP/2.0", upstream: "fastcgi://unix:/run/php/harrowcreek.sock", host: "www.harrowcreeklocal.org", referrer: "https://www.harrowcreeklocal.org/calendar/"
2026/11/16 05:22:18 [error] 1182#1182: *48318 FastCGI sent in stderr: "PHP message: hc-calendar: cal 16 failed: cURL error 28: Connection timed out after 20000 milliseconds" while reading response header from upstream, client: 10.63.176.246, server: www.harrowcreeklocal.org, request: "GET /high-school/ HTTP/2.0", upstream: "fastcgi://unix:/run/php/harrowcreek.sock", host: "www.harrowcreeklocal.org"
2026/11/16 05:35:39 [error] 1182#1182: *48329 FastCGI sent in stderr: "PHP message: hc-calendar: cal 14 failed: cURL error 28: Connection timed out after 20002 milliseconds" while reading response header from upstream, client: 10.63.159.187, server: www.harrowcreeklocal.org, request: "GET /elementary/ HTTP/2.0", upstream: "fastcgi://unix:/run/php/harrowcreek.sock", host: "www.harrowcreeklocal.org", referrer: "https://www.harrowcreeklocal.org/"
2026/11/16 05:46:49 [error] 1182#1182: *48338 open() "/var/www/harrowcreek/public/Downloads/Nurse/MedicationForm.pdf" failed (2: No such file or directory), client: 10.66.0.15, server: www.harrowcreeklocal.org, request: "GET /Downloads/Nurse/MedicationForm.pdf HTTP/2.0", host: "www.harrowcreeklocal.org"
2026/11/16 05:50:11 [error] 1182#1182: *48344 FastCGI sent in stderr: "PHP message: hc-calendar: cal 16 failed: cURL error 28: Connection timed out after 20000 milliseconds" while reading response header from upstream, client: 10.63.188.142, server: www.harrowcreeklocal.org, request: "GET /high-school/ HTTP/2.0", upstream: "fastcgi://unix:/run/php/harrowcreek.sock", host: "www.harrowcreeklocal.org", referrer: "https://www.harrowcreeklocal.org/"
2026/11/16 05:57:16 [error] 1182#1182: *48352 open() "/var/www/harrowcreek/public/Downloads/Athletics/FallSports2025.pdf" failed (2: No such file or directory), client: 10.66.0.16, server: www.harrowcreeklocal.org, request: "GET /Downloads/Athletics/FallSports2025.pdf HTTP/2.0", host: "www.harrowcreeklocal.org"
2026/11/16 06:03:15 [error] 1182#1182: *48365 open() "/var/www/harrowcreek/public/Downloads/Transportation/Bus Change Form.pdf" failed (2: No such file or directory), client: 10.66.0.13, server: www.harrowcreeklocal.org, request: "GET /Downloads/Transportation/Bus%20Change%20Form.pdf HTTP/2.0", host: "www.harrowcreeklocal.org"
2026/11/16 06:06:43 [error] 1182#1182: *48381 open() "/var/www/harrowcreek/public/Downloads/Menus/ElemLunch.pdf" failed (2: No such file or directory), client: 10.63.199.16, server: www.harrowcreeklocal.org, request: "GET /Downloads/Menus/ElemLunch.pdf HTTP/2.0", host: "www.harrowcreeklocal.org"
2026/11/16 06:06:50 [error] 1182#1182: *48376 FastCGI sent in stderr: "PHP message: hc-calendar: cal 12 failed: cURL error 28: Connection timed out after 20001 milliseconds" while reading response header from upstream, client: 10.62.162.15, server: www.harrowcreeklocal.org, request: "GET /calendar/ HTTP/2.0", upstream: "fastcgi://unix:/run/php/harrowcreek.sock", host: "www.harrowcreeklocal.org"
2026/11/16 06:09:24 [error] 1182#1182: *48390 FastCGI sent in stderr: "PHP message: hc-calendar: cal 14 failed: cURL error 28: Connection timed out after 20001 milliseconds" while reading response header from upstream, client: 10.63.240.179, server: www.harrowcreeklocal.org, request: "GET /elementary/ HTTP/2.0", upstream: "fastcgi://unix:/run/php/harrowcreek.sock", host: "www.harrowcreeklocal.org"
2026/11/16 06:15:05 [error] 1182#1182: *48402 FastCGI sent in stderr: "PHP message: hc-calendar: cal 12 failed: cURL error 28: Connection timed out after 20002 milliseconds" while reading response header from upstream, client: 10.63.107.240, server: www.harrowcreeklocal.org, request: "GET /calendar/ HTTP/2.0", upstream: "fastcgi://unix:/run/php/harrowcreek.sock", host: "www.harrowcreeklocal.org", referrer: "https://www.harrowcreeklocal.org/families/forms/"
2026/11/16 06:16:28 [error] 1182#1182: *48403 FastCGI sent in stderr: "PHP message: hc-calendar: cal 15 failed: cURL error 28: Connection timed out after 20001 milliseconds" while reading response header from upstream, client: 10.63.87.31, server: www.harrowcreeklocal.org, request: "GET /middle/ HTTP/2.0", upstream: "fastcgi://unix:/run/php/harrowcreek.sock", host: "www.harrowcreeklocal.org"
2026/11/16 06:21:00 [error] 1182#1182: *48416 FastCGI sent in stderr: "PHP message: hc-calendar: cal 14 failed: cURL error 28: Connection timed out after 20001 milliseconds" while reading response header from upstream, client: 10.62.58.23, server: www.harrowcreeklocal.org, request: "GET /elementary/ HTTP/2.0", upstream: "fastcgi://unix:/run/php/harrowcreek.sock", host: "www.harrowcreeklocal.org"
2026/11/16 06:39:01 [error] 1182#1182: *48611 FastCGI sent in stderr: "PHP message: hc-calendar: cal 12 failed: cURL error 28: Connection timed out after 20002 milliseconds" while reading response header from upstream, client: 10.63.95.96, server: www.harrowcreeklocal.org, request: "GET /calendar/ HTTP/2.0", upstream: "fastcgi://unix:/run/php/harrowcreek.sock", host: "www.harrowcreeklocal.org"
2026/11/16 06:56:17 [error] 1182#1182: *48651 open() "/var/www/harrowcreek/public/Downloads/Menus/ElemLunch.pdf" failed (2: No such file or directory), client: 10.63.80.84, server: www.harrowcreeklocal.org, request: "GET /Downloads/Menus/ElemLunch.pdf HTTP/2.0", host: "www.harrowcreeklocal.org", referrer: "https://www.google.com/"
2026/11/16 06:57:11 [error] 1182#1182: *48660 FastCGI sent in stderr: "PHP message: hc-calendar: cal 14 failed: cURL error 28: Connection timed out after 20001 milliseconds" while reading response header from upstream, client: 10.64.122.202, server: www.harrowcreeklocal.org, request: "GET /elementary/ HTTP/2.0", upstream: "fastcgi://unix:/run/php/harrowcreek.sock", host: "www.harrowcreeklocal.org", referrer: "https://www.harrowcreeklocal.org/"
2026/11/16 06:58:38 [error] 1182#1182: *48670 FastCGI sent in stderr: "PHP message: hc-calendar: cal 15 failed: cURL error 28: Connection timed out after 20002 milliseconds" while reading response header from upstream, client: 10.61.63.80, server: www.harrowcreeklocal.org, request: "GET /middle/ HTTP/2.0", upstream: "fastcgi://unix:/run/php/harrowcreek.sock", host: "www.harrowcreeklocal.org"
2026/11/16 07:08:10 [error] 1182#1182: *48693 FastCGI sent in stderr: "PHP message: hc-calendar: cal 14 failed: cURL error 28: Connection timed out after 20000 milliseconds" while reading response header from upstream, client: 10.62.196.206, server: www.harrowcreeklocal.org, request: "GET /elementary/ HTTP/2.0", upstream: "fastcgi://unix:/run/php/harrowcreek.sock", host: "www.harrowcreeklocal.org", referrer: "https://www.harrowcreeklocal.org/"
2026/11/16 07:11:15 [error] 1182#1182: *48717 open() "/var/www/harrowcreek/public/Downloads/ParentHandbook2627.pdf" failed (2: No such file or directory), client: 10.64.180.207, server: www.harrowcreeklocal.org, request: "GET /Downloads/ParentHandbook2627.pdf HTTP/2.0", host: "www.harrowcreeklocal.org", referrer: "https://www.google.com/"
2026/11/16 07:18:28 [error] 1182#1182: *48738 FastCGI sent in stderr: "PHP message: hc-calendar: cal 14 failed: cURL error 28: Connection timed out after 20001 milliseconds" while reading response header from upstream, client: 10.62.82.165, server: www.harrowcreeklocal.org, request: "GET /elementary/ HTTP/2.0", upstream: "fastcgi://unix:/run/php/harrowcreek.sock", host: "www.harrowcreeklocal.org"
2026/11/16 07:19:21 [error] 1182#1182: *48741 FastCGI sent in stderr: "PHP message: hc-calendar: cal 16 failed: cURL error 28: Connection timed out after 20001 milliseconds" while reading response header from upstream, client: 10.62.82.165, server: www.harrowcreeklocal.org, request: "GET /high-school/ HTTP/2.0", upstream: "fastcgi://unix:/run/php/harrowcreek.sock", host: "www.harrowcreeklocal.org", referrer: "https://www.harrowcreeklocal.org/"
2026/11/16 07:19:52 [error] 1182#1182: *48744 FastCGI sent in stderr: "PHP message: hc-calendar: cal 12 failed: cURL error 28: Connection timed out after 20001 milliseconds" while reading response header from upstream, client: 10.64.182.151, server: www.harrowcreeklocal.org, request: "GET /calendar/ HTTP/2.0", upstream: "fastcgi://unix:/run/php/harrowcreek.sock", host: "www.harrowcreeklocal.org"

… (the rest is in the original file)
```

## harrowcreek-pool.conf

[Open the file](inputs/harrowcreek-pool.conf) · CONF file, 1 KB

```
; /etc/php/8.3/fpm/pool.d/harrowcreek.conf
; (saved as harrowcreek-pool.conf so it doesn't get mixed up with the nginx file)
[harrowcreek]
user  = harrowcreek
group = harrowcreek

listen = /run/php/harrowcreek.sock
listen.owner = www-data
listen.group = www-data
listen.mode  = 0660

pm = dynamic
pm.max_children      = 5
pm.start_servers     = 2
pm.min_spare_servers = 1
pm.max_spare_servers = 3
pm.max_requests      = 500

request_slowlog_timeout = 5s
slowlog = /var/log/php/harrowcreek-slow.log

php_admin_value[memory_limit]        = 256M
php_admin_value[upload_max_filesize] = 2M
php_admin_value[post_max_size]       = 8M
php_admin_value[max_execution_time]  = 60
php_admin_flag[display_errors]       = off
php_admin_flag[log_errors]           = on
```

## harrowcreek-redirects.conf

[Open the file](inputs/harrowcreek-redirects.conf) · CONF file, 2 KB

```
# /etc/nginx/snippets/harrowcreek-redirects.conf
# included inside the www.harrowcreeklocal.org server block
# GC 2026-11-13, first batch for launch. MM has the full list in her tracker.

# --- short links we print on things
rewrite ^/bus       /transportation/bus-routes/ permanent;
rewrite ^/enroll$   /enrollment/ permanent;
rewrite ^/lunch$    /food-services/menus/ permanent;

# --- sections, from the September outline
rewrite ^/athletics                   /departments/athletics/ permanent;
rewrite ^/departments/food/?$         /food-services/ permanent;
rewrite ^/departments/treasurer/?$    /business-office/ permanent;
rewrite ^/departments/transportation/?$  /transportation/ permanent;

# --- GC 2026-11-14: MM says athletics is its own top-level section now
rewrite ^/departments/athletics/?$    /athletics/ permanent;

# --- old CMS pages (most visited, rest to come)
rewrite ^/site/Default\.aspx\?PageID=4$    /about/ permanent;
rewrite ^/site/Default\.aspx\?PageID=9$    /about/contact/ permanent;
rewrite ^/site/Default\.aspx\?PageID=11$   /about/staff-directory/ permanent;
rewrite ^/site/Default\.aspx\?PageID=20$   /board/meetings/ permanent;
rewrite ^/site/Default\.aspx\?PageID=32$   /transportation/bus-routes/ permanent;
rewrite ^/site/Default\.aspx\?PageID=33$   /transportation/delays-closings/ permanent;
rewrite ^/site/Default\.aspx\?PageID=37$   /food-services/menus/ permanent;
rewrite ^/site/Default\.aspx\?PageID=58$   /families/forms/ permanent;
rewrite ^/site/Default\.aspx\?PageID=64$   /calendar/ permanent;
```

## harrowcreek.conf

[Open the file](inputs/harrowcreek.conf) · CONF file, 2 KB

```
# /etc/nginx/sites-available/harrowcreek.conf
# Harrow Creek Local Schools - WordPress on web-03
# built 2026-10-05 GC, live 2026-11-14

server {
    listen 80;
    listen [::]:80;
    server_name harrowcreeklocal.org www.harrowcreeklocal.org;
    return 301 https://www.harrowcreeklocal.org$request_uri;
}

server {
    listen 443 ssl http2;
    listen [::]:443 ssl http2;
    server_name harrowcreeklocal.org;

    ssl_certificate     /etc/letsencrypt/live/harrowcreeklocal.org/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/harrowcreeklocal.org/privkey.pem;

    return 301 https://www.harrowcreeklocal.org$request_uri;
}

server {
    listen 443 ssl http2;
    listen [::]:443 ssl http2;
    server_name www.harrowcreeklocal.org;

    root  /var/www/harrowcreek/public;
    index index.php;

    ssl_certificate     /etc/letsencrypt/live/harrowcreeklocal.org/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/harrowcreeklocal.org/privkey.pem;

    # "timed" is defined in nginx.conf
    access_log /var/log/nginx/harrowcreek-access.log timed;
    error_log  /var/log/nginx/harrowcreek-error.log;

    # old addresses -> new addresses
    include /etc/nginx/snippets/harrowcreek-redirects.conf;

    location / {
        try_files $uri $uri/ /index.php?$args;
    }

    location ~ \.php$ {
        include snippets/fastcgi-php.conf;
        fastcgi_pass unix:/run/php/harrowcreek.sock;
        fastcgi_read_timeout 60s;
    }

    # theme files, fonts, pictures - not logged, too noisy
    location ~* \.(css|js|map|jpg|jpeg|png|gif|webp|svg|ico|woff|woff2)$ {
        expires 30d;
        add_header Cache-Control "public, immutable";
        access_log off;
    }

    # documents
    location ~* \.(pdf|doc|docx|xls|xlsx)$ {
        expires 30d;
        add_header Cache-Control "public, immutable";
    }

    location = /favicon.ico { log_not_found off; access_log off; }
    location = /robots.txt  { try_files $uri /index.php?$args; log_not_found off; access_log off; }

    location ~ /\.(?!well-known) {
        deny all;
    }
}
```

## hc-calendar.php

[Open the file](inputs/hc-calendar.php) · PHP file, 3 KB

```
<?php
/**
 * Plugin Name: HC Calendar
 * Description: Shows the district or building calendar from the iCal export. [hc_calendar cal="12"]
 * Version:     1.1
 * Author:      SWHESC Web Services
 *
 * Used on: Calendar (12), Elementary (14), Middle School (15), High School (16)
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

// iCal export on the district web server. %d is the calendar number.
// 12 = whole district, 14 = elementary, 15 = middle, 16 = high school
define( 'HC_CAL_FEED', 'http://10.40.8.21/calendar/export.ashx?cal=%d' );

add_shortcode( 'hc_calendar', 'hc_calendar_shortcode' );

/**
 * Download one calendar and return its events, soonest first.
 */
function hc_calendar_fetch( $cal ) {
	$url = sprintf( HC_CAL_FEED, $cal );

	// the old server is slow first thing in the morning, give it time
	$response = wp_remote_get( $url, array( 'timeout' => 20 ) );

	if ( is_wp_error( $response ) ) {
		error_log( 'hc-calendar: cal ' . $cal . ' failed: ' . $response->get_error_message() );
		return array();
	}

	// TODO: keep a copy so we don't download it on every page view
	return hc_calendar_parse( wp_remote_retrieve_body( $response ) );
}

/**
 * Turn iCal text into a list of events.
 */
function hc_calendar_parse( $ics ) {
	$ics    = preg_replace( "/\r?\n[ \t]/", '', $ics ); // unfold long lines
	$tz     = new DateTimeZone( 'America/New_York' );
	$events = array();
	$event  = null;

	foreach ( preg_split( "/\r?\n/", $ics ) as $line ) {
		if ( 'BEGIN:VEVENT' === $line ) {
			$event = array( 'title' => '', 'where' => '', 'start' => null, 'all_day' => false );
			continue;
		}
		if ( 'END:VEVENT' === $line ) {
			if ( $event && $event['start'] ) {
				$events[] = $event;
			}
			$event = null;
			continue;
		}
		if ( null === $event || false === strpos( $line, ':' ) ) {
			continue;
		}

		list( $name, $value ) = explode( ':', $line, 2 );
		$name = strtoupper( strtok( $name, ';' ) );

		if ( 'SUMMARY' === $name ) {
			$event['title'] = hc_calendar_text( $value );
		} elseif ( 'LOCATION' === $name ) {
			$event['where'] = hc_calendar_text( $value );
		} elseif ( 'DTSTART' === $name ) {
			$event['all_day'] = ( 8 === strlen( $value ) );
			$start            = new DateTime( $value, $tz );
			$event['start']   = $start->setTimezone( $tz );
		}
	}

	usort( $events, function ( $a, $b ) {
		return $a['start'] <=> $b['start'];
	} );

	return $events;
}

function hc_calendar_text( $value ) {
	return str_replace( array( '\\n', '\\N', '\\,', '\;', '\\\\' ), array( ' ', ' ', ',', ';', '\\' ), trim( $value ) );
}

/**
 * [hc_calendar cal="12" show="25"]
 */
function hc_calendar_shortcode( $atts ) {
	$atts   = shortcode_atts( array( 'cal' => 12, 'show' => 25 ), $atts, 'hc_calendar' );
	$events = hc_calendar_fetch( (int) $atts['cal'] );
	$today  = new DateTime( 'today', new DateTimeZone( 'America/New_York' ) );
	$out    = '<ul class="hc-calendar">';
	$shown  = 0;

	foreach ( $events as $event ) {
		if ( $event['start'] < $today ) {
			continue;
		}
		if ( $shown >= (int) $atts['show'] ) {
			break;
		}
		$when = $event['start']->format( $event['all_day'] ? 'D, M j' : 'D, M j, g:i a' );
		$out .= '<li><span class="hc-when">' . esc_html( $when ) . '</span> ';
		$out .= '<span class="hc-title">' . esc_html( $event['title'] ) . '</span>';
		if ( '' !== $event['where'] ) {
			$out .= ' <span class="hc-where">' . esc_html( $event['where'] ) . '</span>';
		}
		$out .= '</li>';
		$shown++;
	}

	return $out . '</ul>';
}
```

## website-move-tracker.xlsx

[Open the file](inputs/website-move-tracker.xlsx) · Excel workbook, 16 KB

**Sheet: Old pages**

| Old PageID | Old section | Old page title | Last edited | What we did | Now under (new site) | New page title | Notes |
|---|---|---|---|---|---|---|---|
| 1 | District | Home | 2026-11-13 | Moved |   | Home |   |
| 4 | District | About Us | 2024-08-02 | Moved |   | About the District |   |
| 6 | District | Letter from the Superintendent | 2025-08-11 | Moved | About the District | Superintendent's Welcome | Denise rewrote it |
| 7 | District | District Boundaries Map | 2021-03-15 | Moved | About the District | District Map &amp; Boundaries |   |
| 9 | District | Contact Us | 2026-01-06 | Moved | About the District | Contact Us |   |
| 11 | District | Staff Email List | 2026-09-02 | Moved | About the District | Staff Directory |   |
| 12 | District | Job Openings | 2026-10-20 | Moved | About the District | Employment |   |
| 14 | District | Strategic Plan 2022-2027 | 2023-05-09 | Moved | About the District | Strategic Plan |   |
| 15 | District | COVID-19 Information | 2022-02-28 | Dropped |   |   |   |
| 18 | Board | Board of Education | 2026-01-12 | Moved |   | Board of Education |   |
| 19 | Board | Meet the Board | 2026-01-12 | Moved | Board of Education | Board Members |   |
| 20 | Board | Agendas and Minutes | 2026-10-19 | Moved | Board of Education | Meetings &amp; Agendas |   |
| 21 | Board | Policy Manual | 2025-06-30 | Moved | Board of Education | Board Policies |   |
| 25 | Enrollment | Register Your Child | 2026-08-03 | Moved | Enrollment | New Student Registration |   |
| 26 | Enrollment | Kindergarten Roundup | 2026-03-02 | Moved | Enrollment | Kindergarten |   |
| 27 | Enrollment | Open Enrollment | 2026-04-01 | Moved | Enrollment | Open Enrollment |   |
| 28 | Enrollment | Residency Requirements | 2025-07-15 | Combined | Enrollment | New Student Registration | Amy wanted it all on one page |
| 31 | Departments | Transportation | 2026-08-14 | Moved |   | Transportation |   |
| 32 | Departments | Bus Routes | 2026-08-14 | Moved | Transportation | Bus Routes &amp; Stops |   |
| 33 | Departments | School Delays and Closings | 2025-12-01 | Moved | Transportation | Delays &amp; Closings | on the magnet! |
| 36 | Departments | Food Service | 2026-08-10 | Moved |   | Food Services |   |
| 37 | Departments | Breakfast and Lunch Menus | 2026-10-30 | Moved | Food Services | Lunch Menus |   |
| 38 | Departments | Free/Reduced Application | 2026-08-10 | Moved | Food Services | Free &amp; Reduced Meals |   |
| 39 | Departments | Pay for Lunch Online | 2025-08-18 | Moved | Food Services | Meal Accounts &amp; Payments |   |
| 42 | Departments | Treasurer's Office | 2026-05-29 | Moved |   | Business Office | Russell asked for the new name |
| 43 | Departments | Public Records | 2023-10-04 | Moved | Business Office | Public Records Requests |   |
| 44 | Departments | Five Year Forecast | 2026-05-29 | Combined | Business Office | Financial Reports |   |
| 45 | Departments | Levy Facts | 2026-10-26 | Moved | Business Office | Levy Information |   |
| 46 | Departments | 2019 Levy FAQ | 2019-11-06 | Dropped |   |   |   |
| 50 | Departments | Special Services | 2025-09-08 | Moved | Academics | Special Education |   |
| 51 | Departments | Gifted Education | 2025-09-08 | Moved | Academics | Gifted Services | still waiting on a photo |
| 52 | Departments | Testing Information | 2026-03-16 | Moved | Academics | State Testing |   |
| 53 | Departments | ProgressBook Help | 2024-08-19 | Combined | Academics | Grading &amp; Report Cards |   |
| 57 | Parents | Parent Information | 2026-08-03 | Moved |   | Families |   |
| 58 | Parents | Forms | 2026-08-21 | Moved | Families | Forms &amp; Documents |   |
| 59 | Parents | School Nurse | 2026-08-07 | Moved | Families | Health &amp; Immunizations | all 3 bldgs together now |
| 60 | Parents | Student Handbooks | 2026-08-03 | Moved | Families | Student Handbooks |   |
| 61 | Parents | Chromebook Help | 2025-08-26 | Moved | Families | Chromebook &amp; Login Help |   |
| 62 | Parents | Remote Learning Plan | 2021-01-11 | Dropped |   |   |   |
| 64 | Parents | District Calendar | 2026-07-01 | Moved |   | Calendar |   |
| 70 | Athletics | Athletics Home | 2026-11-09 | Moved |   | Athletics |   |
| 71 | Athletics | Team Schedules | 2026-11-09 | Moved | Athletics | Schedules &amp; Scores |   |
| 72 | Athletics | Sports Physicals and Forms | 2026-07-20 | Moved | Athletics | Athletic Forms |   |
| 73 | Athletics | Buy Tickets | 2026-11-11 | Moved | Athletics | Tickets &amp; Passes |   |
| 74 | Athletics | Boosters | 2025-10-02 | Moved | Athletics | Athletic Boosters |   |
| 81 | HCES | Elementary Home | 2026-11-05 | Moved |   | Harrow Creek Elementary |   |
| 82 | HCES | Contact / Office Hours | 2026-08-12 | Moved | Harrow Creek Elementary | Contact &amp; Hours |   |
| 83 | HCES | Our Teachers | 2026-08-12 | Moved | Harrow Creek Elementary | Teachers &amp; Staff |   |
| 84 | HCES | PTO | 2026-09-30 | Moved | Harrow Creek Elementary | PTO |   |
| 87 | HCMS | Middle School Home | 2026-11-02 | Moved |   | Harrow Creek Middle School |   |
| 88 | HCMS | Contact / Office Hours | 2026-08-12 | Moved | Harrow Creek Middle School | Contact &amp; Hours |   |
| 89 | HCMS | Our Teachers | 2026-08-12 | Moved | Harrow Creek Middle School | Teachers &amp; Staff |   |
| 90 | HCMS | Clubs | 2025-09-17 | Moved | Harrow Creek Middle School | Clubs &amp; Activities |   |
| 94 | HCHS | High School Home | 2026-11-06 | Moved |   | Harrow Creek High School |   |
| 95 | HCHS | Contact / Office Hours | 2026-08-12 | Moved | Harrow Creek High School | Contact &amp; Hours |   |
| 96 | HCHS | Our Teachers | 2026-08-12 | Moved | Harrow Creek High School | Teachers &amp; Staff |   |
| 97 | HCHS | Guidance Office | 2026-09-22 | Combined | Harrow Creek High School | Counseling &amp; College Planning |   |
| 98 | HCHS | College Visits | 2025-10-15 | Combined | Harrow Creek High School | Counseling &amp; College Planning |   |
| 99 | HCHS | Order a Transcript | 2025-01-21 | Moved | Harrow Creek High School | Transcripts |   |

… (2 more rows in the original file)

**Sheet: Old documents**

| Old file | What it is | What we did | New title | Now under (pages only) | Notes |
|---|---|---|---|---|---|
| /Downloads/ParentHandbook2627.pdf | Parent handbook | Moved | Student-Parent Handbook 2026-27 |   | linked in the August mailer |
| /Downloads/ParentHandbook2526.pdf | Parent handbook, last year | Dropped |   |   |   |
| /Downloads/HCES Handbook Supplement.pdf | Elementary supplement | Moved | Elementary Handbook Supplement |   |   |
| /Downloads/DistrictCalendar2026-27.pdf | One-page calendar | Moved | Calendar 2026-27 (board approved) |   |   |
| /Downloads/Menus/ElemLunch.pdf | Elementary menu | Moved | Elementary lunch menu |   | Floyd swaps the file each month |
| /Downloads/Menus/SecLunch.pdf | MS/HS menu | Moved | Middle and high lunch menu |   | Floyd swaps the file each month |
| /Downloads/Transportation/Bus Change Form.pdf | Bus change form | Moved | Bus change request |   |   |
| /Downloads/Nurse/MedicationForm.pdf | Medication form | Moved | Medication authorization |   |   |
| /Downloads/Nurse/EMA\_form.pdf | EMA form | Moved | Emergency medical authorization |   |   |
| /Downloads/Nurse/Immunization Requirements 2026.pdf | Shots | Moved | Immunization requirements |   |   |
| /Downloads/Enrollment/ResidencyAffidavit.pdf | Residency affidavit | Moved | Residency affidavit |   |   |
| /Downloads/Enrollment/OpenEnrollApp2627.pdf | Open enrollment app | Moved | Open enrollment application 2026-27 |   |   |
| /Downloads/Enrollment/Registration Checklist.pdf | Registration checklist | Now a page | New Student Registration | Enrollment | page, not a PDF |
| /Downloads/Treasurer/PublicRecordsPolicy.pdf | Public records policy | Moved | Public records policy |   |   |
| /Downloads/Treasurer/FiveYearForecast\_May2026.pdf | Forecast, May | Moved | Five-year forecast |   | new one is the Nov version, fine to send people there |
| /Downloads/Treasurer/Levy\_Flyer\_2019.pdf | Levy flyer | Dropped |   |   |   |
| /Downloads/Facilities/FacilityUse.pdf | Building rental | Moved | Facility use agreement |   |   |
| /Downloads/Athletics/AthleticHandbook.pdf | Athletic handbook | Moved | Athletic handbook |   |   |
| /Downloads/Athletics/PayToPlay.pdf | Pay to play fees | Moved | Pay to participate fee schedule |   |   |
| /Downloads/Athletics/FallSports2025.pdf | Fall 2025 schedules | Dropped |   |   |   |
| /Downloads/Tech/AUP.pdf | Acceptable use | Moved | Technology acceptable use agreement |   |   |
| /Downloads/HR/Volunteer Background Check.pdf | Volunteer fingerprinting | Moved | Volunteer background check instructions |   |   |
| /Downloads/HCHS/BellSchedule.pdf | Bell schedule | Now a page | Bell Schedule | Harrow Creek High School | page, not a PDF |
| /Downloads/HCHS/TranscriptRequest.pdf | Transcript request | Moved | Transcript request |   |   |
| /Downloads/HCHS/CourseCatalog2627.pdf | Course catalog | Moved | Course catalog 2026-27 |   |   |
| /Downloads/HCHS/HCHS Map.pdf | Building map | Moved | High school map |   |   |

**Sheet: Printed short links**

| Short link | Where it is printed | Should open | Under |
|---|---|---|---|
| /delays | Fridge magnet QR code, mailed to every family Oct 2026 | Delays &amp; Closings | Transportation |
| /bus | Back of the bus pass; August mailer | Bus Routes &amp; Stops | Transportation |
| /enroll | Yard signs, kindergarten postcard | Enrollment |   |
| /lunch | Cafeteria posters | Lunch Menus | Food Services |
| /forms | August mailer, building office counters | Forms &amp; Documents | Families |
| /sports | Stadium banner, game programs | Athletics |   |
| /levy | Levy postcard (Nov. 3) | Levy Information | Business Office |
| /records | Business office letterhead | Public Records Requests | Business Office |

**Sheet: New site export 11-18**

| ID | Type | Title | Parent | Link | Status | Modified |
|---|---|---|---|---|---|---|
| 8 | page | Home |   | https://www.harrowcreeklocal.org/ | publish | 2026-11-17 |
| 22 | page | About the District |   | https://www.harrowcreeklocal.org/about/ | publish | 2026-11-10 |
| 24 | page | Superintendent's Welcome | About the District | https://www.harrowcreeklocal.org/about/superintendent/ | publish | 2026-11-10 |
| 26 | page | Strategic Plan | About the District | https://www.harrowcreeklocal.org/about/strategic-plan/ | publish | 2026-10-28 |
| 28 | page | District Map &amp; Boundaries | About the District | https://www.harrowcreeklocal.org/about/district-map/ | publish | 2026-10-28 |
| 30 | page | Contact Us | About the District | https://www.harrowcreeklocal.org/about/contact/ | publish | 2026-11-13 |
| 32 | page | Staff Directory | About the District | https://www.harrowcreeklocal.org/about/staff-directory/ | publish | 2026-11-13 |
| 34 | page | Employment | About the District | https://www.harrowcreeklocal.org/about/employment/ | publish | 2026-11-09 |
| 36 | page | News |   | https://www.harrowcreeklocal.org/news/ | publish | 2026-11-17 |
| 41 | page | Board of Education |   | https://www.harrowcreeklocal.org/board/ | publish | 2026-11-06 |
| 43 | page | Board Members | Board of Education | https://www.harrowcreeklocal.org/board/members/ | publish | 2026-11-06 |
| 45 | page | Meetings &amp; Agendas | Board of Education | https://www.harrowcreeklocal.org/board/meetings/ | publish | 2026-11-16 |
| 47 | page | Board Policies | Board of Education | https://www.harrowcreeklocal.org/board/policies/ | publish | 2026-11-06 |
| 52 | page | Enrollment |   | https://www.harrowcreeklocal.org/enrollment/ | publish | 2026-11-12 |
| 54 | page | New Student Registration | Enrollment | https://www.harrowcreeklocal.org/enrollment/registration/ | publish | 2026-11-12 |
| 56 | page | Residency Upload | Enrollment | https://www.harrowcreeklocal.org/enrollment/residency-upload/ | publish | 2026-11-13 |
| 58 | page | Open Enrollment | Enrollment | https://www.harrowcreeklocal.org/enrollment/open-enrollment/ | publish | 2026-11-12 |
| 60 | page | Kindergarten | Enrollment | https://www.harrowcreeklocal.org/enrollment/kindergarten/ | publish | 2026-11-12 |
| 66 | page | Transportation |   | https://www.harrowcreeklocal.org/transportation/ | publish | 2026-11-11 |
| 68 | page | Bus Routes &amp; Stops | Transportation | https://www.harrowcreeklocal.org/transportation/bus-routes/ | publish | 2026-11-16 |
| 70 | page | Delays &amp; Closings | Transportation | https://www.harrowcreeklocal.org/transportation/delays-closings/ | publish | 2026-11-13 |
| 75 | page | Food Services |   | https://www.harrowcreeklocal.org/food-services/ | publish | 2026-11-11 |
| 77 | page | Lunch Menus | Food Services | https://www.harrowcreeklocal.org/food-services/menus/ | publish | 2026-11-13 |
| 79 | page | Free &amp; Reduced Meals | Food Services | https://www.harrowcreeklocal.org/food-services/free-reduced/ | publish | 2026-11-11 |
| 81 | page | Meal Accounts &amp; Payments | Food Services | https://www.harrowcreeklocal.org/food-services/meal-accounts/ | publish | 2026-11-11 |
| 86 | page | Business Office |   | https://www.harrowcreeklocal.org/business-office/ | publish | 2026-11-13 |
| 88 | page | Public Records Requests | Business Office | https://www.harrowcreeklocal.org/business-office/public-records/ | publish | 2026-11-13 |
| 90 | page | Financial Reports | Business Office | https://www.harrowcreeklocal.org/business-office/financial-reports/ | publish | 2026-11-13 |
| 92 | page | Levy Information | Business Office | https://www.harrowcreeklocal.org/business-office/levy/ | publish | 2026-11-05 |
| 97 | page | Athletics |   | https://www.harrowcreeklocal.org/athletics/ | publish | 2026-11-14 |
| 99 | page | Schedules &amp; Scores | Athletics | https://www.harrowcreeklocal.org/athletics/schedules/ | publish | 2026-11-14 |
| 101 | page | Athletic Forms | Athletics | https://www.harrowcreeklocal.org/athletics/forms/ | publish | 2026-11-12 |
| 103 | page | Tickets &amp; Passes | Athletics | https://www.harrowcreeklocal.org/athletics/tickets/ | publish | 2026-11-14 |
| 105 | page | Athletic Boosters | Athletics | https://www.harrowcreeklocal.org/athletics/boosters/ | publish | 2026-11-12 |
| 110 | page | Academics |   | https://www.harrowcreeklocal.org/academics/ | publish | 2026-11-04 |
| 112 | page | Special Education | Academics | https://www.harrowcreeklocal.org/academics/special-education/ | publish | 2026-11-04 |
| 114 | page | Gifted Services | Academics | https://www.harrowcreeklocal.org/academics/gifted/ | draft | 2026-11-04 |
| 116 | page | State Testing | Academics | https://www.harrowcreeklocal.org/academics/state-testing/ | publish | 2026-11-04 |
| 118 | page | Grading &amp; Report Cards | Academics | https://www.harrowcreeklocal.org/academics/report-cards/ | publish | 2026-11-04 |
| 123 | page | Families |   | https://www.harrowcreeklocal.org/families/ | publish | 2026-11-12 |
| 125 | page | Forms &amp; Documents | Families | https://www.harrowcreeklocal.org/families/forms/ | publish | 2026-11-13 |
| 127 | page | Health &amp; Immunizations | Families | https://www.harrowcreeklocal.org/families/health/ | publish | 2026-11-12 |
| 129 | page | Student Handbooks | Families | https://www.harrowcreeklocal.org/families/handbooks/ | publish | 2026-11-12 |
| 131 | page | Chromebook &amp; Login Help | Families | https://www.harrowcreeklocal.org/families/technology/ | publish | 2026-11-12 |
| 136 | page | Calendar |   | https://www.harrowcreeklocal.org/calendar/ | publish | 2026-11-13 |
| 141 | page | Harrow Creek Elementary |   | https://www.harrowcreeklocal.org/elementary/ | publish | 2026-11-13 |
| 143 | page | Contact &amp; Hours | Harrow Creek Elementary | https://www.harrowcreeklocal.org/elementary/contact/ | publish | 2026-11-13 |
| 145 | page | Teachers &amp; Staff | Harrow Creek Elementary | https://www.harrowcreeklocal.org/elementary/staff/ | publish | 2026-11-13 |
| 147 | page | PTO | Harrow Creek Elementary | https://www.harrowcreeklocal.org/elementary/pto/ | publish | 2026-11-13 |
| 151 | page | Harrow Creek Middle School |   | https://www.harrowcreeklocal.org/middle/ | publish | 2026-11-13 |
| 153 | page | Contact &amp; Hours | Harrow Creek Middle School | https://www.harrowcreeklocal.org/middle/contact/ | publish | 2026-11-13 |
| 155 | page | Teachers &amp; Staff | Harrow Creek Middle School | https://www.harrowcreeklocal.org/middle/staff/ | publish | 2026-11-13 |
| 157 | page | Clubs &amp; Activities | Harrow Creek Middle School | https://www.harrowcreeklocal.org/middle/clubs/ | publish | 2026-11-13 |
| 161 | page | Harrow Creek High School |   | https://www.harrowcreeklocal.org/high-school/ | publish | 2026-11-13 |
| 163 | page | Contact &amp; Hours | Harrow Creek High School | https://www.harrowcreeklocal.org/high-school/contact/ | publish | 2026-11-13 |
| 165 | page | Teachers &amp; Staff | Harrow Creek High School | https://www.harrowcreeklocal.org/high-school/staff/ | publish | 2026-11-13 |
| 167 | page | Bell Schedule | Harrow Creek High School | https://www.harrowcreeklocal.org/high-school/bell-schedule/ | publish | 2026-11-13 |
| 169 | page | Counseling &amp; College Planning | Harrow Creek High School | https://www.harrowcreeklocal.org/high-school/counseling/ | publish | 2026-11-13 |
| 171 | page | Transcripts | Harrow Creek High School | https://www.harrowcreeklocal.org/high-school/transcripts/ | publish | 2026-11-13 |

… (24 more rows in the original file)
