# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TSH-48213\_evidence.pdf

[Open the file](output/TSH-48213_evidence.pdf) · PDF, 198 KB

```
--- page 1 of 3 ---
TSH-48213 evidence  |  balsamgap, web12  |  Balsam Gap Maps
Page 1 of 3
Our Plus account is running on Basic plan limits on web12
Evidence for TSH-48213. Account balsamgap, balsamgapmaps.com, Plus plan. Moved from web07 to web12 on July 8, 2026.
Prepared by Jordan Hall, Balsam Gap Maps, July 22, 2026. Data runs through July 21, 23:59 UTC. Times are UTC; ET is UTC minus 4 hours.
Since the move, web12 has enforced the Basic value for every PHP and cache setting we can see. With 4 workers instead of
12, and each PHP request taking 4.6 times as long, normal newsletter and alert traffic fills the queue and visitors get 503s. The
128 MB memory limit also stops every 24x36 custom map we know of. The fix is to apply the Plus profile on web12 and get
Redis running. Pro is not needed.
1. The limits on web12 match Basic, not Plus
Setting
web07, Jun 24
web12, Jul 20
Plus (MW-04)
Basic (MW-04)
Where you can check it
PHP workers
More than 4; peaked
at 8
4
12
4
PHP log: "reached
pm.max_children setting (4)"
PHP memory limit
256 MB
128 MB
256 MB
128 MB
PHP log: "134217728 bytes
exhausted"
Max execution
time
120 s
60 s
120 s
60 s
PHP pool config or phpinfo
Max upload size
128 MB
32 MB
128 MB
32 MB
PHP pool config or phpinfo
OPcache memory
128 MB
64 MB
128 MB
64 MB
PHP config or phpinfo
Redis object cache
Connected, 128 MB,
94.1% hits
Connection
refused
Included, 128
MB
Not included
redis-cli ping for this account
Sources: WordPress Site Health saves of June 24 and July 20, except PHP workers, which come from your panel stats and PHP log. The log
has 1,467 worker-limit warnings from July 8, 10:37 on and none on web07, and it still showed 4 workers and 128 MB on the evening of July
21. Redis status comes from the two saves only. Our wp-config.php still asks for 256 MB, but MW-04 says values set there are ignored, so
we cannot correct this ourselves. That the Plus profile was missed in the move is our inference; comparing the two profiles will confirm it.
2. Both changes start with the move
Source: your hourly panel stats. Average PHP time is weighted by request. It was at least 2.47 s in every hour on web12, even the quietest,
so load is not what slows it. The likely causes are the missing Redis cache and the smaller OPcache. We cannot separate the two from here.

--- page 2 of 3 ---
TSH-48213 evidence  |  balsamgap, web12  |  Balsam Gap Maps
Page 2 of 3
3. The same kind of traffic ran without errors on web07
These are the hours with a newsletter or a shared closure alert. The panel counts 503s as PHP requests.
Hour (UTC)
Event
Server
All requests
PHP requests
Avg PHP time
Peak workers
503s
Jul 2, 10:00
Newsletter
web07
24,432
4,292
0.57 s
8
0
Jul 4, 13:00
Closure alert
web07
21,408
3,494
0.58 s
7
0
Jul 7, 21:00
Closure alert
web07
11,610
1,973
0.58 s
6
0
Jul 9, 10:00
Newsletter
web12
24,122
3,723
2.70 s
4
832
Jul 11, 12:00
Closure alert
web12
20,292
2,944
2.71 s
4
354
Jul 14, 22:00
Closure alert
web12
15,507
2,336
2.63 s
4
235
Jul 16, 10:00
Newsletter
web12
25,389
3,737
2.66 s
4
841
Jul 18, 12:00
Closure alert
web12
15,719
2,862
2.70 s
4
318
Jul 19, 14:00
Alert lifted
web12
12,385
1,908
2.62 s
4
66
Jul 21, 20:00
Closure alert
web12
7,737
1,356
2.69 s
4
81
• July 2 was the busiest PHP hour of the month. web07 used 8 workers and returned no 503s. That is above web12's limit
of 4 and well inside Plus's 12.
• Every 503 hour had fewer PHP requests than July 2. July 16 had 4% more requests in total, but 13% fewer that needed
PHP.
• The July 21 hour was ordinary. web07 served 19 busier PHP hours from July 1 to 7 with no 503s.
• The share of requests needing PHP did not change: 16.2% on both servers. Our page cache is doing the same work as
before.
• All 2,727 of the 503s waited 20 seconds and never reached PHP (rt=20.00, php=-). They are the queue timeout MW-04
section 1 describes.
4. 503 periods and the July credit
#
Start (UTC)
End (UTC)
Minutes
503s in log
Start (ET)
What we had just sent or posted
1
Jul 9, 10:33
11:00
27
832
Thu 6:33 AM
Newsletter, 6:30 AM
2
Jul 11, 12:22
12:31
9
354
Sat 8:22 AM
Alert: Looking Glass road, 8:20 AM
3
Jul 14, 22:17
22:23
6
235
Tue 6:17 PM
Alert: Davidson River, 6:15 PM
4
Jul 16, 10:32
10:50
18
841
Thu 6:32 AM
Newsletter, 6:30 AM
5
Jul 18, 12:42
12:54
12
318
Sat 8:42 AM
Alert: Shining Rock, 8:40 AM
6
Jul 19, 14:08
14:13
5
66
Sun 10:08 AM
Alert lifted: Shining Rock, 10:05 AM
7
Jul 21, 20:51
20:56
5
81
Tue 4:51 PM
Alert: NC 215 rockslide, 4:50 PM
Total
82
2,727
Credit requested: $19.75. 82 minutes contains 5 full 15-minute blocks. 5 x 5% x $79 = $19.75. July's 99.9% allowance is 44.6
minutes (0.1% of 44,640), so the month is already below the commitment. This covers July 1 to 21 and may be updated.
How it was measured. Start and end times come from our outside monitor, which checks /trail-status/ every minute and
counts no answer in 15 seconds as down. It can therefore run longer than the 503 entries, because slow answers count too. In
periods 6 and 7, the logged 503s span just under 4 of the 5 minutes.
Left out of the claim: July 8, 06:12-07:31 (79 minutes, inside your announced maintenance window), and four periods under 5
minutes: July 5, 17:26 (2); July 8, 11:21 (1); July 15, 20:57 (1); July 16, 10:53 (3).

--- page 3 of 3 ---
TSH-48213 evidence  |  balsamgap, web12  |  Balsam Gap Maps
Page 3 of 3
5. The 24x36 custom map fails on the memory limit
• A 24x36 render peaked at 171 MB in our May 6 tests. That fits in Plus's 256 MB but not in 128 MB. The 11x17 (64 MB)
and 18x24 (97 MB) sheets fit in both, and both still work.
• All 68 of the 500 errors since the move are 24x36 renders. Each one has a "134217728 bytes exhausted" entry in the PHP
log at the same second. Three of them are our own tests on July 13.
• The plugin has been at version 1.4.0 since May 6. June had 31 orders for 24x36 and no failed renders reported. The log
shows no memory errors on web07 in July.
6. Failing requests to trace
Time (UTC)
URL
Status
Request ID (rid)
Jul 9, 10:33:05
/checkout/
503
43de12e11666dd93
Jul 11, 12:22:45
/trail-status/
503
1fd4a106ff41abb6
Jul 14, 22:17:35
/
503
d8708d14f0ca76f7
Jul 16, 10:32:36
/trail-status/
503
39c9be7d81f8d251
Jul 18, 12:43:25
/checkout/
503
324d4ab5cf769b61
Jul 19, 14:08:14
/trail-status/?region=pisgah
503
51652919ebaba0d7
Jul 21, 20:52:08
/trail-status/
503
cfaadcf7bd511b0c
Jul 8, 11:58:56
/custom-map/render/?sheet=24x36&order=20423
500
bc4c38c8257677ec
Jul 13, 13:11:22
/custom-map/render/?sheet=24x36&order=test
500
2b98ad32a39871cc
Jul 21, 20:59:26
/custom-map/render/?sheet=24x36&order=20750
500
786a34762a4cf15c
One 503 from each of the seven periods, then three 24x36 failures. All are on web12.
7. What changed, what we tried, and what is ours
• Changed in the 30 days before: on June 24 we updated Redis Object Cache to 2.7.0 and WP Mail Relay to 4.7.1. Site
Health saved after that shows Redis connected. There were no code changes after it. Core, theme and all 11 plugin
versions are identical on June 24 and July 20.
• Tried: you restarted PHP on July 9. We turned off the weather widget and related products carousel from July 10 to 13.
The site failed again on July 11, and average PHP time stayed at 2.70 s with them off.
• Ours, not the cause: trail status has been kept out of the page cache since 2024 so closures show at once. It accounts for
1,264 of the 503s, and WooCommerce cart refreshes for another 645. Both need a worker each time. We can reduce that
load, but this setup did not change with the move.
• Ours, harmless: the PHP log has two repeating theme notices (trail-row.php line 57, functions.php line 418). They appear
before and after the move. We will fix them.
• Not part of this: three 502s on web07 on July 6 at 04:01, during the nightly PHP reload.
8. The change we need by 5:00 PM ET, July 22 (21:00 UTC)
1. Apply the Plus profile to balsamgap on web12 and restart PHP: 12 workers, 256 MB memory, 120 s, 128 MB uploads, 128
MB OPcache.
2. Start Redis (128 MB) for the account and check that it accepts connections. Send us the host, port or socket if it differs
from web07.
3. Reply with the live values. We will then save a new Site Health export and run a 24x36 test render.
4. Keep the web07 copy past July 31 until this is confirmed. Its PHP pool config is the quickest comparison.
Checks against the log exports (expected count on the right)
grep -c 'pm.max_children setting (4)' php_pool_and_error_2026-07.log
1467
grep -c 'size of 134217728 bytes exhausted' php_pool_and_error_2026-07.log
68
grep -c '" 503 .* web12 .* php=- ' access_5xx_2026-07-01_to_07-21.log
2727
grep -c 'sheet=24x36.*" 500 ' access_5xx_2026-07-01_to_07-21.log
68
grep -c '" 50[03] .* web07 ' access_5xx_2026-07-01_to_07-21.log
0
```

## TSH-48213\_ticket\_reply.txt

[Open the file](output/TSH-48213_ticket_reply.txt) · text, 4 KB

```
Lucas, please send this ticket to Tier 2 (Systems) and raise it to Sev 2 today. The site is failing repeatedly and a paid function does not work. The fix is a server configuration change Tier 1 cannot make. The details MW-04 section 2 asks for are below, and the attached PDF has the evidence.

ACCOUNT: balsamgap, balsamgapmaps.com, web12, Plus plan.

WHAT IS WRONG
We pay for Plus, but since the July 8 move web12 has been running our account on Basic limits:
- PHP workers: 4 (Plus is 12). Your PHP log says "reached pm.max_children setting (4)" 1,467 times since July 8, never before.
- PHP memory: 128 MB (Plus is 256).
- Max execution time: 60 s (Plus is 120).
- Max upload: 32 MB (Plus is 128).
- OPcache: 64 MB (Plus is 128).
- Redis: connection refused (Plus includes it; it was connected on web07).
It looks as if the Plus profile was not applied on web12.

You are right that we hit the PHP limit each time. But the limit is 4, not our plan's 12, and average PHP time went from 0.58 s on web07 to 2.70 s on web12. It is not extra traffic: on July 2 web07 served our busiest PHP hour of the month (4,292 PHP requests) with 8 workers and no 503s. Every 503 hour on web12 had fewer PHP requests. We do not need Pro.

WHEN (UTC)
Began July 8, when web12 went live at 07:29. First limit warning 10:37, first 24x36 failure 11:58:56. 503 periods, from our 1-minute outside monitor:
1. Jul 9 10:33-11:00, 27 min
2. Jul 11 12:22-12:31, 9 min
3. Jul 14 22:17-22:23, 6 min
4. Jul 16 10:32-10:50, 18 min
5. Jul 18 12:42-12:54, 12 min
6. Jul 19 14:08-14:13, 5 min
7. Jul 21 20:51-20:56, 5 min

FAILING REQUESTS (UTC, URL, status, rid)
Jul 9 10:33:05 /checkout/ 503 43de12e11666dd93
Jul 11 12:22:45 /trail-status/ 503 1fd4a106ff41abb6
Jul 14 22:17:35 / 503 d8708d14f0ca76f7
Jul 16 10:32:36 /trail-status/ 503 39c9be7d81f8d251
Jul 21 20:52:08 /trail-status/ 503 cfaadcf7bd511b0c
Jul 8 11:58:56 /custom-map/render/?sheet=24x36&order=20423 500 bc4c38c8257677ec
Jul 21 20:59:26 /custom-map/render/?sheet=24x36&order=20750 500 786a34762a4cf15c

24x36 CUSTOM MAPS
This is the same fault, not a plugin bug. A 24x36 render needs 171 MB. It fits in Plus's 256 MB and fails at 128 MB. All 68 failures since the move log "Allowed memory size of 134217728 bytes exhausted". The plugin has not changed since May 6, and we sold 31 of these maps in June with no failed renders reported.

CHANGED IN THE 30 DAYS BEFORE
June 24: updated Redis Object Cache to 2.7.0 and WP Mail Relay to 4.7.1. Redis was connected after that. No code changes since.

ALREADY TRIED
Your PHP restart on July 9. Two plugins off July 10-13: the site failed again July 11 and PHP time did not change. Both are back on.

ON OUR SIDE
Trail status is kept out of the page cache on purpose, so newsletter and alert clicks use PHP workers. That was also true on web07. We can reduce that load, but it did not cause this. Two minor PHP notices in our theme predate the move; we will fix them.

PLEASE DO THIS BY 5:00 PM ET TODAY, WED JULY 22 (21:00 UTC)
1. Apply the Plus profile to balsamgap on web12 and restart PHP. MW-04 says this takes a few seconds and needs no downtime window.
2. Get Redis (128 MB) running and reachable for our account. If its host, port or socket differs from web07, send it and we will update our config.
3. Reply with the live values for all six settings above.
4. Keep our web07 copy past July 31 until this is confirmed fixed.
Our next newsletter goes to about 18,500 people Thursday at 6:30 AM ET (10:30 UTC). The last two took the site down within minutes. If you cannot make 5:00 PM, tell us by then who has it and when it will be done.

JULY CREDIT (MW-04 section 3)
Please credit $19.75 for July so far. The seven periods total 82 minutes = 5 full 15-minute blocks x 5% x $79. That already puts July below 99.9%. We left out your July 8 maintenance and anything under 5 minutes. We will update the request if there is more downtime.

Jordan Hall
Balsam Gap Maps
```
