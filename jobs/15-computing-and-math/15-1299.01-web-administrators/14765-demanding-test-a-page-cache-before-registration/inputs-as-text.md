# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## acceptance\_schedule\_NSH-HRS-2026-09.docx

[Open the file](inputs/acceptance_schedule_NSH-HRS-2026-09.docx) · Word document, 39 KB

Reference NSH-HRS-2026-09. Agreed 21 September 2026 between Nokomis School of Handcraft (the School) and Headrace Registration Services (Headrace). Attached to the hosting agreement of 1 February 2024 as Schedule D.

#### 1. Background

On Tuesday 11 August 2026 the fall catalogue opened at 10:00 a.m. and the registration site refused most requests for about ten minutes. The School lost registrations, and the registrar's desk took 212 telephone calls before noon.

Headrace has since moved the site to a larger server. The School has also asked for a page cache, so that repeat views of the same page do not each need work from the application. The School's Finance Committee has identified Stillroom, from Quarry Hill Software of Duluth, as a candidate. A site licence costs \$1,140 a year.

The winter catalogue opens at 10:00 a.m. on Tuesday 10 November 2026. It has 168 classes; the fall catalogue had 140. The announcement goes to the same mailing list.

#### 2. Requirements

Stillroom may go into service on the registration site only if it meets the following.

| **No.** | **Subject**        | **Requirement**                                                                                                                                                                                                                                                   |
|---------|--------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A1      | Privacy            | No visitor is shown anything that belongs to another visitor: member number, basket, signed-in state or anything else.                                                                                                                                            |
| A2      | Seats left         | While the application is running, a seats-left figure on a visitor's screen is no more than 60 seconds behind the registration records when the visitor opens the page. This applies wherever on the site seats are shown.                                        |
| A3      | Load               | With the traffic of 11 August 2026 (the opening log, 9:30 to 10:45 a.m.) played through Stillroom at its recorded times, the application receives no more than 800 requests in any clock minute. Every request the application receives counts, of whatever kind. |
| A4      | Language           | Every visitor gets the page in the language the site would have chosen without Stillroom.                                                                                                                                                                         |
| A5      | Price              | Every visitor sees the price that applies to that visitor: standard, member or partner.                                                                                                                                                                           |
| A6      | Opening            | The catalogue opens at 10:00:00. From 10:01:00 no visitor is told that a class in the catalogue is missing or that registration has not opened.                                                                                                                   |
| A7      | Registration       | A visitor can complete a registration starting from a class page, whether new or returning, signed in or not.                                                                                                                                                     |
| A8      | Corrections        | When staff publish a change, every visitor who opens an affected page two minutes later sees the change. This includes visitors who had opened the page earlier in the day.                                                                                       |
| A9      | Application outage | If the application stops answering, the home page, class list and class pages that visitors have been using stay available for at least 15 minutes. A2 does not apply during an outage.                                                                           |
| A10     | Continuity         | If any one Stillroom process stops, visitors continue to be served.                                                                                                                                                                                               |
| A11     | Fit                | Stillroom runs on the present server, as described in Headrace's site notes, with no other software to buy or install.                                                                                                                                            |

#### 3. Testing

Headrace carries out the testing and reports to the School in writing. Testing uses the site replica and does not touch the live site. The report states the result for each requirement and recommends whether Stillroom should go into service for the winter opening.

Headrace may choose the Stillroom settings and the settings of the site itself. It may not change the site's program code or Stillroom's before the winter opening.

#### 4. Waiver

The School may waive a requirement by resolution of its Board. A request for a waiver is to state what visitors would experience and how many are likely to be affected.

#### 5. Timetable

| **Date**                             | **Event**                                              |
|--------------------------------------|--------------------------------------------------------|
| Tuesday 20 October 2026              | Report due at the School                               |
| Thursday 22 October 2026             | Board meeting; decision on Stillroom and any waiver    |
| Monday 2 November 2026               | No further changes to the site until after the opening |
| Tuesday 10 November 2026, 10:00 a.m. | Winter catalogue opens                                 |

For the School: Christine Gardner, Treasurer  
For Headrace: Ashley Reynolds, Principal

## headrace\_site\_notes\_nokomis.docx

[Open the file](inputs/headrace_site_notes_nokomis.docx) · Word document, 39 KB

Headrace Registration Services, 2 October 2026. Noah Watkins (servers), Deepa Medina (application). Questions about production: noah@headrace-reg.com, deepa@headrace-reg.com.

#### 1. Server

One virtual server, 4 cores, 8 GB, Debian 12, Python 3.11, nginx 1.26. nginx ends TLS, serves /static/ from disk and passes everything else to the application on port 8000. Static files are not logged. The nginx file is nokomis.conf.

The server was replaced on 5 September. The old one began refusing work at about 520 requests a minute. The new one held 900 a minute in a 30-minute trial with the fall catalogue; we did not try higher.

Stillroom would run on the same server between nginx and the application, listening on port 8088, as a systemd service under its own account with 4 workers. /var/lib/stillroom exists and belongs to that account. The disk has 61 GB free.

#### 2. Pages

| **Address**                                                  | **What it is**                                                                     |
|--------------------------------------------------------------|------------------------------------------------------------------------------------|
| /                                                            | Home. After opening, the eight classes most in demand                              |
| /classes                                                     | Class list, 20 to a page. Takes studio and page                                    |
| /classes/NNNN                                                | One class, with the registration form                                              |
| /studios/NAME                                                | One studio and its classes. Nine studios                                           |
| /visit, /policies, /scholarships, /about, /gift-certificates | Information pages. Staff post notices here, weather closings on /visit most of all |
| /cart, /checkout, /account                                   | Basket, payment, member account                                                    |
| /register, /api/form-token                                   | Form target and form token (section 5)                                             |

Class pages for a new catalogue answer 404 until it opens. They appear by themselves at the opening time held in the catalogue; nobody publishes them, so no publish hook is sent. The mailing list message goes out about 15 minutes before the opening and links to individual classes.

Seats left comes from a snapshot table that the application rebuilds from the registration records every 15 seconds. The "Seats as of" line on the page is the time of the snapshot.

#### 3. Cookies

| **Cookie** | **Set when**                                                                          | **Holds**                                          |
|------------|---------------------------------------------------------------------------------------|----------------------------------------------------|
| nsh_sid    | A class page with a form is first opened                                              | Visitor number; ties the form token to the browser |
| nsh_auth   | Member signs in; cleared at sign-out                                                  | Member number                                      |
| nsh_tier   | Member signs in; kept for a year after sign-out so that members still see their price | member                                             |
| nsh_lang   | Visitor picks a language in the page footer                                           | en, es, so or hmn                                  |
| nsh_cart   | First class goes into the basket                                                      | Number of classes in the basket                    |

#### 4. Languages and addresses

Four editions: English, Spanish, Somali and Hmong. The visitor's own choice comes first, then the browser's Accept-Language header, then English.

Links from the mailing list carry mc_cid (the campaign) and mc_eid (the recipient). Social posts and advertisements add utm\_ tags, fbclid or gclid. The public libraries and the park board give their patrons links that carry ref with a partner code, and the site then shows the partner price. Other posts also use ref, as a label only.

#### 5. Settings in site_settings.json

[TABLE]

Deepa can change any of these in a few minutes. The on_submit setting has been in use on two of our other sites since spring.

#### 6. The opening log

opening_2026-08-11.log.gz covers 9:30 to 10:45 a.m. Central time on 11 August, 20,600 requests. The fields are in the log_format line of nokomis.conf; a hyphen means the field was empty. Times are in seconds since 1970. Form contents are not logged. The site ran with form_token = inline.

The old server refused 8,264 of the requests, nearly all between 9:57 and 10:06 (status 502, 503 or 504). Our own monitor is the line that asks for /classes by HEAD every 30 seconds.

#### 7. Replica

nokomis_site_replica.zip is the site's page logic with the fall catalogue. It can be run on a port or called directly from a script, and will accept a clock, so the morning of 11 August can be played at any speed. Stillroom can be called the same way (manual, section 9).

## nokomis.conf

[Open the file](inputs/nokomis.conf) · CONF file, 2 KB

```
# /etc/nginx/sites-available/nokomis.conf
# register.nokomishandcraft.org            Headrace Registration Services
# nw 2026-03-11  http2, new certificate paths
# nw 2026-08-10  opening log switched on for the fall catalogue
# nw 2026-09-30  stillroom upstream added, not in use yet

upstream nokomis_app {
    server 127.0.0.1:8000 max_fails=0;
    keepalive 16;
}

upstream stillroom {
    server 127.0.0.1:8088 max_fails=0;
}

# Opening log. $visitor_key is a salted hash of the address. Cookie values are
# swapped for stand-ins before the file leaves this server.
log_format opening '$msec $visitor_key $request_method $request_uri $status '
                   '$request_time "$http_accept_language" $cookie_nsh_sid '
                   '$cookie_nsh_auth $cookie_nsh_tier $cookie_nsh_lang '
                   '$cookie_nsh_cart "$http_user_agent"';

server {
    listen 443 ssl;
    http2 on;
    server_name register.nokomishandcraft.org;

    ssl_certificate     /etc/letsencrypt/live/register.nokomishandcraft.org/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/register.nokomishandcraft.org/privkey.pem;

    access_log /var/log/nginx/nokomis-opening.log opening;
    error_log  /var/log/nginx/nokomis-error.log warn;

    client_max_body_size 4m;
    gzip on;
    gzip_types text/css application/javascript application/json image/svg+xml;

    location /static/ {
        root /srv/nokomis;
        access_log off;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }

    location /_staff/ {
        allow 127.0.0.1;
        deny all;
        proxy_pass http://nokomis_app;
    }

    location / {
        proxy_pass http://nokomis_app;        # becomes http://stillroom if accepted
        proxy_http_version 1.1;
        proxy_set_header Connection "";
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-For $remote_addr;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_read_timeout 60s;
    }
}

server {
    listen 80;
    server_name register.nokomishandcraft.org;
    return 301 https://$host$request_uri;
}
```

## nokomis\_site\_replica.zip

[Open the file](inputs/nokomis_site_replica.zip) · ZIP archive, 11 KB

```
site_replica/README.txt  (957 bytes)
site_replica/app.py  (16,282 bytes)
site_replica/catalogue.json  (30,357 bytes)
site_replica/serve.py  (1,795 bytes)
site_replica/site_settings.json  (193 bytes)
```

## opening\_2026-08-11.log.gz

[Open the file](inputs/opening_2026-08-11.log.gz) · GZ file, 467 KB

GZ file (467 KB).

## quarry\_hill\_letter\_2026-09-29.pdf

[Open the file](inputs/quarry_hill_letter_2026-09-29.pdf) · PDF, 35 KB

```
Quarry Hill Software   QHS-EV-2026-0417
1
Quarry Hill Software
214 Canal Park Row, Duluth, Minnesota
29 September 2026
Ms. Ashley Reynolds
Headrace Registration Services
Minneapolis, Minnesota
Stillroom 2.4.1 for the Nokomis registration site. Evaluation QHS-EV-2026-0417
Dear Ms. Reynolds,
Thank you for sending the site replica, the opening log and the School's schedule. We have prepared a
configuration for the registration site, enclosed as stillroom.ini, and have run it here against your material.
The evaluation copy is the complete product and is licensed to you until 30 November.
Our results follow.
Item
Result
Application load
Busiest minute of 11 August: 455 requests reached the application,
against 2,836 in the log
Share of requests answered from the
store
79 percent over the whole log
Account, basket and checkout
Always passed to the application
Seats left
Class pages are kept for 120 seconds, plus 30 seconds of grace
Languages
English, Spanish, Somali and Hmong are kept apart
Publish hook
The PURGE request removes the page; the next request fetches the new
one
Application stopped
Home page, class list and class pages were served for 30 minutes
Installation check
14 checks, none failed
We ran the log on a bench machine with one worker process. Your server will run four, which adds
continuity if a process stops.
We can shorten the 120 seconds if the School prefers. The load will rise somewhat. In our view the
enclosed settings are ready for service on 10 November, and fourteen other Minnesota and Wisconsin
sites use settings very like them.
Caleb Parker on our support desk knows the configuration and will take any questions at 218-555-0146.
Yours sincerely,
Jerry Dubois
Customer Engineering
```

## stillroom-2.4.1.zip

[Open the file](inputs/stillroom-2.4.1.zip) · ZIP archive, 13 KB

```
stillroom-2.4.1/CHANGELOG.txt  (612 bytes)
stillroom-2.4.1/LICENSE.txt  (422 bytes)
stillroom-2.4.1/README.txt  (593 bytes)
stillroom-2.4.1/stillroom/__init__.py  (252 bytes)
stillroom-2.4.1/stillroom/__main__.py  (1,069 bytes)
stillroom-2.4.1/stillroom/config.py  (5,009 bytes)
stillroom-2.4.1/stillroom/engine.py  (8,143 bytes)
stillroom-2.4.1/stillroom/http.py  (2,208 bytes)
stillroom-2.4.1/stillroom/keys.py  (1,237 bytes)
stillroom-2.4.1/stillroom/language.py  (665 bytes)
stillroom-2.4.1/stillroom/selftest.py  (2,794 bytes)
stillroom-2.4.1/stillroom/server.py  (3,417 bytes)
stillroom-2.4.1/stillroom/store.py  (4,945 bytes)
```

## stillroom.ini

[Open the file](inputs/stillroom.ini) · INI file, 1 KB

```
; Stillroom 2.4.1
; Nokomis School of Handcraft, registration site
; Prepared by Quarry Hill Software for Headrace Registration Services, 29 September 2026

[server]
listen = 127.0.0.1:8088
origin = http://127.0.0.1:8000
workers = 4
origin_timeout = 30

[cache]
store = memory
max_entries = 5000
default_ttl = 300
grace = 30
ttl_jitter = 10
negative_ttl = 600
stale_if_error = 1800
strip_set_cookie = yes
browser_ttl = pass

[key]
languages = en, es, so, hmn
ignore_query = mc_cid

[bypass]
paths = /cart*, /checkout*, /account*, /register, /api/*
cookies = session*, auth*, wordpress_logged_in*

[rule:/]
ttl = 300

[rule:/classes*]
ttl = 120

[rule:/studios/*]
ttl = 600
```

## stillroom\_administrators\_manual\_2.4.pdf

[Open the file](inputs/stillroom_administrators_manual_2.4.pdf) · PDF, 60 KB

```
--- page 1 of 5 ---
Stillroom 2.4 Administrator's Manual
1
Stillroom
Administrator's Manual, version 2.4
Quarry Hill Software, Duluth, Minnesota. Revised August 2026.
1. What Stillroom does
Stillroom sits between a web server and an application. When a page is asked for, it looks for a stored copy.
If there is one, and it is still fresh, Stillroom sends it. If not, Stillroom asks the application (called the origin
in this manual), sends the answer and keeps a copy.
Every answer carries an X-Stillroom header that says what happened:
Value
Meaning
HIT
A fresh stored copy was sent
MISS
The page was fetched from the origin
STALE
A copy past its lifetime was sent during grace, and a new one was fetched
STALE-ERROR
The origin failed and an old copy was sent
BYPASS
The store was not consulted
ERROR
The origin failed and there was nothing to send
Stored answers also carry X-Stillroom-Age, the number of seconds since the copy was made. Only GET and
HEAD requests are answered from the store. Everything else goes to the origin.
2. Installing
Unpack the archive and run the check. Python 3.8 or later is needed and nothing else.
python3 -m stillroom selftest
python3 -m stillroom check-config --config stillroom.ini
python3 -m stillroom serve --config stillroom.ini
Stillroom reads its settings once, at start. Restart it after a change. A setting it does not know stops it from
starting.

--- page 2 of 5 ---
Stillroom 2.4 Administrator's Manual
2
3. Server settings
[server]
Setting
Default
Meaning
listen
127.0.0.1:8088
Address and port
origin
http://127.0.0.1:8000
The application
workers
4
Number of worker processes. Each takes requests from the
same port, and the operating system shares them out. If a
worker exits, another is started in its place. With workers =
1 there is a single process and nothing to restart it.
origin_timeout
30
Seconds to wait for the origin
One worker answers several hundred stored pages a second on ordinary hardware. More workers give
continuity rather than speed.
4. Where pages are stored
[cache] store, store_path, max_entries
memory (default). Pages are kept in the memory of the worker that fetched them. This is the fastest store
and needs no disk. When max_entries is reached, the page used least recently is dropped. Pages are lost at
restart.
shared. Pages are kept in one SQLite file, named by store_path, which every worker on the host opens. An
entry that is found to be past its lifetime and grace is removed from the file at that point. When
max_entries is reached, the entries nearest their end are dropped. Pages survive a restart.
max_entries is 5000 unless set. In the memory store it applies to each worker.

--- page 3 of 5 ---
Stillroom 2.4 Administrator's Manual
3
5. How long pages are kept
[cache] and [rule:...]
Setting
Default
Meaning
default_ttl
300
Lifetime of a page when no rule matches and the origin gives none
grace
30
After a page reaches the end of its lifetime it can still be sent for this many
seconds while a new copy is fetched. Applies to every stored entry.
ttl_jitter
10
Lengthens each lifetime by up to this percentage, so that pages stored
together do not all expire together. 0 turns it off.
negative_ttl
600
Lifetime of a 404 or 410 answer
stale_if_error
1800
If the origin fails or answers with a 5xx status, a stored copy can be sent for this
many seconds after grace has ended
strip_set_cookie
yes
yes: an answer that sets a cookie is stored without the cookie. no: an answer
that sets a cookie is not stored.
browser_ttl
pass
pass: the visitor's browser receives the Cache-Control header the origin sent. A
number: the browser is told it may reuse the page for that many seconds. 0
makes the browser ask every time.
A rule sets the lifetime for addresses that match a pattern. An asterisk matches anything. The first rule that
matches is used.
[rule:/news/*]
ttl = 60
The lifetime of a 200 answer is worked out in this order: the first rule that matches; then s-maxage or
max-age from the origin; then default_ttl. Without a rule, answers marked private, no-store or no-cache
are not stored. A rule takes the place of the origin's Cache-Control header altogether. Redirects and other
statuses are never stored.
browser_ttl applies to stored pages only. Answers that bypass the store keep the origin's headers.
6. Telling pages apart
[key]
A stored page is found by its key: the path, the query string, the language and any cookies you name. Two
requests with the same key get the same page. Vary headers from the origin are not used; say here what
the page depends on.
Setting
Default
Meaning
languages
empty
The site's languages, default first. The Accept-Language header is
reduced to the first language listed in it that the site has. If empty, the
whole header goes into the key as it was sent.
language_aliases
empty
Other names for a language, as pairs: nb:no, nn:no
forward_language
original
What the origin receives when a page is fetched. original: the visitor's
header. normalized: the reduced language.

--- page 4 of 5 ---
Stillroom 2.4 Administrator's Manual
4
Setting
Default
Meaning
cookies
empty
Cookies whose values go into the key
ignore_query
empty
Query parameters left out of the key. An asterisk matches anything.
builtin_ignore_query
yes
Also leave out the parameters on Stillroom's own list: utm_*, gclid,
fbclid, msclkid and ref
The origin always receives the query string and the cookies as the visitor sent them. Parameters are sorted
in the key, so their order does not matter.
7. Going around the store
[bypass]
paths lists address patterns, and cookies lists cookie name patterns. A request that matches any of them
goes straight to the origin and the answer is not stored. Use it for signed-in visitors and for pages that are
different for everyone.
[bypass]
paths = /basket*, /my/*
cookies = session*, auth*
8. Removing a page early
Send a request with the method PURGE to a worker's port. Allow this only from the host itself.
curl -X PURGE http://127.0.0.1:8088/news/42
curl -X PURGE "http://127.0.0.1:8088/news/*"
The first form removes one entry; its key is made from the PURGE request in the same way as for a GET.
The second form removes every entry whose address begins with the text before the asterisk. The reply
gives the number removed.
9. Using Stillroom from a script
An Engine is the part of a worker that makes the decisions. It can be created without the server, given any
function as its origin and any function as its clock. This is how we test it ourselves. Each worker process has
one Engine of its own.
from stillroom import Engine, Request, Response, load_config
now = [0.0]
def origin(request):
    return Response(200, [("Cache-Control", "max-age=60")], "hello")
engine = Engine(load_config("stillroom.ini"), origin, clock=lambda: now[0])
reply = engine.handle(Request("GET", "/", {"Accept-Language": "en"}))
print(reply.status, reply.get("X-Stillroom"), reply.body)
In this mode a page in grace is refreshed before handle() returns. In the server it is refreshed in the
background.

--- page 5 of 5 ---
Stillroom 2.4 Administrator's Manual
5
10. Several fetches at once
When many visitors ask for a page that is not stored, one request goes to the origin and the others wait for
it. With the memory store this holds within a worker. With the shared store it holds across all of them.
11. Support
Caleb Parker, support desk, Monday to Friday, 8 a.m. to 5 p.m. Central, 218-555-0146.
```
