# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## aide\_daily\_2026-05-04\_2026-05-10.txt

[Open the file](inputs/aide_daily_2026-05-04_2026-05-10.txt) · text, 9 KB

```
Start timestamp: 2026-05-04 04:00:02 -0500 (AIDE 0.18.3)
AIDE found NO differences between database and filesystem. Looks okay!!

Number of entries:	61877

End timestamp: 2026-05-04 04:01:39 -0500 (run time: 1m 37s)
Database refreshed: /var/lib/aide/aide.db
========================================================================

Start timestamp: 2026-05-05 04:00:01 -0500 (AIDE 0.18.3)
AIDE found NO differences between database and filesystem. Looks okay!!

Number of entries:	61877

End timestamp: 2026-05-05 04:01:49 -0500 (run time: 1m 48s)
Database refreshed: /var/lib/aide/aide.db
========================================================================

Start timestamp: 2026-05-06 04:00:02 -0500 (AIDE 0.18.3)
AIDE found differences between database and filesystem!!

Summary:
  Total number of entries:	61883
  Added entries:		6
  Removed entries:		0
  Changed entries:		6

---------------------------------------------------
Added entries:
---------------------------------------------------

f++++++++++++++++: /srv/www/bid/static/img/soft-close.svg
f++++++++++++++++: /srv/www/bid/migrations/0041_soft_close.py
f++++++++++++++++: /etc/letsencrypt/archive/bid.pondriverauction.com/cert9.pem
f++++++++++++++++: /etc/letsencrypt/archive/bid.pondriverauction.com/chain9.pem
f++++++++++++++++: /etc/letsencrypt/archive/bid.pondriverauction.com/fullchain9.pem
f++++++++++++++++: /etc/letsencrypt/archive/bid.pondriverauction.com/privkey9.pem

---------------------------------------------------
Changed entries:
---------------------------------------------------

f >.... mc..H.. .  : /srv/www/bid/app/closing.py
f >.... mc..H.. .  : /srv/www/bid/app/lots.py
f >.... mc..H.. .  : /srv/www/bid/static/js/bid.min.js
f >.... mc..H.. .  : /srv/www/bid/templates/lot_detail.html
f =.... mc..H.. .  : /srv/www/bid/VERSION
f =.... mc..H.. .  : /etc/letsencrypt/renewal/bid.pondriverauction.com.conf

---------------------------------------------------
Detailed information about changes:
---------------------------------------------------

File: /srv/www/bid/app/closing.py
 Size      : 18344                            | 19102
 Mtime     : 2026-04-14 20:07:33 -0500        | 2026-05-05 21:15:41 -0500
 Ctime     : 2026-04-14 20:07:33 -0500        | 2026-05-05 21:15:41 -0500
 SHA256    : iBlL8llU968B+9h5zH8GIb6aOhj7WNvS | uI/w0FZvByLFJSShOuQZlXhxCuuE95Oi
             4Zzwp/bvQc4=                     | VK0qzt1Nn4g=

File: /srv/www/bid/app/lots.py
 Size      : 27610                            | 27744
 Mtime     : 2026-04-14 20:07:33 -0500        | 2026-05-05 21:15:41 -0500
 Ctime     : 2026-04-14 20:07:33 -0500        | 2026-05-05 21:15:41 -0500
 SHA256    : pWlPCozKvJvmc5900XaECYRbWyHD2P/j | 4uFlxz6uWxmyWAf2jbWmoIlVb6gs55sJ
             I/QqB3D6ghA=                     | abkAr7yk3Y8=

File: /srv/www/bid/static/js/bid.min.js
 Size      : 88213                            | 88907
 Mtime     : 2026-04-14 20:07:33 -0500        | 2026-05-05 21:15:42 -0500
 Ctime     : 2026-04-14 20:07:33 -0500        | 2026-05-05 21:15:42 -0500
 SHA256    : mKkNdG8WqAxjBqicHnjaR3SlCZJU7abZ | EOTNHGVW9Ve1Q4vmPqwSynmsqqj96q02
             7l4VzXFwj+s=                     | hR7e8IIJIvY=

File: /srv/www/bid/templates/lot_detail.html
 Size      : 9120                             | 9388
 Mtime     : 2026-04-14 20:07:33 -0500        | 2026-05-05 21:15:42 -0500
 Ctime     : 2026-04-14 20:07:33 -0500        | 2026-05-05 21:15:42 -0500
 SHA256    : HjPLTyiXUaHBTnqzZPM0ZX8ytUy2Zkkf | atrzopr1h9o07Vwj98ZuWNtmqOyUVY5/
             tTQS1RWW5tg=                     | 3ChWH5S6dvo=

File: /srv/www/bid/VERSION
 Mtime     : 2026-04-14 20:07:33 -0500        | 2026-05-05 21:15:43 -0500
 Ctime     : 2026-04-14 20:07:33 -0500        | 2026-05-05 21:15:43 -0500
 SHA256    : qPIG3G8eGCJLWt2mG9OIBYsd3yEVyJeA | aLL3Zh8lfGE7sYVUzh1BbQchtFTSPyC1
             H56F1SJTvJY=                     | GE2PglZix38=

File: /etc/letsencrypt/renewal/bid.pondriverauction.com.conf
 Mtime     : 2026-03-07 03:12:20 -0600        | 2026-05-06 03:12:24 -0500
 Ctime     : 2026-03-07 03:12:20 -0600        | 2026-05-06 03:12:24 -0500
 SHA256    : P/7KzkvaXq1AklP5O6zM4vzrCudMGleu | sVD6C3J3EWLL/ZC/EmZwil+Ok/jOTGMl
             saDtonN51F0=                     | PsV8ifbCGFU=


End timestamp: 2026-05-06 04:01:31 -0500 (run time: 1m 29s)
Database refreshed: /var/lib/aide/aide.db
========================================================================

Start timestamp: 2026-05-07 04:00:03 -0500 (AIDE 0.18.3)
AIDE found NO differences between database and filesystem. Looks okay!!

Number of entries:	61883

End timestamp: 2026-05-07 04:01:42 -0500 (run time: 1m 39s)
Database refreshed: /var/lib/aide/aide.db
========================================================================

Start timestamp: 2026-05-08 04:00:02 -0500 (AIDE 0.18.3)
AIDE found differences between database and filesystem!!

Summary:
  Total number of entries:	61884
  Added entries:		1
  Removed entries:		0
  Changed entries:		3

---------------------------------------------------
Added entries:
---------------------------------------------------

f++++++++++++++++: /etc/nginx/modsecurity.conf.dpkg-old

---------------------------------------------------
Changed entries:
---------------------------------------------------

f <.... mc..H.. .  : /etc/nginx/modsecurity.conf
f >.... mc..H.. .  : /usr/lib/nginx/modules/ngx_http_modsecurity_module.so
f >.... mc..H.. .  : /usr/share/doc/libnginx-mod-http-modsecurity/changelog.Debian.gz

---------------------------------------------------
Detailed information about changes:
---------------------------------------------------

File: /etc/nginx/modsecurity.conf
 Size      : 10388                            | 8806
 Mtime     : 2026-02-11 10:22:47 -0600        | 2026-04-30 09:14:02 -0500
 Ctime     : 2026-02-11 10:22:47 -0600        | 2026-05-08 02:31:09 -0500
 SHA256    : yPL7yH4iyQD7XGIY4Jm3G8NFQEPiMqtR | vJ31wYo4XJEwj2g73GA5A40dlnED6jfm
             QX56OU1Fucw=                     | n+ibfBeKVj0=

File: /usr/lib/nginx/modules/ngx_http_modsecurity_module.so
 Size      : 68216                            | 68280
 Mtime     : 2025-11-18 13:40:15 -0600        | 2026-04-30 09:14:02 -0500
 Ctime     : 2025-12-03 02:31:12 -0600        | 2026-05-08 02:31:09 -0500
 SHA256    : vjEDnxPW+fPVEjYvz7U9BHMPhMvkdCB8 | aU4xdaLpODoqjUmey+ZI4sKg/SBiu5e8
             BUP/1noVCFc=                     | QJPPNmEVWQo=

File: /usr/share/doc/libnginx-mod-http-modsecurity/changelog.Debian.gz
 Size      : 1290                             | 1377
 Mtime     : 2025-11-18 13:40:15 -0600        | 2026-04-30 09:14:02 -0500
 Ctime     : 2025-12-03 02:31:12 -0600        | 2026-05-08 02:31:09 -0500
 SHA256    : sVaRUBkftfIQspXH/M8kXo0mJIplX/fM | NcTdAA1SPAeSfxR7wmKQEDdCRVLDvD1D
             NoSg8fHACCs=                     | Vu+OsGwZgGQ=


End timestamp: 2026-05-08 04:01:18 -0500 (run time: 1m 16s)
Database refreshed: /var/lib/aide/aide.db
========================================================================

Start timestamp: 2026-05-09 04:00:01 -0500 (AIDE 0.18.3)
AIDE found differences between database and filesystem!!

Summary:
  Total number of entries:	61884
  Added entries:		0
  Removed entries:		0
  Changed entries:		2

---------------------------------------------------
Changed entries:
---------------------------------------------------

f =.... mc..H.. .  : /usr/lib/x86_64-linux-gnu/libssl.so.3
f >.... mc..H.. .  : /usr/lib/x86_64-linux-gnu/libcrypto.so.3

---------------------------------------------------
Detailed information about changes:
---------------------------------------------------

File: /usr/lib/x86_64-linux-gnu/libssl.so.3
 Mtime     : 2026-03-19 16:20:08 -0500        | 2026-05-07 11:02:51 -0500
 Ctime     : 2026-03-24 02:30:58 -0500        | 2026-05-09 02:30:49 -0500
 SHA256    : FCobzKautVtdjVKJUxKMI6lI5fh6jTig | Q5GKpbfWrbvYzAHpuhmcCQyO3KTtHGhO
             5md6ZgNX2d0=                     | EXhfwH/nFew=

File: /usr/lib/x86_64-linux-gnu/libcrypto.so.3
 Size      : 4714824                          | 4715080
 Mtime     : 2026-03-19 16:20:08 -0500        | 2026-05-07 11:02:51 -0500
 Ctime     : 2026-03-24 02:30:58 -0500        | 2026-05-09 02:30:49 -0500
 SHA256    : GrA5DImcRTQ6n1lAagCwp4+1JQs+K2XU | UYFni0oeFqaofS1wgffCgbEiclkx9TSp
             iNrFd+wqgXs=                     | EMeUsjAPBM4=


End timestamp: 2026-05-09 04:01:10 -0500 (run time: 1m 9s)
Database refreshed: /var/lib/aide/aide.db
========================================================================

Start timestamp: 2026-05-10 04:00:02 -0500 (AIDE 0.18.3)
AIDE found NO differences between database and filesystem. Looks okay!!

Number of entries:	61884

End timestamp: 2026-05-10 04:01:39 -0500 (run time: 1m 37s)
Database refreshed: /var/lib/aide/aide.db
========================================================================
```

## bidder\_auth\_2026-05-04\_2026-05-10.csv

[Open the file](inputs/bidder_auth_2026-05-04_2026-05-10.csv) · CSV table, 1.2 MB

| event\_id | time\_ct | event | bidder | client\_ip | country | asn | net\_type | detail | user\_agent |
|---|---|---|---|---|---|---|---|---|---|
| 881204 | 2026-05-04T00:21:35-05:00 | login\_ok | B-13807 | 198.18.180.108 | US | AS64499 | mobile |   | Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:150.0) Gecko/20100101 Firefox/150.0 |
| 881205 | 2026-05-04T00:26:33-05:00 | login\_ok | B-11270 | 198.18.35.54 | US | AS64497 | isp |   | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/147.0.0.0 Safari/537.36 |
| 881206 | 2026-05-04T00:32:30-05:00 | login\_fail | B-12026 | 198.19.40.115 | US | AS64499 | mobile | bad\_password | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_4 like Mac OS X) AppleWebKit/605.1.15 Version/18.4 Mobile Safari/604.1 |
| 881207 | 2026-05-04T00:33:40-05:00 | login\_ok | B-12026 | 198.19.40.115 | US | AS64499 | mobile |   | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_4 like Mac OS X) AppleWebKit/605.1.15 Version/18.4 Mobile Safari/604.1 |
| 881208 | 2026-05-04T00:41:01-05:00 | login\_ok | B-13004 | 198.18.138.68 | US | AS64498 | isp |   | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0 |
| 881209 | 2026-05-04T00:41:29-05:00 | logout | B-12026 | 198.19.40.115 | US | AS64499 | mobile |   | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_4 like Mac OS X) AppleWebKit/605.1.15 Version/18.4 Mobile Safari/604.1 |
| 881210 | 2026-05-04T00:57:51-05:00 | login\_ok | B-11695 | 198.18.125.209 | US | AS64497 | isp |   | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_4 like Mac OS X) AppleWebKit/605.1.15 Version/18.4 Mobile Safari/604.1 |
| 881211 | 2026-05-04T01:00:38-05:00 | logout | B-13004 | 198.18.138.68 | US | AS64498 | isp |   | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0 |
| 881212 | 2026-05-04T03:17:45-05:00 | login\_ok | B-14679 | 198.19.137.26 | US | AS64499 | mobile |   | Mozilla/5.0 (Linux; Android 15; K) AppleWebKit/537.36 Chrome/147.0.0.0 Mobile Safari/537.36 |
| 881213 | 2026-05-04T04:12:39-05:00 | login\_ok | B-11507 | 198.19.69.19 | US | AS64498 | isp |   | Mozilla/5.0 (Linux; Android 15; K) AppleWebKit/537.36 Chrome/147.0.0.0 Mobile Safari/537.36 |
| 881214 | 2026-05-04T05:55:05-05:00 | login\_ok | B-10084 | 198.18.80.12 | US | AS64497 | isp |   | Mozilla/5.0 (Linux; Android 15; K) AppleWebKit/537.36 Chrome/147.0.0.0 Mobile Safari/537.36 |
| 881215 | 2026-05-04T06:04:59-05:00 | login\_ok | B-12000 | 198.18.211.183 | US | AS64498 | isp |   | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/147.0.0.0 Safari/537.36 |
| 881216 | 2026-05-04T06:07:16-05:00 | login\_ok | B-14198 | 198.18.105.21 | US | AS64496 | isp |   | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0 |
| 881217 | 2026-05-04T06:11:24-05:00 | login\_ok | B-13362 | 198.18.81.89 | US | AS64497 | isp |   | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0 |
| 881218 | 2026-05-04T06:17:02-05:00 | login\_ok | B-12944 | 198.18.17.57 | US | AS64498 | isp |   | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0 |
| 881219 | 2026-05-04T06:26:23-05:00 | payment\_page\_view | B-12944 | 198.18.17.57 | US | AS64498 | isp |   | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0 |
| 881220 | 2026-05-04T06:27:23-05:00 | login\_ok | B-13374 | 198.18.115.125 | US | AS64496 | isp |   | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/147.0.0.0 Safari/537.36 |
| 881221 | 2026-05-04T06:27:44-05:00 | logout | B-13362 | 198.18.81.89 | US | AS64497 | isp |   | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0 |
| 881222 | 2026-05-04T06:29:20-05:00 | login\_ok | B-12519 | 198.18.152.121 | US | AS64497 | isp |   | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/147.0.0.0 Safari/537.36 |
| 881223 | 2026-05-04T06:31:16-05:00 | login\_ok | B-14705 | 198.19.3.6 | US | AS64497 | isp |   | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0 |
| 881224 | 2026-05-04T06:34:27-05:00 | login\_ok | B-14513 | 198.18.113.112 | US | AS64497 | isp |   | Mozilla/5.0 (Linux; Android 15; K) AppleWebKit/537.36 Chrome/147.0.0.0 Mobile Safari/537.36 |
| 881225 | 2026-05-04T06:39:19-05:00 | login\_ok | B-10275 | 198.18.35.207 | US | AS64496 | isp |   | Mozilla/5.0 (Linux; Android 15; K) AppleWebKit/537.36 Chrome/147.0.0.0 Mobile Safari/537.36 |
| 881226 | 2026-05-04T06:39:25-05:00 | login\_ok | B-12646 | 198.19.119.50 | US | AS64498 | isp |   | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_4 like Mac OS X) AppleWebKit/605.1.15 Version/18.4 Mobile Safari/604.1 |
| 881227 | 2026-05-04T06:42:39-05:00 | login\_ok | B-10278 | 198.19.64.121 | US | AS64499 | mobile |   | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/147.0.0.0 Safari/537.36 |
| 881228 | 2026-05-04T06:55:33-05:00 | login\_ok | B-14893 | 198.19.72.195 | US | AS64497 | isp |   | Mozilla/5.0 (Linux; Android 15; K) AppleWebKit/537.36 Chrome/147.0.0.0 Mobile Safari/537.36 |
| 881229 | 2026-05-04T06:56:46-05:00 | payment\_page\_view | B-10278 | 198.19.64.121 | US | AS64499 | mobile |   | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/147.0.0.0 Safari/537.36 |
| 881230 | 2026-05-04T07:07:27-05:00 | login\_ok | B-13000 | 198.19.156.191 | US | AS64498 | isp |   | Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:150.0) Gecko/20100101 Firefox/150.0 |
| 881231 | 2026-05-04T07:09:19-05:00 | login\_ok | B-10868 | 198.18.70.64 | US | AS64498 | isp |   | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/147.0.0.0 Safari/537.36 |
| 881232 | 2026-05-04T07:14:59-05:00 | login\_ok | B-13998 | 198.18.192.82 | US | AS64498 | isp |   | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/147.0.0.0 Safari/537.36 |
| 881233 | 2026-05-04T07:15:14-05:00 | login\_fail | B-10539 | 198.18.70.99 | US | AS64497 | isp | bad\_password | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_4 like Mac OS X) AppleWebKit/605.1.15 Version/18.4 Mobile Safari/604.1 |
| 881234 | 2026-05-04T07:15:27-05:00 | login\_fail | B-10539 | 198.18.70.99 | US | AS64497 | isp | bad\_password | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_4 like Mac OS X) AppleWebKit/605.1.15 Version/18.4 Mobile Safari/604.1 |
| 881235 | 2026-05-04T07:16:08-05:00 | login\_ok | B-13762 | 198.18.153.137 | US | AS64499 | mobile |   | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_4 like Mac OS X) AppleWebKit/605.1.15 Version/18.4 Mobile Safari/604.1 |
| 881236 | 2026-05-04T07:16:37-05:00 | login\_fail | B-10539 | 198.18.70.99 | US | AS64497 | isp | bad\_password | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_4 like Mac OS X) AppleWebKit/605.1.15 Version/18.4 Mobile Safari/604.1 |
| 881237 | 2026-05-04T07:17:39-05:00 | login\_ok | B-10539 | 198.18.70.99 | US | AS64497 | isp |   | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_4 like Mac OS X) AppleWebKit/605.1.15 Version/18.4 Mobile Safari/604.1 |
| 881238 | 2026-05-04T07:17:47-05:00 | login\_ok | B-11724 | 198.19.248.98 | US | AS64497 | isp |   | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_4 like Mac OS X) AppleWebKit/605.1.15 Version/18.4 Mobile Safari/604.1 |
| 881239 | 2026-05-04T07:20:08-05:00 | login\_ok | B-11459 | 198.18.2.200 | US | AS64499 | mobile |   | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0 |
| 881240 | 2026-05-04T07:20:20-05:00 | login\_ok | B-12670 | 198.18.167.248 | US | AS64496 | isp |   | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/147.0.0.0 Safari/537.36 |
| 881241 | 2026-05-04T07:23:15-05:00 | logout | B-12519 | 198.18.152.121 | US | AS64497 | isp |   | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/147.0.0.0 Safari/537.36 |
| 881242 | 2026-05-04T07:26:28-05:00 | logout | B-12646 | 198.19.119.50 | US | AS64498 | isp |   | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_4 like Mac OS X) AppleWebKit/605.1.15 Version/18.4 Mobile Safari/604.1 |
| 881243 | 2026-05-04T07:41:26-05:00 | login\_ok | B-13542 | 198.18.123.25 | US | AS64498 | isp |   | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_4 like Mac OS X) AppleWebKit/605.1.15 Version/18.4 Mobile Safari/604.1 |
| 881244 | 2026-05-04T07:43:16-05:00 | logout | B-13000 | 198.19.156.191 | US | AS64498 | isp |   | Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:150.0) Gecko/20100101 Firefox/150.0 |
| 881245 | 2026-05-04T07:48:37-05:00 | login\_ok | B-14297 | 198.19.14.182 | US | AS64499 | mobile |   | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_4 like Mac OS X) AppleWebKit/605.1.15 Version/18.4 Mobile Safari/604.1 |
| 881246 | 2026-05-04T07:53:29-05:00 | login\_fail | B-12967 | 198.19.99.136 | US | AS64497 | isp | bad\_password | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/147.0.0.0 Safari/537.36 |
| 881247 | 2026-05-04T07:54:21-05:00 | login\_ok | B-12967 | 198.19.99.136 | US | AS64497 | isp |   | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/147.0.0.0 Safari/537.36 |
| 881248 | 2026-05-04T07:56:59-05:00 | logout | B-10539 | 198.18.70.99 | US | AS64497 | isp |   | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_4 like Mac OS X) AppleWebKit/605.1.15 Version/18.4 Mobile Safari/604.1 |
| 881249 | 2026-05-04T07:57:09-05:00 | login\_ok | B-12380 | 198.18.33.178 | US | AS64498 | isp |   | Mozilla/5.0 (Linux; Android 15; K) AppleWebKit/537.36 Chrome/147.0.0.0 Mobile Safari/537.36 |
| 881250 | 2026-05-04T08:00:00-05:00 | login\_fail | B-10289 | 198.18.169.189 | US | AS64496 | isp | bad\_password | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0 |
| 881251 | 2026-05-04T08:01:01-05:00 | login\_ok | B-10289 | 198.18.169.189 | US | AS64496 | isp |   | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0 |
| 881252 | 2026-05-04T08:04:54-05:00 | payment\_page\_view | B-10289 | 198.18.169.189 | US | AS64496 | isp |   | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0 |
| 881253 | 2026-05-04T08:05:12-05:00 | login\_ok | B-12093 | 198.19.78.188 | US | AS64499 | mobile |   | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/147.0.0.0 Safari/537.36 |
| 881254 | 2026-05-04T08:06:03-05:00 | login\_fail | B-13000 | 198.19.156.191 | US | AS64498 | isp | bad\_password | Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:150.0) Gecko/20100101 Firefox/150.0 |
| 881255 | 2026-05-04T08:06:35-05:00 | login\_fail | B-13000 | 198.19.156.191 | US | AS64498 | isp | bad\_password | Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:150.0) Gecko/20100101 Firefox/150.0 |
| 881256 | 2026-05-04T08:07:30-05:00 | login\_fail | B-13000 | 198.19.156.191 | US | AS64498 | isp | bad\_password | Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:150.0) Gecko/20100101 Firefox/150.0 |
| 881257 | 2026-05-04T08:08:26-05:00 | login\_ok | B-13000 | 198.19.156.191 | US | AS64498 | isp |   | Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:150.0) Gecko/20100101 Firefox/150.0 |
| 881258 | 2026-05-04T08:09:54-05:00 | login\_ok | B-11620 | 198.19.177.216 | US | AS64498 | isp |   | Mozilla/5.0 (Linux; Android 15; K) AppleWebKit/537.36 Chrome/147.0.0.0 Mobile Safari/537.36 |
| 881259 | 2026-05-04T08:16:53-05:00 | login\_ok | B-14289 | 198.18.158.142 | US | AS64497 | isp |   | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/147.0.0.0 Safari/537.36 |
| 881260 | 2026-05-04T08:22:41-05:00 | login\_ok | B-11847 | 198.19.246.219 | US | AS64499 | mobile |   | Mozilla/5.0 (Linux; Android 15; K) AppleWebKit/537.36 Chrome/147.0.0.0 Mobile Safari/537.36 |
| 881261 | 2026-05-04T08:24:33-05:00 | login\_ok | B-13535 | 198.19.24.37 | US | AS64496 | isp |   | Mozilla/5.0 (iPhone; CPU iPhone OS 18\_4 like Mac OS X) AppleWebKit/605.1.15 Version/18.4 Mobile Safari/604.1 |
| 881262 | 2026-05-04T08:25:00-05:00 | login\_ok | B-14349 | 198.19.217.20 | US | AS64498 | isp |   | Mozilla/5.0 (Linux; Android 15; K) AppleWebKit/537.36 Chrome/147.0.0.0 Mobile Safari/537.36 |

… (6,559 more rows in the original file)

## change\_log.csv

[Open the file](inputs/change_log.csv) · CSV table, 1 KB

| when\_ct | who | system | what | ref |
|---|---|---|---|---|
| 2026-04-20 10:30 | web | bid app | Text fix on bidder terms page | CH-118 |
| 2026-04-23 17:00 | sales | calendar | Online close, farm toy and tool consignment, 17:00-21:30 | SALE 26-09 |
| 2026-04-27 14:05 | web | WAF | Listing false positive (942430) reviewed with Bluestem. No exclusion yet, office to keep rewording | CH-119 |
| 2026-04-30 17:00 | sales | calendar | Online close, Trigg Co. estate, 17:00-21:00 | SALE 26-10 |
| 2026-05-01 09:15 | P. Gilbert | bidder accounts | 212 new bidder numbers issued for spring sale | - |
| 2026-05-05 21:15 | web | bid app | Release 2026.05.1: soft close extends a lot 2 min on a late bid. Files under /srv/www/bid | CH-120 |
| 2026-05-05 21:18 | web | server | Reboot for kernel update after release. Back 21:23 | CH-121 |
| 2026-05-06 03:12 | certbot | TLS | Certificate for bid.pondriverauction.com auto-renewed | auto |
| 2026-05-07 08:40 | J. Garrett | barn Wi-Fi | Barn moved to the new internet provider. Fixed address is now 192.0.2.77. Old line (192.0.2.41) cancelled | - |
| 2026-05-07 17:00 | sales | calendar | Online close, Spring Equipment Sale, 612 lots, 17:00-21:30 | SALE 26-11 |
| 2026-05-09 09:00 | sales | calendar | Live sale at the barn with online bidding. Doors 07:30, first lot 09:00 | SALE 26-12 |
| 2026-05-10 03:00 | Bluestem | outside scan | Monthly authorized scan, booked 03:00-05:00 from 198.51.100.250 and .251 | BLU-2605 |

## fail2ban\_2026-05-04\_2026-05-10.log

[Open the file](inputs/fail2ban_2026-05-04_2026-05-10.log) · log, 380 KB

```
2026-05-04 00:32:30,506 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.19.40.115 - 2026-05-04 00:32:30
2026-05-04 01:49:32,238 fail2ban.filter          [1047]: INFO    [sshd] Found 198.51.100.219 - 2026-05-04 01:49:32
2026-05-04 01:50:11,978 fail2ban.filter          [1047]: INFO    [sshd] Found 198.51.100.219 - 2026-05-04 01:50:11
2026-05-04 01:50:15,004 fail2ban.filter          [1047]: INFO    [sshd] Found 198.51.100.219 - 2026-05-04 01:50:15
2026-05-04 01:50:28,479 fail2ban.filter          [1047]: INFO    [sshd] Found 198.51.100.219 - 2026-05-04 01:50:28
2026-05-04 01:50:40,368 fail2ban.filter          [1047]: INFO    [sshd] Found 198.51.100.219 - 2026-05-04 01:50:40
2026-05-04 01:51:04,043 fail2ban.actions         [1047]: NOTICE  [sshd] Ban 198.51.100.219
2026-05-04 02:23:51,885 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.17 - 2026-05-04 02:23:51
2026-05-04 03:38:05,152 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.7 - 2026-05-04 03:38:05
2026-05-04 04:29:57,839 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.244 - 2026-05-04 04:29:57
2026-05-04 05:31:14,459 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.12 - 2026-05-04 05:31:14
2026-05-04 06:09:50,966 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.242 - 2026-05-04 06:09:50
2026-05-04 07:15:14,357 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.18.70.99 - 2026-05-04 07:15:14
2026-05-04 07:15:27,475 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.18.70.99 - 2026-05-04 07:15:27
2026-05-04 07:16:37,681 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.18.70.99 - 2026-05-04 07:16:37
2026-05-04 07:53:29,910 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.19.99.136 - 2026-05-04 07:53:29
2026-05-04 08:00:00,100 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.18.169.189 - 2026-05-04 08:00:00
2026-05-04 08:06:03,994 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.19.156.191 - 2026-05-04 08:06:03
2026-05-04 08:06:35,017 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.19.156.191 - 2026-05-04 08:06:35
2026-05-04 08:07:30,722 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.19.156.191 - 2026-05-04 08:07:30
2026-05-04 08:52:27,020 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.19.148.39 - 2026-05-04 08:52:27
2026-05-04 09:46:45,583 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.225 - 2026-05-04 09:46:45
2026-05-04 09:54:47,216 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.18.29.207 - 2026-05-04 09:54:47
2026-05-04 09:57:20,664 fail2ban.filter          [1047]: INFO    [bidder-login] Ignore 192.0.2.10 by ip
2026-05-04 10:18:14,355 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.17 - 2026-05-04 10:18:14
2026-05-04 10:28:35,212 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.18.43.44 - 2026-05-04 10:28:35
2026-05-04 10:29:29,386 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.18.43.44 - 2026-05-04 10:29:29
2026-05-04 10:43:28,470 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.3 - 2026-05-04 10:43:28
2026-05-04 10:50:54,771 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.5 - 2026-05-04 10:50:54
2026-05-04 11:08:47,598 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.18.206.51 - 2026-05-04 11:08:47
2026-05-04 11:08:58,785 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.18.206.51 - 2026-05-04 11:08:58
2026-05-04 11:09:29,254 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.18.206.51 - 2026-05-04 11:09:29
2026-05-04 11:32:39,419 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.18.254.244 - 2026-05-04 11:32:39
2026-05-04 11:41:41,647 fail2ban.filter          [1047]: INFO    [bidder-login] Ignore 192.0.2.10 by ip
2026-05-04 11:54:43,030 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.5 - 2026-05-04 11:54:43
2026-05-04 12:08:06,198 fail2ban.filter          [1047]: INFO    [sshd] Found 198.51.100.216 - 2026-05-04 12:08:06
2026-05-04 12:08:34,467 fail2ban.filter          [1047]: INFO    [sshd] Found 198.51.100.216 - 2026-05-04 12:08:34
2026-05-04 12:08:50,456 fail2ban.filter          [1047]: INFO    [sshd] Found 198.51.100.216 - 2026-05-04 12:08:50
2026-05-04 12:09:23,084 fail2ban.filter          [1047]: INFO    [sshd] Found 198.51.100.216 - 2026-05-04 12:09:23
2026-05-04 12:09:59,280 fail2ban.filter          [1047]: INFO    [sshd] Found 198.51.100.216 - 2026-05-04 12:09:59
2026-05-04 12:10:26,520 fail2ban.actions         [1047]: NOTICE  [sshd] Ban 198.51.100.216
2026-05-04 12:44:40,478 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.18.65.13 - 2026-05-04 12:44:40
2026-05-04 13:09:08,226 fail2ban.filter          [1047]: INFO    [sshd] Found 198.51.100.212 - 2026-05-04 13:09:08
2026-05-04 13:09:36,292 fail2ban.filter          [1047]: INFO    [sshd] Found 198.51.100.212 - 2026-05-04 13:09:36
2026-05-04 13:10:15,584 fail2ban.filter          [1047]: INFO    [sshd] Found 198.51.100.212 - 2026-05-04 13:10:15
2026-05-04 13:10:45,624 fail2ban.filter          [1047]: INFO    [sshd] Found 198.51.100.212 - 2026-05-04 13:10:45
2026-05-04 13:11:14,262 fail2ban.filter          [1047]: INFO    [sshd] Found 198.51.100.212 - 2026-05-04 13:11:14
2026-05-04 13:11:45,368 fail2ban.actions         [1047]: NOTICE  [sshd] Ban 198.51.100.212
2026-05-04 13:32:51,429 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.19.199.252 - 2026-05-04 13:32:51
2026-05-04 13:33:30,860 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.19.199.252 - 2026-05-04 13:33:30
2026-05-04 13:39:31,105 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.19.197.169 - 2026-05-04 13:39:31
2026-05-04 13:39:44,782 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.19.197.169 - 2026-05-04 13:39:44
2026-05-04 13:40:43,480 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.19.197.169 - 2026-05-04 13:40:43
2026-05-04 13:41:50,773 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.19.197.169 - 2026-05-04 13:41:50
2026-05-04 14:17:17,319 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.8 - 2026-05-04 14:17:17
2026-05-04 14:23:02,009 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.223 - 2026-05-04 14:23:02
2026-05-04 14:23:06,705 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.223 - 2026-05-04 14:23:06
2026-05-04 14:23:22,924 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.223 - 2026-05-04 14:23:22
2026-05-04 14:24:02,701 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.223 - 2026-05-04 14:24:02
2026-05-04 14:24:33,907 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.223 - 2026-05-04 14:24:33
2026-05-04 14:25:02,594 fail2ban.actions         [1047]: NOTICE  [sshd] Ban 203.0.113.223
2026-05-04 15:02:49,878 fail2ban.filter          [1047]: INFO    [bidder-login] Ignore 192.0.2.10 by ip
2026-05-04 15:03:05,945 fail2ban.filter          [1047]: INFO    [bidder-login] Ignore 192.0.2.10 by ip
2026-05-04 15:04:31,383 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.19.38.235 - 2026-05-04 15:04:31
2026-05-04 15:04:43,496 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.19.38.235 - 2026-05-04 15:04:43
2026-05-04 15:22:18,881 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.19.40.79 - 2026-05-04 15:22:18
2026-05-04 15:22:30,851 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.19.40.79 - 2026-05-04 15:22:30
2026-05-04 16:08:54,492 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.19.126.95 - 2026-05-04 16:08:54
2026-05-04 16:09:24,662 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.19.126.95 - 2026-05-04 16:09:24
2026-05-04 16:10:28,214 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.2 - 2026-05-04 16:10:28
2026-05-04 16:17:03,994 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.220 - 2026-05-04 16:17:03
2026-05-04 16:17:16,078 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.220 - 2026-05-04 16:17:16
2026-05-04 16:17:47,163 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.220 - 2026-05-04 16:17:47
2026-05-04 16:17:50,056 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.220 - 2026-05-04 16:17:50
2026-05-04 16:17:59,377 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.220 - 2026-05-04 16:17:59
2026-05-04 16:18:36,119 fail2ban.actions         [1047]: NOTICE  [sshd] Ban 203.0.113.220
2026-05-04 16:27:36,469 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.206 - 2026-05-04 16:27:36
2026-05-04 16:28:12,773 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.206 - 2026-05-04 16:28:12
2026-05-04 16:28:25,981 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.206 - 2026-05-04 16:28:25
2026-05-04 16:28:49,183 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.206 - 2026-05-04 16:28:49
2026-05-04 16:28:58,655 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.206 - 2026-05-04 16:28:58
2026-05-04 16:29:32,526 fail2ban.actions         [1047]: NOTICE  [sshd] Ban 203.0.113.206
2026-05-04 17:28:24,571 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.19.150.107 - 2026-05-04 17:28:24
2026-05-04 17:29:19,934 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.19.150.107 - 2026-05-04 17:29:19
2026-05-04 19:51:14,517 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.19.234.249 - 2026-05-04 19:51:14
2026-05-04 19:51:34,776 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.19.234.249 - 2026-05-04 19:51:34
2026-05-04 20:20:38,433 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.19.173.176 - 2026-05-04 20:20:38
2026-05-04 20:24:20,007 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.238 - 2026-05-04 20:24:20
2026-05-04 20:37:40,255 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.15 - 2026-05-04 20:37:40
2026-05-04 20:51:28,834 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.19.165.169 - 2026-05-04 20:51:28
2026-05-04 21:04:50,155 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.7 - 2026-05-04 21:04:50
2026-05-04 21:53:58,011 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.6 - 2026-05-04 21:53:58
2026-05-04 21:56:07,406 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.235 - 2026-05-04 21:56:07
2026-05-04 22:25:27,684 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.233 - 2026-05-04 22:25:27
2026-05-04 22:25:55,931 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.4 - 2026-05-04 22:25:55
2026-05-04 22:57:56,299 fail2ban.filter          [1047]: INFO    [bidder-login] Found 198.18.66.130 - 2026-05-04 22:57:56
2026-05-04 23:36:47,813 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.5 - 2026-05-04 23:36:47
2026-05-04 23:36:53,002 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.5 - 2026-05-04 23:36:53
2026-05-04 23:37:11,091 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.5 - 2026-05-04 23:37:11
2026-05-04 23:37:15,249 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.5 - 2026-05-04 23:37:15
2026-05-04 23:37:32,087 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.5 - 2026-05-04 23:37:32
2026-05-04 23:37:45,728 fail2ban.actions         [1047]: NOTICE  [sshd] Ban 203.0.113.5
2026-05-05 01:51:04,755 fail2ban.actions         [1047]: NOTICE  [sshd] Unban 198.51.100.219
2026-05-05 01:56:56,889 fail2ban.filter          [1047]: INFO    [sshd] Found 203.0.113.12 - 2026-05-05 01:56:56

… (the rest is in the original file)
```

## security\_health\_hourly\_2026-05-04\_2026-05-10.csv

[Open the file](inputs/security_health_hourly_2026-05-04_2026-05-10.csv) · CSV table, 9 KB

| hour\_start\_ct | waf\_engine\_mode | requests\_inspected | waf\_added\_latency\_p95\_ms | shipper\_lines\_in | shipper\_lines\_dropped | shipper\_queue\_peak\_pct | agent\_max\_heartbeat\_gap\_s | fail2ban\_state | blocklist\_age\_h |
|---|---|---|---|---|---|---|---|---|---|
| 2026-05-04 00:00 | On | 759 | 28 | 846 | 0 | 10 | 120 | running | 23 |
| 2026-05-04 01:00 | On | 623 | 27 | 681 | 0 | 7 | 61 | running | 0 |
| 2026-05-04 02:00 | On | 511 | 26 | 552 | 0 | 7 | 60 | running | 1 |
| 2026-05-04 03:00 | On | 450 | 25 | 480 | 0 | 5 | 61 | running | 2 |
| 2026-05-04 04:00 | On | 617 | 26 | 673 | 0 | 7 | 61 | running | 3 |
| 2026-05-04 05:00 | On | 960 | 30 | 1044 | 0 | 10 | 60 | running | 4 |
| 2026-05-04 06:00 | On | 1825 | 35 | 1977 | 0 | 25 | 60 | running | 5 |
| 2026-05-04 07:00 | On | 2719 | 43 | 3009 | 0 | 40 | 60 | running | 6 |
| 2026-05-04 08:00 | On | 3024 | 47 | 3264 | 0 | 47 | 62 | running | 7 |
| 2026-05-04 09:00 | On | 2703 | 40 | 2958 | 0 | 34 | 120 | running | 8 |
| 2026-05-04 10:00 | On | 2732 | 44 | 2966 | 0 | 33 | 61 | running | 9 |
| 2026-05-04 11:00 | On | 2771 | 41 | 3038 | 0 | 36 | 62 | running | 10 |
| 2026-05-04 12:00 | On | 2991 | 41 | 3278 | 0 | 36 | 62 | running | 11 |
| 2026-05-04 13:00 | On | 2359 | 38 | 2597 | 0 | 36 | 61 | running | 12 |
| 2026-05-04 14:00 | On | 2181 | 39 | 2397 | 0 | 27 | 61 | running | 13 |
| 2026-05-04 15:00 | On | 2295 | 37 | 2483 | 0 | 25 | 60 | running | 14 |
| 2026-05-04 16:00 | On | 2107 | 39 | 2263 | 0 | 29 | 60 | running | 15 |
| 2026-05-04 17:00 | On | 2803 | 40 | 3053 | 0 | 40 | 60 | running | 16 |
| 2026-05-04 18:00 | On | 3188 | 43 | 3509 | 0 | 40 | 61 | running | 17 |
| 2026-05-04 19:00 | On | 2931 | 42 | 3243 | 0 | 45 | 62 | running | 18 |
| 2026-05-04 20:00 | On | 3361 | 46 | 3639 | 0 | 42 | 120 | running | 19 |
| 2026-05-04 21:00 | On | 2848 | 41 | 3141 | 0 | 44 | 61 | running | 20 |
| 2026-05-04 22:00 | On | 2027 | 38 | 2250 | 0 | 27 | 120 | running | 21 |
| 2026-05-04 23:00 | On | 1056 | 29 | 1150 | 0 | 16 | 60 | running | 22 |
| 2026-05-05 00:00 | On | 730 | 27 | 798 | 0 | 8 | 60 | running | 23 |
| 2026-05-05 01:00 | On | 528 | 26 | 566 | 0 | 6 | 60 | running | 0 |
| 2026-05-05 02:00 | On | 521 | 25 | 554 | 0 | 7 | 60 | running | 1 |
| 2026-05-05 03:00 | On | 477 | 25 | 523 | 0 | 5 | 61 | running | 2 |
| 2026-05-05 04:00 | On | 571 | 26 | 617 | 0 | 7 | 61 | running | 3 |
| 2026-05-05 05:00 | On | 967 | 30 | 1069 | 0 | 14 | 62 | running | 4 |
| 2026-05-05 06:00 | On | 1811 | 36 | 1978 | 0 | 19 | 60 | running | 5 |
| 2026-05-05 07:00 | On | 2473 | 41 | 2722 | 0 | 29 | 61 | running | 6 |
| 2026-05-05 08:00 | On | 3017 | 47 | 3309 | 0 | 39 | 61 | running | 7 |
| 2026-05-05 09:00 | On | 3100 | 45 | 3426 | 0 | 35 | 61 | running | 8 |
| 2026-05-05 10:00 | On | 3069 | 47 | 3360 | 0 | 44 | 60 | running | 9 |
| 2026-05-05 11:00 | On | 2809 | 42 | 3057 | 0 | 30 | 60 | running | 10 |
| 2026-05-05 12:00 | On | 2736 | 44 | 2971 | 0 | 33 | 60 | running | 11 |
| 2026-05-05 13:00 | On | 2795 | 44 | 3053 | 0 | 32 | 60 | running | 12 |
| 2026-05-05 14:00 | On | 2337 | 37 | 2591 | 0 | 37 | 60 | running | 13 |
| 2026-05-05 15:00 | On | 2175 | 38 | 2361 | 0 | 24 | 61 | running | 14 |
| 2026-05-05 16:00 | On | 2076 | 37 | 2295 | 0 | 31 | 60 | running | 15 |
| 2026-05-05 17:00 | On | 2555 | 39 | 2764 | 0 | 39 | 60 | running | 16 |
| 2026-05-05 18:00 | On | 3011 | 43 | 3345 | 0 | 39 | 62 | running | 17 |
| 2026-05-05 19:00 | On | 3258 | 43 | 3594 | 0 | 46 | 60 | running | 18 |
| 2026-05-05 20:00 | On | 3539 | 46 | 3795 | 0 | 38 | 62 | running | 19 |
| 2026-05-05 21:00 | On | 3056 | 43 | 3308 | 0 | 45 | 347 | running | 20 |
| 2026-05-05 22:00 | On | 1711 | 33 | 1878 | 0 | 26 | 60 | running | 21 |
| 2026-05-05 23:00 | On | 995 | 29 | 1083 | 0 | 11 | 61 | running | 22 |
| 2026-05-06 00:00 | On | 772 | 28 | 822 | 0 | 8 | 120 | running | 23 |
| 2026-05-06 01:00 | On | 580 | 27 | 762 | 0 | 6 | 62 | running | 0 |
| 2026-05-06 02:00 | On | 472 | 25 | 657 | 0 | 6 | 62 | running | 1 |
| 2026-05-06 03:00 | On | 486 | 26 | 718 | 0 | 5 | 61 | running | 2 |
| 2026-05-06 04:00 | On | 586 | 26 | 771 | 0 | 7 | 61 | running | 3 |
| 2026-05-06 05:00 | On | 975 | 28 | 1258 | 0 | 10 | 120 | running | 4 |
| 2026-05-06 06:00 | On | 1832 | 34 | 2200 | 0 | 22 | 60 | running | 5 |
| 2026-05-06 07:00 | On | 2250 | 41 | 2626 | 0 | 30 | 61 | running | 6 |
| 2026-05-06 08:00 | On | 2580 | 44 | 3027 | 0 | 34 | 60 | running | 7 |
| 2026-05-06 09:00 | On | 2551 | 42 | 2989 | 0 | 29 | 60 | running | 8 |
| 2026-05-06 10:00 | On | 3124 | 44 | 3590 | 0 | 35 | 60 | running | 9 |

… (109 more rows in the original file)

## security\_monitoring\_runbook.docx

[Open the file](inputs/security_monitoring_runbook.docx) · Word document, 39 KB

Pond River Auction Co., Elkton, Kentucky. Covers bid.pondriverauction.com. Agreed with Bluestem Information Security, revision 4, February 16, 2026.

#### 1. Who does what

| **Who**                        | **Job**                                                                                                                                                                                                                                              |
|--------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Web developer                  | Runs the weekly review, writes the notice, keeps the review log. Looks after the bid app and the fail2ban settings, including its ignore list.                                                                                                       |
| Bluestem Information Security  | Looks after the WAF, the log shipper and the monitoring agent. Decides on containment: locking accounts, forcing password resets, ending sessions, blocking networks, changing WAF settings. The lead is Agnieszka Morris. Timothy Singh is on call. |
| Joan Rahman, office manager    | Reads and sends the notice, phones Bluestem on a Sev 1, signs off the review log.                                                                                                                                                                    |
| Dwight Friedman, owner         | Decides with Bluestem what bidders are told.                                                                                                                                                                                                         |
| Peggy Gilbert, bidder accounts | Calls bidders and resets accounts once Bluestem says so.                                                                                                                                                                                             |

The web developer does not change the WAF, lock accounts or block networks without Bluestem’s go-ahead. Notices go to bluestem-oncall@pondriverauction.com, which forwards to their on-call desk.

#### 2. The logs

| **Export**             | **What it is**                                                                                                                                                                                                                                                                                                                                                                 | **Clock** |
|------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|
| waf_events             | ModSecurity with the OWASP Core Rule Set, on nginx. One row per request that matched, showing the highest scoring rule. In mode On, a score of 5 or more is blocked with a 403. Lower scores are logged and let through.                                                                                                                                                       | UTC       |
| bidder_auth            | Sign-ins and account changes from the bid app. A login that is not a real bidder number shows as unknown: and a short hash. payment_page_view means the saved card page was opened. That page shows the card brand, last four digits and billing address. Reset links go to the email on the account at the time. Country, ASN and network type are added from a lookup table. | Central   |
| fail2ban               | Jails sshd (5 failures in 10 min, 24 h ban) and bidder-login (5 failures in 10 min, 30 min ban). A banned address cannot reach the site at all.                                                                                                                                                                                                                                | Central   |
| security_health_hourly | One row per hour. WAF mode is sampled at :55. The shipper carries every log line to the store the exports are pulled from, so a dropped line is missing from the exports.                                                                                                                                                                                                      | Central   |
| aide_daily             | File integrity check at 04:00. The database is refreshed after each run, so each report shows one day of change.                                                                                                                                                                                                                                                               | Central   |

Central time is UTC minus 5 hours in summer. Unattended package upgrades run nightly at 02:30 and are not put in the change log. Changes they make under /usr are expected. Anything under /etc or /srv/www needs a change log line.

#### 3. Weekly checks and limits

| **\#** | **Check**                                                          | **Tell Bluestem when**                                          | **Severity** |
|--------|--------------------------------------------------------------------|-----------------------------------------------------------------|--------------|
| 1      | WAF mode                                                           | Any hour not On                                                 | Sev 2        |
| 2      | Attack requests getting through (rule families 930, 932, 941, 942) | Score 5 or more, not blocked, and the site answered 2xx or 5xx  | Sev 2        |
| 3      | Login failures                                                     | Over 30% of attempts in any clock hour with 40 or more attempts | Sev 3        |
| 4      | One source, many accounts                                          | A source fails on 5 or more different logins in the week        | Sev 3        |
| 5      | Sign-in from a source caught by check 4                            | Any. Treat the account as accessed by someone else              | Sev 1        |
| 6      | Log shipper                                                        | Over 1.0% of lines dropped in any clock hour                    | Sev 3        |
| 7      | WAF added latency, p95                                             | Over 150 ms for 3 hours in a row                                | Sev 3        |
| 8      | Agent heartbeat                                                    | Gap over 15 minutes (900 s)                                     | Sev 3        |
| 9      | Blocklist feed                                                     | Over 26 hours old                                               | Sev 3        |
| 10     | AIDE                                                               | Entry under /etc or /srv/www with no change log line            | Sev 2        |

Sev 1 is a phone call and a written notice as soon as it is found. Sev 2 is the same business day. Sev 3 is the next business day. Known sources below and anything the change log explains are not reported, but they are still counted in the review log.

#### 4. Known sources

| **Address**             | **What it is**                                                                                                                |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------------|
| 192.0.2.10              | Office, North Main Street. Staff signing in bidders at the counter. Lot listings with inch marks and dashes trip rule 942430. |
| 192.0.2.41              | Sale barn Wi-Fi. Many bidders share it on sale days.                                                                          |
| 198.51.100.250 and .251 | Bluestem’s outside scanner. Known only inside a booked window in the change log.                                              |

#### 5. The notice

One notice per review, numbered PRA-SEC-year-number in order. It carries the highest severity found, and each finding carries its own. Two pages at most. It has these parts:

1.  Notice number, severity, date, period reviewed, systems, who it is from and to.

2.  Summary. What happened and what is still open, in a few sentences.

3.  Findings, worst first. For each: severity, start and end in Central and UTC, what the logs show, the counts, and the log file and event IDs that prove it. Say what is known and what is only likely.

4.  Accounts and sources affected. Bidder numbers only, never names or email addresses.

5.  State now, and what we have and have not done.

6.  What we need from Bluestem, in order of urgency.

The evidence workbook goes with it: sheets for findings, source addresses, accounts, WAF requests that got through, and a timeline. Every time is given in both clocks.

## security\_review\_log\_2026.xlsx

[Open the file](inputs/security_review_log_2026.xlsx) · Excel workbook, 8 KB

**Sheet: 2026**

| Pond River Auction Co.  Weekly security review log, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line per week. Column meanings are on the next sheet. |   |   |   |   |   |   |   |   |   |   |   |   |
| Week starting (Mon) | WAF events | WAF blocked % | Login attempts | Login failed % | Bans: bidder-login | Bans: sshd | Worst hour, lines dropped % | Worst hour, WAF p95 ms | AIDE entries unexplained | Notice no. | Ours to fix | Remarks |
| 2026-01-05 | 1688 | 88.1 | 1904 | 14.2 | 1 | 22 | 0 | 61 | 0 |   |   | Scan Sunday |
| 2026-01-12 | 1921 | 86.4 | 2077 | 15.1 | 0 | 27 | 0 | 64 | 0 |   |   |   |
| 2026-01-19 | 1754 | 89 | 2160 | 14.8 | 2 | 19 | 0 | 66 | 0 | PRA-SEC-2026-01 |   | Agent heartbeat lost 2 h 10 min on Wed. Sev 3. Bluestem restarted it |
| 2026-01-26 | 1610 | 88.7 | 1893 | 13.9 | 0 | 24 | 0 | 58 | 0 |   |   | Ice storm, site quiet |
| 2026-02-02 | 1987 | 87.2 | 2245 | 15.5 | 1 | 31 | 0 | 70 | 0 |   |   | Scan Sunday |
| 2026-02-09 | 1799 | 88.9 | 2498 | 16 | 2 | 26 | 0.1 | 83 | 1 | PRA-SEC-2026-02 |   | modsecurity.conf edited by Bluestem Wed, not logged. Sev 2, closed same day. Bluestem now sends us a line for the change log |
| 2026-02-16 | 1702 | 89.4 | 2311 | 14.6 | 1 | 20 | 0 | 72 | 0 |   |   |   |
| 2026-02-23 | 1845 | 88.3 | 2760 | 15.3 | 0 | 28 | 0.2 | 90 | 0 |   |   | Online close Thu |
| 2026-03-02 | 2204 | 87.5 | 2688 | 15 | 3 | 23 | 0.2 | 88 | 0 |   |   | Scan Sunday |
| 2026-03-09 | 1760 | 89.1 | 2402 | 14.4 | 1 | 34 | 0 | 74 | 0 |   |   |   |
| 2026-03-16 | 1833 | 88 | 2955 | 16.2 | 2 | 25 | 0.4 | 101 | 0 |   | Bidder locked out by own retries, Peggy reset her | Online close Thu |
| 2026-03-23 | 1692 | 88.8 | 2516 | 14.9 | 0 | 21 | 0.1 | 79 | 0 | PRA-SEC-2026-03 |   | One source failed on 11 bidder numbers Tue, no sign-ins. Sev 3 for information |
| 2026-03-30 | 1904 | 87.9 | 2871 | 15.7 | 1 | 29 | 0.5 | 108 | 0 |   |   | Online close Thu |
| 2026-04-06 | 2251 | 86.8 | 2934 | 15.2 | 2 | 27 | 0.6 | 112 | 0 |   |   | Online close Thu. Scan Sunday |
| 2026-04-13 | 1777 | 88.5 | 2610 | 14.7 | 1 | 24 | 0.2 | 86 | 0 |   |   |   |
| 2026-04-20 | 1869 | 88.2 | 3122 | 16.1 | 3 | 30 | 0.8 | 121 | 0 |   | Reply to office on 942430 listing blocks | Online close Thu |
| 2026-04-27 | 1940 | 87.6 | 3207 | 15.9 | 2 | 22 | 0.9 | 127 | 0 | PRA-SEC-2026-04 |   | Blocklist feed 31 h old on Fri. Sev 3. Feed key renewed |

**Sheet: Columns**

| Column | Meaning |
|---|---|
| Week | Monday 00:00 to Sunday 23:59 Central |
| WAF events | All rows in the week's WAF export |
| WAF blocked % | Rows with action blocked, over all rows |
| Login attempts | login\_ok plus login\_fail rows in the bidder auth export |
| Login failed % | login\_fail rows over login attempts |
| Bans | Ban lines in fail2ban.log, by jail. Unban lines are not counted |
| Lines dropped % | Highest single hour: shipper\_lines\_dropped over shipper\_lines\_in |
| WAF p95 | Highest single hour of added latency |
| AIDE entries unexplained | Added, changed or removed entries under /etc or /srv/www with no change log line |
| Notice no. | PRA-SEC-year-number, if one went to Bluestem |
| Ours to fix | Anything that is the web developer's or the office's job, not Bluestem's |
| Remarks | Short. What a person reading next year needs |

## waf\_events\_2026-05-04\_2026-05-10.csv

[Open the file](inputs/waf_events_2026-05-04_2026-05-10.csv) · CSV table, 434 KB

| event\_id | time\_utc | client\_ip | country | asn | method | uri | rule\_id | rule\_msg | anomaly\_score | action | http\_status | resp\_bytes | user\_agent |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W605418 | 2026-05-04T05:19:15Z | 203.0.113.208 | US | AS64508 | GET | / | 920350 | Host header is a numeric IP address | 3 | passed | 301 | 162 | Mozilla/5.0 (compatible; CensysInspect/1.1) |
| W605419 | 2026-05-04T05:55:33Z | 198.51.100.204 | IN | AS64510 | GET | /.env.production | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | curl/8.5.0 |
| W605420 | 2026-05-04T05:55:41Z | 198.51.100.204 | IN | AS64510 | GET | /.env.production | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | curl/8.5.0 |
| W605421 | 2026-05-04T05:55:50Z | 198.51.100.204 | IN | AS64510 | GET | /wp-config.php.bak | 920440 | URL file extension is restricted by policy | 5 | blocked | 403 | 548 | curl/8.5.0 |
| W605422 | 2026-05-04T05:55:53Z | 198.51.100.204 | IN | AS64510 | GET | /wp-config.php.bak | 920440 | URL file extension is restricted by policy | 5 | blocked | 403 | 548 | curl/8.5.0 |
| W605423 | 2026-05-04T05:56:01Z | 198.51.100.204 | IN | AS64510 | GET | /wp-config.php.bak | 920440 | URL file extension is restricted by policy | 5 | blocked | 403 | 548 | curl/8.5.0 |
| W605424 | 2026-05-04T05:56:10Z | 198.51.100.204 | IN | AS64510 | GET | /api/.env | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | curl/8.5.0 |
| W605425 | 2026-05-04T05:56:19Z | 198.51.100.204 | IN | AS64510 | GET | /api/.env | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | curl/8.5.0 |
| W605426 | 2026-05-04T05:56:23Z | 198.51.100.204 | IN | AS64510 | HEAD | /backup.sql | 920440 | URL file extension is restricted by policy | 5 | blocked | 403 | 548 | curl/8.5.0 |
| W605427 | 2026-05-04T05:56:31Z | 198.51.100.204 | IN | AS64510 | GET | /.ssh/id\_rsa | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | curl/8.5.0 |
| W605428 | 2026-05-04T05:56:40Z | 198.51.100.204 | IN | AS64510 | GET | /.env | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | curl/8.5.0 |
| W605429 | 2026-05-04T05:56:45Z | 198.51.100.204 | IN | AS64510 | HEAD | /index.php?lang=../../../../etc/passwd | 930100 | Path Traversal Attack (/../) | 10 | blocked | 403 | 548 | curl/8.5.0 |
| W605430 | 2026-05-04T05:56:50Z | 198.51.100.204 | IN | AS64510 | GET | /index.php?lang=../../../../etc/passwd | 930100 | Path Traversal Attack (/../) | 10 | blocked | 403 | 548 | curl/8.5.0 |
| W605431 | 2026-05-04T05:56:53Z | 198.51.100.204 | IN | AS64510 | GET | /phpinfo.php.bak | 920440 | URL file extension is restricted by policy | 5 | blocked | 403 | 548 | curl/8.5.0 |
| W605432 | 2026-05-04T06:04:37Z | 198.51.100.229 | US | AS64504 | HEAD | /.ssh/id\_rsa | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/147.0.0.0 Safari/537.36 |
| W605433 | 2026-05-04T06:04:44Z | 198.51.100.229 | US | AS64504 | GET | /.ssh/id\_rsa | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/147.0.0.0 Safari/537.36 |
| W605434 | 2026-05-04T06:04:48Z | 198.51.100.229 | US | AS64504 | HEAD | /.env.production | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/147.0.0.0 Safari/537.36 |
| W605435 | 2026-05-04T06:04:52Z | 198.51.100.229 | US | AS64504 | GET | /.env | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/147.0.0.0 Safari/537.36 |
| W605436 | 2026-05-04T06:04:56Z | 198.51.100.229 | US | AS64504 | GET | /.env | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/147.0.0.0 Safari/537.36 |
| W605437 | 2026-05-04T06:05:00Z | 198.51.100.229 | US | AS64504 | GET | /.env | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/147.0.0.0 Safari/537.36 |
| W605438 | 2026-05-04T06:05:07Z | 198.51.100.229 | US | AS64504 | GET | /.aws/credentials | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/147.0.0.0 Safari/537.36 |
| W605439 | 2026-05-04T06:05:14Z | 198.51.100.229 | US | AS64504 | GET | /wp-config.php.bak | 920440 | URL file extension is restricted by policy | 5 | blocked | 403 | 548 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/147.0.0.0 Safari/537.36 |
| W605440 | 2026-05-04T06:05:15Z | 198.51.100.229 | US | AS64504 | GET | /cgi-bin/luci/;stok=/locale?form=country&amp;operation=write&amp;country=\$(id) | 932160 | Remote Command Execution: Unix Shell Code Found | 10 | blocked | 403 | 548 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/147.0.0.0 Safari/537.36 |
| W605441 | 2026-05-04T06:05:18Z | 198.51.100.229 | US | AS64504 | GET | /phpinfo.php.bak | 920440 | URL file extension is restricted by policy | 5 | blocked | 403 | 548 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/147.0.0.0 Safari/537.36 |
| W605442 | 2026-05-04T06:05:19Z | 198.51.100.229 | US | AS64504 | GET | /config.json.old | 920440 | URL file extension is restricted by policy | 5 | blocked | 403 | 548 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/147.0.0.0 Safari/537.36 |
| W605443 | 2026-05-04T06:05:27Z | 198.51.100.229 | US | AS64504 | GET | /config.json.old | 920440 | URL file extension is restricted by policy | 5 | blocked | 403 | 548 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/147.0.0.0 Safari/537.36 |
| W605444 | 2026-05-04T06:05:29Z | 198.51.100.229 | US | AS64504 | GET | /.git/config | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/147.0.0.0 Safari/537.36 |
| W605445 | 2026-05-04T06:05:34Z | 198.51.100.229 | US | AS64504 | GET | /.git/config | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/147.0.0.0 Safari/537.36 |
| W605446 | 2026-05-04T06:05:36Z | 198.51.100.229 | US | AS64504 | GET | /.git/config | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/147.0.0.0 Safari/537.36 |
| W605447 | 2026-05-04T06:46:42Z | 203.0.113.234 | US | AS64507 | GET | / | 920280 | Request Missing a Host Header | 3 | passed | 301 | 162 | - |
| W605448 | 2026-05-04T07:22:12Z | 203.0.113.246 | CN | AS64508 | GET | / | 920350 | Host header is a numeric IP address | 3 | passed | 301 | 162 | Mozilla/5.0 (compatible; CensysInspect/1.1) |
| W605449 | 2026-05-04T07:36:04Z | 203.0.113.244 | SG | AS64507 | GET | / | 920280 | Request Missing a Host Header | 3 | passed | 301 | 162 | - |
| W605450 | 2026-05-04T07:52:49Z | 203.0.113.210 | US | AS64509 | GET | / | 920280 | Request Missing a Host Header | 3 | passed | 301 | 162 | - |
| W605451 | 2026-05-04T08:13:45Z | 203.0.113.242 | NL | AS64509 | GET | / | 920350 | Host header is a numeric IP address | 3 | passed | 301 | 162 | Mozilla/5.0 (compatible; CensysInspect/1.1) |
| W605452 | 2026-05-04T08:13:53Z | 203.0.113.242 | NL | AS64509 | GET | /.aws/credentials | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | Mozilla/5.0 (compatible; CensysInspect/1.1) |
| W605453 | 2026-05-04T08:13:54Z | 203.0.113.242 | NL | AS64509 | GET | /.aws/credentials | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | Mozilla/5.0 (compatible; CensysInspect/1.1) |
| W605454 | 2026-05-04T08:13:57Z | 203.0.113.242 | NL | AS64509 | GET | /cgi-bin/luci/;stok=/locale?form=country&amp;operation=write&amp;country=\$(id) | 932160 | Remote Command Execution: Unix Shell Code Found | 10 | blocked | 403 | 548 | Mozilla/5.0 (compatible; CensysInspect/1.1) |
| W605455 | 2026-05-04T08:13:59Z | 203.0.113.242 | NL | AS64509 | GET | /cgi-bin/luci/;stok=/locale?form=country&amp;operation=write&amp;country=\$(id) | 932160 | Remote Command Execution: Unix Shell Code Found | 10 | blocked | 403 | 548 | Mozilla/5.0 (compatible; CensysInspect/1.1) |
| W605456 | 2026-05-04T08:14:04Z | 203.0.113.242 | NL | AS64509 | GET | /backup.sql | 920440 | URL file extension is restricted by policy | 5 | blocked | 403 | 548 | Mozilla/5.0 (compatible; CensysInspect/1.1) |
| W605457 | 2026-05-04T08:14:07Z | 203.0.113.242 | NL | AS64509 | GET | /api/.env | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | Mozilla/5.0 (compatible; CensysInspect/1.1) |
| W605458 | 2026-05-04T08:14:16Z | 203.0.113.242 | NL | AS64509 | GET | /api/.env | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | Mozilla/5.0 (compatible; CensysInspect/1.1) |
| W605459 | 2026-05-04T08:14:24Z | 203.0.113.242 | NL | AS64509 | GET | /api/.env | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | Mozilla/5.0 (compatible; CensysInspect/1.1) |
| W605460 | 2026-05-04T08:14:33Z | 203.0.113.242 | NL | AS64509 | GET | /.git/config | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | Mozilla/5.0 (compatible; CensysInspect/1.1) |
| W605461 | 2026-05-04T08:14:40Z | 203.0.113.242 | NL | AS64509 | GET | /config.json.old | 920440 | URL file extension is restricted by policy | 5 | blocked | 403 | 548 | Mozilla/5.0 (compatible; CensysInspect/1.1) |
| W605462 | 2026-05-04T08:14:48Z | 203.0.113.242 | NL | AS64509 | HEAD | /index.php?lang=../../../../etc/passwd | 930100 | Path Traversal Attack (/../) | 10 | blocked | 403 | 548 | Mozilla/5.0 (compatible; CensysInspect/1.1) |
| W605463 | 2026-05-04T08:14:52Z | 203.0.113.242 | NL | AS64509 | GET | /.ssh/id\_rsa | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | Mozilla/5.0 (compatible; CensysInspect/1.1) |
| W605464 | 2026-05-04T08:53:00Z | 198.51.100.205 | ID | AS64504 | GET | / | 920350 | Host header is a numeric IP address | 3 | passed | 301 | 162 | Mozilla/5.0 zgrab/0.x |
| W605465 | 2026-05-04T08:53:02Z | 198.51.100.205 | ID | AS64504 | GET | /.aws/credentials | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | Mozilla/5.0 zgrab/0.x |
| W605466 | 2026-05-04T08:53:04Z | 198.51.100.205 | ID | AS64504 | GET | /.aws/credentials | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | Mozilla/5.0 zgrab/0.x |
| W605467 | 2026-05-04T08:53:08Z | 198.51.100.205 | ID | AS64504 | GET | /.aws/credentials | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | Mozilla/5.0 zgrab/0.x |
| W605468 | 2026-05-04T08:53:12Z | 198.51.100.205 | ID | AS64504 | GET | /.env.production | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | Mozilla/5.0 zgrab/0.x |
| W605469 | 2026-05-04T08:53:16Z | 198.51.100.205 | ID | AS64504 | GET | /phpinfo.php.bak | 920440 | URL file extension is restricted by policy | 5 | blocked | 403 | 548 | Mozilla/5.0 zgrab/0.x |
| W605470 | 2026-05-04T08:53:24Z | 198.51.100.205 | ID | AS64504 | GET | /.ssh/id\_rsa | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | Mozilla/5.0 zgrab/0.x |
| W605471 | 2026-05-04T09:36:43Z | 198.51.100.222 | FR | AS64504 | GET | / | 920350 | Host header is a numeric IP address | 3 | passed | 301 | 162 | curl/8.5.0 |
| W605472 | 2026-05-04T09:36:46Z | 198.51.100.222 | FR | AS64504 | GET | /.git/config | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | curl/8.5.0 |
| W605473 | 2026-05-04T09:36:47Z | 198.51.100.222 | FR | AS64504 | GET | /.git/config | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | curl/8.5.0 |
| W605474 | 2026-05-04T09:36:52Z | 198.51.100.222 | FR | AS64504 | GET | /.aws/credentials | 930130 | Restricted File Access Attempt | 5 | blocked | 403 | 548 | curl/8.5.0 |
| W605475 | 2026-05-04T09:37:00Z | 198.51.100.222 | FR | AS64504 | GET | /config.json.old | 920440 | URL file extension is restricted by policy | 5 | blocked | 403 | 548 | curl/8.5.0 |
| W605476 | 2026-05-04T09:37:03Z | 198.51.100.222 | FR | AS64504 | GET | /config.json.old | 920440 | URL file extension is restricted by policy | 5 | blocked | 403 | 548 | curl/8.5.0 |

… (2,347 more rows in the original file)
