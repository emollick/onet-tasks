# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## next-buses-board\_v3.png

[Open the file](inputs/next-buses-board_v3.png) · picture, 189 KB

Picture, 1640 x 1000 pixels (189 KB).

## note\_from\_andrew\_hosting.eml

[Open the file](inputs/note_from_andrew_hosting.eml) · email, 2 KB

```
From: Andrew Choi <andrew.choi@rubidouxstage.com>
To: Peter Rose <peter.rose@rubidouxstage.com>
Cc: Kavita Murphy <kavita.murphy@rubidouxstage.com>
Date: Fri, 02 Oct 2026 11:18:40 -0700
Subject: Next-bus board: how the web box works

Peter,

Kavita asked me to write down what you need to know about the server.

The site is static files behind nginx. Pages are held at the edge for 24
hours, so the HTML of a stop page can be a day old when a rider gets it.

The headers file is attached to Kavita's bundle. It applies to every page
on the site and I'm not going to loosen it, we only just got through the
security review. Your demo page will go on staging, which has the same
headers.

No npm, no packages, no outside CDNs. The box has Python 3.11 with the
standard library and that's all I want to look after.

Where things go:
   /assets/next-bus/     your script and stylesheet
   /data/next-bus/       whatever your build script writes
   /rt/tripupdates.json  the live feed
(Keep those paths easy to change in one place, please, staging is laid
out a bit differently.)

Cron will run your build script at 2:30 every morning. It should read
every zip in the feeds folder and write the data folder, with both folders
given on the command line. If a run fails, yesterday's data has to still
be there in the morning, and I need a non-zero exit so the alert fires.

Live feed: ordinary GTFS-realtime trip updates, as JSON instead of
protobuf. The tracker rewrites the file about every 30 seconds. When the
tracker goes down the last file just stays where it is. It went down for
two hours in August and nobody noticed until Joan did.

Weight: a lot of riders open these pages at Harvill on one bar. Please
keep everything you add to a stop page under 40 KB over the wire,
gzipped. That's script, stylesheet and timetable data together. The live
feed doesn't count.

Browsers: the oldest we still support is Safari on iOS 15.6, which is
about 7% of visits to the stop pages. After that it's Chrome 109 and up.

Andrew
```

## note\_from\_liam\_feeds.eml

[Open the file](inputs/note_from_liam_feeds.eml) · email, 1 KB

```
From: Liam Wang <liam.wang@rubidouxstage.com>
To: Peter Rose <peter.rose@rubidouxstage.com>
Cc: Kavita Murphy <kavita.murphy@rubidouxstage.com>
Date: Thu, 01 Oct 2026 17:06:12 -0700
Subject: Timetable feeds, fall and winter

Hi Peter,

Two GTFS zips for you:

  rsl_gtfs_fall_2026-08-30.zip     what's running now
  rsl_gtfs_winter_2026-11-01.zip   takes over with Sunday November 1
                                   service

They'll both be sitting in the feeds folder. I leave the old one there
until I tidy up in January. I'll drop the spring one in the same way
when it's ready, some time in February.

The winter one is the first out of the new scheduling software so it will
look a little different inside. The numbers on the stop poles haven't
changed, and those are what the stop pages use. Both load clean in our
checker.

The drivers' run sheets are printed from the same export and follow the
GTFS reference to the letter, so what's in the feed is what goes out on
the road, every night of the year.

Circulator: it's run on headway by the supervisor at Vine Street, the
drivers don't carry times for it.

Any trouble opening them, shout.

Liam Wang
Service Planning
```

## pilot\_stops.csv

[Open the file](inputs/pilot_stops.csv) · CSV table, 1 KB

| page\_path | stop\_code | page\_title | routes\_listed | weekly\_visits\_sept |
|---|---|---|---|---|
| /stops/vine-street-station/ | 1000 | Vine Street Station | 1 12 22 41 58 75X 90 | 4120 |
| /stops/main-mission-inn/ | 1042 | Main St &amp; Mission Inn Ave | 1 | 388 |
| /stops/magnolia-adams/ | 2235 | Magnolia Ave &amp; Adams St | 22 | 611 |
| /stops/harvill-harley-knox/ | 4120 | Harvill Ave &amp; Harley Knox Blvd | 41 90 | 2874 |
| /stops/van-buren-trautwein/ | 6408 | Van Buren Blvd &amp; Trautwein Rd | 58 | 97 |
| /stops/ontario-airport-t4/ | 7501 | Ontario Airport Terminal 4 | 75X | 1503 |

## route-90-night-owl\_fall-2026.pdf

[Open the file](inputs/route-90-night-owl_fall-2026.pdf) · PDF, 3 KB

```
90 Night Owl
Downtown Riverside - Moreno Valley Mall - Perris warehouses - Perris Station
Effective August 30, 2026. Runs every night except Labor Day, Thanksgiving and Christmas.
Toward Perris
Vine Street Station
Bay D
Moreno Valley Mall
Perris Blvd &
Nandina Ave
Harvill Ave & Harley
Knox Blvd
Harvill Ave &
Cajalco Expy
Perris Station
9:40 PM
9:58 PM
10:12 PM
10:20 PM
10:25 PM
10:32 PM
10:30 PM
10:48 PM
11:02 PM
11:10 PM
11:15 PM
11:22 PM
11:20 PM
11:38 PM
11:52 PM
12:00 AM
12:05 AM
12:12 AM
12:10 AM
12:28 AM
12:42 AM
12:50 AM
12:55 AM
1:02 AM
12:55 AM
1:13 AM
1:27 AM
1:35 AM
1:40 AM
1:47 AM
1:45 AM
2:03 AM
2:17 AM
2:25 AM
2:30 AM
2:37 AM
Toward Downtown Riverside
Perris Station
Harvill Ave & Harley
Knox Blvd
Perris Blvd &
Nandina Ave
Moreno Valley Mall
Vine Street Station
Bay D
10:00 PM
10:10 PM
10:17 PM
10:32 PM
10:50 PM
10:45 PM
10:55 PM
11:02 PM
11:17 PM
11:35 PM
11:30 PM
11:40 PM
11:47 PM
12:02 AM
12:20 AM
12:15 AM
12:25 AM
12:32 AM
12:47 AM
1:05 AM
1:00 AM
1:10 AM
1:17 AM
1:32 AM
1:50 AM
1:30 AM
1:40 AM
1:47 AM
2:02 AM
2:20 AM
2:00 AM
2:10 AM
2:17 AM
2:32 AM
2:50 AM
3:00 AM
3:10 AM
3:17 AM
3:32 AM
3:50 AM
Times after midnight belong to the night that began the evening before. Please be at the stop five minutes early. Stop
numbers: Harvill Ave & Harley Knox Blvd toward Downtown is 4120, toward Perris is 4121. Moreno Valley Mall
toward Downtown is 4108, toward Perris is 4107.
Customer service (951) 555-0142, daily 5 AM to 10 PM. Form RSL-TT-90 Rev 08/26.
```

## rsl-headers.conf

[Open the file](inputs/rsl-headers.conf) · CONF file, 1 KB

```
# /etc/nginx/snippets/rsl-headers.conf
# www.rubidouxstage.com and staging.rubidouxstage.com
# last change 2026-07-22  A. Choi  (ticket IT-2218, security review)

add_header Content-Security-Policy "default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self'; font-src 'self'; connect-src 'self'; form-action 'self'; base-uri 'none'; frame-ancestors 'none'; require-trusted-types-for 'script'; trusted-types 'none'" always;
add_header X-Content-Type-Options "nosniff" always;
add_header Referrer-Policy "strict-origin-when-cross-origin" always;
add_header Permissions-Policy "geolocation=(), camera=(), microphone=()" always;
add_header Strict-Transport-Security "max-age=31536000" always;

gzip on;
gzip_types text/css application/javascript application/json image/svg+xml;
gzip_min_length 600;

# Cache-Control, by path (map is in http{} block, copied here for reference)
#   /stops/ and all other pages     public, max-age=86400
#   /assets/                        public, max-age=31536000, immutable
#   /data/                          public, max-age=3600
#   /rt/                            no-store
```

## rsl\_gtfs\_fall\_2026-08-30.zip

[Open the file](inputs/rsl_gtfs_fall_2026-08-30.zip) · ZIP archive, 49 KB

```
agency.txt  (169 bytes)
feed_info.txt  (179 bytes)
calendar.txt  (272 bytes)
calendar_dates.txt  (170 bytes)
routes.txt  (415 bytes)
stops.txt  (6,957 bytes)
trips.txt  (26,187 bytes)
stop_times.txt  (364,593 bytes)
shapes.txt  (4,140 bytes)
frequencies.txt  (192 bytes)
booking_rules.txt  (161 bytes)
```

## rsl\_gtfs\_winter\_2026-11-01.zip

[Open the file](inputs/rsl_gtfs_winter_2026-11-01.zip) · ZIP archive, 44 KB

```
agency.txt  (172 bytes)
feed_info.txt  (187 bytes)
calendar.txt  (275 bytes)
calendar_dates.txt  (219 bytes)
routes.txt  (411 bytes)
stops.txt  (6,589 bytes)
trips.txt  (25,483 bytes)
stop_times.txt  (341,179 bytes)
shapes.txt  (4,142 bytes)
frequencies.txt  (195 bytes)
booking_rules.txt  (164 bytes)
```

## site.css

[Open the file](inputs/site.css) · style sheet, 3 KB

```
/* rubidouxstage.com  site.css  v4.2.0  2026-09-14 */
:root {
  --rsl-navy: #1b1f3b;
  --rsl-orange: #f28c28;
  --rsl-sand: #f6f1e7;
  --rsl-line: #d9d2c3;
  --rsl-ink: #23263a;
  --rsl-muted: #6b6f80;
  --rsl-live: #3fae5a;
  --rsl-radius: 6px;
  --rsl-font: "Public Sans", "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
}

*, *::before, *::after { box-sizing: border-box; }
html { font-size: 62.5%; -webkit-text-size-adjust: 100%; }
body { margin: 0; font: 400 1.7rem/1.55 var(--rsl-font); color: var(--rsl-ink); background: #fff; }
a { color: #1a56a0; text-underline-offset: .15em; }
a:focus, button:focus, input:focus { outline: 0; }
img { max-width: 100%; height: auto; }
.wrap { max-width: 112rem; margin: 0 auto; padding: 0 1.6rem; }
.skip { position: absolute; left: -999em; }
.skip:focus { left: 1rem; top: 1rem; background: #fff; padding: 1rem; z-index: 10; }

/* header */
.site-head { background: var(--rsl-navy); color: #fff; }
.site-head .wrap { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; min-height: 6.4rem; }
.site-head a { color: #fff; text-decoration: none; }
.site-head .brand { font-size: 2.2rem; font-weight: 800; letter-spacing: -.01em; }
.site-nav a { display: inline-block; padding: 1rem 1.2rem; font-weight: 600; font-size: 1.5rem; }

/* content */
main { padding: 2.4rem 0 4.8rem; }
main h1 { font-size: 3.2rem; line-height: 1.2; margin: 0 0 .4rem; color: var(--rsl-navy); }
main h2 { font-size: 2.2rem; line-height: 1.25; margin: 3.2rem 0 1.2rem; color: var(--rsl-navy); border-bottom: 3px solid var(--rsl-orange); padding-bottom: .4rem; }
main p { max-width: 68ch; }
main ul { list-style: none; margin: 0 0 1.6rem; padding: 0; }
main ul li { position: relative; padding: .3rem 0 .3rem 2.2rem; }
main ul li::before { content: ""; position: absolute; left: .4rem; top: 1.3rem; width: .8rem; height: .8rem; background: var(--rsl-orange); border-radius: 50%; }
main table { width: 100%; border-collapse: collapse; margin: 0 0 2rem; }
main th { text-align: left; background: var(--rsl-navy); color: #fff; padding: .8rem 1rem; font-size: 1.4rem; }
main td { padding: .8rem 1rem; border-bottom: 1px solid var(--rsl-line); white-space: nowrap; }
button, .button { font: 700 1.5rem/1 var(--rsl-font); background: var(--rsl-navy); color: #fff; border: 0; border-radius: var(--rsl-radius); padding: 1.2rem 1.8rem; cursor: pointer; text-transform: uppercase; }

.stop-grid { display: grid; gap: 3.2rem; grid-template-columns: minmax(0, 1fr); }
.stop-meta { color: var(--rsl-muted); margin: 0 0 2rem; }
.stop-side { background: var(--rsl-sand); border-radius: var(--rsl-radius); padding: 1.6rem 2rem; }
.stop-side h2 { margin-top: 0; border: 0; }
@media (min-width: 860px) { .stop-grid { grid-template-columns: minmax(0, 1fr) 30rem; } }

.site-foot { background: var(--rsl-sand); border-top: 1px solid var(--rsl-line); padding: 2.4rem 0; font-size: 1.4rem; }
```

## stop-page-template.html

[Open the file](inputs/stop-page-template.html) · web page, 2 KB

```
Harvill Ave & Harley Knox Blvd (stop 4120) | Rubidoux Stage Lines 

 Skip to content 

     Rubidoux Stage Lines 
     
       Routes  Fares  Stops  Contact 

     Harvill Ave & Harley Knox Blvd

     Stop 4120 · toward Downtown Riverside · Perris

           See the  printed timetables  for this stop, or call (951) 555-0142.

         Routes at this stop

            41 Moreno Valley - Perris 

            90 Night Owl 

         Fares

            Rider  One way  Day pass 

            Adult  $2.25  $6.00 

            Senior, Medicare, disabled  $1.00  $3.00 

            Student with ID  $1.50  $4.50 

         At this stop

           Shelter and bench

           Lighting until 4 AM

           Wheelchair boarding

   Rubidoux Stage Lines, Riverside, California · Customer service (951) 555-0142, daily 5 AM to 10 PM
```

## tripupdates\_2026-10-30\_2214.json

[Open the file](inputs/tripupdates_2026-10-30_2214.json) · JSON data, 12 KB

```
{
 "header": {
  "gtfsRealtimeVersion": "2.0",
  "incrementality": "FULL_DATASET",
  "timestamp": "1793423640"
 },
 "entity": [
  {
   "id": "TU-1030-41N035",
   "tripUpdate": {
    "trip": {
     "tripId": "41N035",
     "startTime": "22:04:00",
     "startDate": "20261030",
     "routeId": "R41",
     "scheduleRelationship": "SCHEDULED"
    },
    "vehicle": {
     "id": "1418",
     "label": "1418"
    },
    "stopTimeUpdate": [
     {
      "stopSequence": 1,
      "stopId": "RSL00705",
      "departure": {
       "delay": -120,
       "time": "1793422920"
      },
      "scheduleRelationship": "SCHEDULED"
     },
     {
      "stopSequence": 2,
      "stopId": "RSL00677",
      "departure": {
       "delay": -240,
       "time": "1793423520"
      },
      "arrival": {
       "delay": -240,
       "time": "1793423520"
      },
      "scheduleRelationship": "SCHEDULED"
     }
    ],
    "timestamp": "1793423630"
   }
  },
  {
   "id": "TU-1030-90N001",
   "tripUpdate": {
    "trip": {
     "tripId": "90N001",
     "startTime": "22:00:00",
     "startDate": "20261030",
     "routeId": "R90",
     "scheduleRelationship": "SCHEDULED"
    },
    "vehicle": {
     "id": "1702",
     "label": "1702"
    },
    "stopTimeUpdate": [
     {
      "stopSequence": 1,
      "stopId": "RSL00705",
      "departure": {
       "delay": 540,
       "time": "1793423340"
      },
      "scheduleRelationship": "SCHEDULED"
     }
    ],
    "timestamp": "1793423614"
   }
  },
  {
   "id": "TU-1030-90N002",
   "tripUpdate": {
    "trip": {
     "tripId": "90N002",
     "startTime": "22:45:00",
     "startDate": "20261030",
     "routeId": "R90",
     "scheduleRelationship": "CANCELED"
    },
    "timestamp": "1793423634"
   }
  },
  {
   "id": "TU-1030-22W050",
   "tripUpdate": {
    "trip": {
     "tripId": "22W050",
     "startTime": "21:45:00",
     "startDate": "20261030",
     "routeId": "R22",
     "scheduleRelationship": "SCHEDULED"
    },
    "vehicle": {
     "id": "1533",
     "label": "1533"
    },
    "stopTimeUpdate": [
     {
      "stopSequence": 4,
      "stopId": "RSL00313",
      "departure": {
       "delay": 840,
       "time": "1793423400"
      },
      "arrival": {
       "delay": 840,
       "time": "1793423400"
      },
      "scheduleRelationship": "SCHEDULED"
     }
    ],
    "timestamp": "1793423621"
   }
  },
  {
   "id": "TU-1030-22W051",
   "tripUpdate": {
    "trip": {
     "tripId": "22W051",
     "startTime": "22:05:00",
     "startDate": "20261030",
     "routeId": "R22",
     "scheduleRelationship": "SCHEDULED"
    },
    "vehicle": {
     "id": "1527",
     "label": "1527"
    },
    "stopTimeUpdate": [
     {
      "stopSequence": 2,
      "stopId": "RSL00285",
      "departure": {
       "delay": 420
      },
      "arrival": {
       "delay": 420
      },
      "scheduleRelationship": "SCHEDULED"
     },
     {
      "stopSequence": 15,
      "stopId": "RSL00467",
      "departure": {
       "delay": 240,
       "time": "1793425320"
      },
      "arrival": {
       "delay": 240,
       "time": "1793425320"
      },
      "scheduleRelationship": "SCHEDULED"
     }
    ],
    "timestamp": "1793423615"
   }
  },
  {
   "id": "TU-1030-22W052",
   "tripUpdate": {
    "trip": {
     "tripId": "22W052",
     "startTime": "22:25:00",
     "startDate": "20261030",
     "routeId": "R22",
     "scheduleRelationship": "SCHEDULED"
    },
    "vehicle": {
     "id": "1540",
     "label": "1540"
    },
    "stopTimeUpdate": [
     {
      "stopSequence": 1,
      "stopId": "VSS-C",
      "departure": {
       "delay": 300,
       "time": "1793424600"
      },
      "scheduleRelationship": "SCHEDULED"
     },
     {
      "stopSequence": 6,
      "stopId": "RSL00341",
      "scheduleRelationship": "NO_DATA"
     }
    ],
    "timestamp": "1793423618"
   }
  },
  {
   "id": "TU-1030-12E067",
   "tripUpdate": {
    "trip": {
     "tripId": "12E067",
     "startTime": "22:06:00",
     "startDate": "20261030",
     "routeId": "R12",
     "scheduleRelationship": "SCHEDULED"
    },
    "vehicle": {
     "id": "1209",
     "label": "1209"
    },
    "stopTimeUpdate": [
     {
      "stopSequence": 1,
      "stopId": "RSL00131",
      "departure": {
       "delay": 60,
       "time": "1793423220"
      },
      "scheduleRelationship": "SCHEDULED"
     },
     {
      "stopSequence": 5,
      "stopId": "VSS-A",
      "scheduleRelationship": "SKIPPED"
     },
     {
      "stopSequence": 6,
      "stopId": "RSL00187",
      "departure": {
       "delay": 180
      },
      "arrival": {
       "delay": 180
      },
      "scheduleRelationship": "SCHEDULED"
     }
    ],
    "timestamp": "1793423618"
   }
  },
  {
   "id": "TU-1030-12E066",
   "tripUpdate": {
    "trip": {
     "tripId": "12E066",
     "startTime": "21:51:00",
     "startDate": "20261030",
     "routeId": "R12",
     "scheduleRelationship": "SCHEDULED"
    },
    "vehicle": {
     "id": "1211",
     "label": "1211"
    },
    "stopTimeUpdate": [
     {
      "stopSequence": 5,
      "stopId": "VSS-A",
      "departure": {
       "delay": 600,
       "time": "1793423700"
      },
      "arrival": {
       "delay": 600,
       "time": "1793423700"
      },
      "scheduleRelationship": "SCHEDULED"
     }
    ],
    "timestamp": "1793423627"
   }
  },
  {
   "id": "TU-1030-12W065",
   "tripUpdate": {
    "trip": {
     "tripId": "12W065",
     "startTime": "21:50:00",
     "startDate": "20261030",
     "routeId": "R12",
     "scheduleRelationship": "SCHEDULED"
    },
    "vehicle": {
     "id": "1204",
     "label": "1204"
    },
    "stopTimeUpdate": [
     {
      "stopSequence": 6,
      "stopId": "RSL00208",
      "departure": {
       "delay": 0,
       "time": "1793423220"
      },
      "arrival": {
       "delay": 0,
       "time": "1793423220"
      },
      "scheduleRelationship": "SCHEDULED"
     }
    ],
    "timestamp": "1793423616"
   }
  },
  {
   "id": "TU-1030-12W066",
   "tripUpdate": {
    "trip": {
     "tripId": "12W066",
     "startTime": "22:05:00",
     "startDate": "20261030",
     "routeId": "R12",
     "scheduleRelationship": "SCHEDULED"
    },
    "vehicle": {
     "id": "1215",
     "label": "1215"
    },
    "stopTimeUpdate": [
     {
      "stopSequence": 1,
      "stopId": "RSL00278",
      "departure": {
       "delay": 120,
       "time": "1793423220"
      },
      "scheduleRelationship": "SCHEDULED"
     }
    ],
    "timestamp": "1793423625"
   }
  },
  {
   "id": "TU-1030-41S034",
   "tripUpdate": {
    "trip": {
     "tripId": "41S034",
     "startTime": "21:15:00",
     "startDate": "20261030",
     "routeId": "R41",
     "scheduleRelationship": "SCHEDULED"
    },
    "vehicle": {
     "id": "1409",
     "label": "1409"
    },
    "stopTimeUpdate": [
     {
      "stopSequence": 8,
      "stopId": "RSL00635",
      "departure": {
       "delay": 180
      },
      "arrival": {
       "delay": 180
      },
      "scheduleRelationship": "SCHEDULED"
     }
    ],
    "timestamp": "1793423622"
   }
  },
  {
   "id": "TU-1030-41S035",
   "tripUpdate": {
    "trip": {
     "tripId": "41S035",
     "startTime": "21:45:00",
     "startDate": "20261030",
     "routeId": "R41",
     "scheduleRelationship": "SCHEDULED"
    },
    "vehicle": {
     "id": "1422",
     "label": "1422"
    },
    "stopTimeUpdate": [
     {
      "stopSequence": 5,
      "stopId": "RSL00593",
      "departure": {
       "delay": 60,
       "time": "1793423460"
      },
      "arrival": {
       "delay": 60,
       "time": "1793423460"
      },
      "scheduleRelationship": "SCHEDULED"
     }
    ],
    "timestamp": "1793423618"
   }
  },
  {
   "id": "TU-1030-41N034",
   "tripUpdate": {
    "trip": {
     "tripId": "41N034",
     "startTime": "21:34:00",
     "startDate": "20261030",
     "routeId": "R41",
     "scheduleRelationship": "SCHEDULED"
    },
    "vehicle": {
     "id": "1403",
     "label": "1403"
    },
    "stopTimeUpdate": [
     {
      "stopSequence": 6,
      "stopId": "RSL00628",
      "departure": {
       "delay": 240,
       "time": "1793423160"
      },
      "arrival": {
       "delay": 240,
       "time": "1793423160"
      },
      "scheduleRelationship": "SCHEDULED"
     }
    ],
    "timestamp": "1793423627"
   }
  },
  {
   "id": "TU-1030-22E050",
   "tripUpdate": {
    "trip": {
     "tripId": "22E050",
     "startTime": "21:20:00",
     "startDate": "20261030",
     "routeId": "R22",
     "scheduleRelationship": "SCHEDULED"
    },
    "vehicle": {
     "id": "1519",
     "label": "1519"
    },
    "stopTimeUpdate": [
     {
      "stopSequence": 16,
      "stopId": "RSL00334",
      "departure": {
       "delay": 120
      },
      "arrival": {
       "delay": 120
      },
      "scheduleRelationship": "SCHEDULED"
     }
    ],
    "timestamp": "1793423628"
   }
  },
  {
   "id": "TU-1030-22E051",
   "tripUpdate": {
    "trip": {
     "tripId": "22E051",
     "startTime": "21:40:00",
     "startDate": "20261030",
     "routeId": "R22",
     "scheduleRelationship": "SCHEDULED"
    },
    "vehicle": {
     "id": "1522",
     "label": "1522"
    },
    "stopTimeUpdate": [
     {
      "stopSequence": 8,
      "stopId": "RSL00446",
      "departure": {
       "delay": 60
      },
      "arrival": {
       "delay": 60
      },
      "scheduleRelationship": "SCHEDULED"
     }
    ],
    "timestamp": "1793423621"
   }
  },
  {
   "id": "TU-1030-22E052",
   "tripUpdate": {
    "trip": {
     "tripId": "22E052",
     "startTime": "22:00:00",
     "startDate": "20261030",
     "routeId": "R22",
     "scheduleRelationship": "SCHEDULED"
    },
    "vehicle": {
     "id": "1530",
     "label": "1530"
    },
    "stopTimeUpdate": [
     {
      "stopSequence": 3,
      "stopId": "RSL00516",
      "departure": {
       "delay": 0
      },
      "arrival": {
       "delay": 0
      },
      "scheduleRelationship": "SCHEDULED"
     }
    ],
    "timestamp": "1793423628"
   }
  },
  {
   "id": "TU-1030-75XI017",
   "tripUpdate": {
    "trip": {
     "tripId": "75XI017",
     "startTime": "21:45:00",
     "startDate": "20261030",
     "routeId": "R75X",
     "scheduleRelationship": "SCHEDULED"
    },
    "vehicle": {
     "id": "2104",
     "label": "2104"
    },
    "stopTimeUpdate": [
     {
      "stopSequence": 2,
      "stopId": "RSL00768",
      "departure": {
       "delay": 300,
       "time": "1793422500"
      },
      "arrival": {
       "delay": 300,
       "time": "1793422500"
      },
      "scheduleRelationship": "SCHEDULED"
     }
    ],
    "timestamp": "1793423625"
   }
  },
  {
   "id": "TU-1030-75XO018",
   "tripUpdate": {
    "trip": {
     "tripId": "75XO018",
     "startTime": "21:30:00",
     "startDate": "20261030",
     "routeId": "R75X",
     "scheduleRelationship": "SCHEDULED"
    },
    "vehicle": {
     "id": "2101",
     "label": "2101"
    },
    "stopTimeUpdate": [
     {
      "stopSequence": 2,
      "stopId": "RSL00754",
      "departure": {
       "delay": 60,
       "time": "1793421360"
      },
      "arrival": {
       "delay": 60,
       "time": "1793421360"
      },
      "scheduleRelationship": "SCHEDULED"
     },
     {
      "stopSequence": 3,
      "stopId": "RSL00768",
      "departure": {
       "delay": -60,
       "time": "1793423220"
      },
      "arrival": {
       "delay": -60,
       "time": "1793423220"
      },
      "scheduleRelationship": "SCHEDULED"
     }
    ],
    "timestamp": "1793423634"
   }
  },
  {
   "id": "TU-1030-90S001",
   "tripUpdate": {
    "trip": {
     "tripId": "90S001",
     "startTime": "21:40:00",
     "startDate": "20261030",
     "routeId": "R90",
     "scheduleRelationship": "SCHEDULED"
    },
    "vehicle": {
     "id": "1705",
     "label": "1705"
    },
    "stopTimeUpdate": [
     {
      "stopSequence": 2,
      "stopId": "RSL00593",
      "departure": {
       "delay": 120,
       "time": "1793422800"
      },
      "arrival": {
       "delay": 120,
       "time": "1793422800"
      },

… (the rest is in the original file)
```

## tripupdates\_2026-11-01\_0112.json

[Open the file](inputs/tripupdates_2026-11-01_0112.json) · JSON data, 4 KB

```
{
 "header": {
  "gtfsRealtimeVersion": "2.0",
  "incrementality": "FULL_DATASET",
  "timestamp": "1793520720"
 },
 "entity": [
  {
   "id": "TU-1031-90N004",
   "tripUpdate": {
    "trip": {
     "tripId": "90N004",
     "startTime": "24:15:00",
     "startDate": "20261031",
     "routeId": "R90",
     "scheduleRelationship": "SCHEDULED"
    },
    "vehicle": {
     "id": "1702",
     "label": "1702"
    },
    "stopTimeUpdate": [
     {
      "stopSequence": 4,
      "stopId": "RSL00600",
      "departure": {
       "delay": 60,
       "time": "1793519280"
      },
      "arrival": {
       "delay": 60,
       "time": "1793519280"
      },
      "scheduleRelationship": "SCHEDULED"
     }
    ],
    "timestamp": "1793520712"
   }
  },
  {
   "id": "TU-1031-90N005",
   "tripUpdate": {
    "trip": {
     "tripId": "90N005",
     "startTime": "25:00:00",
     "startDate": "20261031",
     "routeId": "R90",
     "scheduleRelationship": "SCHEDULED"
    },
    "vehicle": {
     "id": "1705",
     "label": "1705"
    },
    "stopTimeUpdate": [
     {
      "stopSequence": 1,
      "stopId": "RSL00705",
      "departure": {
       "delay": 360,
       "time": "1793520360"
      },
      "scheduleRelationship": "SCHEDULED"
     }
    ],
    "timestamp": "1793520715"
   }
  },
  {
   "id": "TU-1031-90N007",
   "tripUpdate": {
    "trip": {
     "tripId": "90N007",
     "startTime": "26:00:00",
     "startDate": "20261031",
     "routeId": "R90",
     "scheduleRelationship": "SCHEDULED"
    },
    "vehicle": {
     "id": "1709",
     "label": "1709"
    },
    "stopTimeUpdate": [
     {
      "stopSequence": 1,
      "stopId": "RSL00705",
      "departure": {
       "delay": 120,
       "time": "1793523720"
      },
      "scheduleRelationship": "SCHEDULED"
     }
    ],
    "timestamp": "1793520695"
   }
  },
  {
   "id": "TU-1031-90S005",
   "tripUpdate": {
    "trip": {
     "tripId": "90S005",
     "startTime": "24:55:00",
     "startDate": "20261031",
     "routeId": "R90",
     "scheduleRelationship": "SCHEDULED"
    },
    "vehicle": {
     "id": "1711",
     "label": "1711"
    },
    "stopTimeUpdate": [
     {
      "stopSequence": 1,
      "stopId": "VSS-D",
      "departure": {
       "delay": 60,
       "time": "1793519760"
      },
      "scheduleRelationship": "SCHEDULED"
     }
    ],
    "timestamp": "1793520696"
   }
  },
  {
   "id": "TU-1031-90S004",
   "tripUpdate": {
    "trip": {
     "tripId": "90S004",
     "startTime": "24:10:00",
     "startDate": "20261031",
     "routeId": "R90",
     "scheduleRelationship": "SCHEDULED"
    },
    "vehicle": {
     "id": "1709",
     "label": "1709"
    },
    "stopTimeUpdate": [
     {
      "stopSequence": 5,
      "stopId": "RSL00691",
      "departure": {
       "delay": 180,
       "time": "1793519880"
      },
      "arrival": {
       "delay": 180,
       "time": "1793519880"
      },
      "scheduleRelationship": "SCHEDULED"
     }
    ],
    "timestamp": "1793520704"
   }
  },
  {
   "id": "TU-1031-75XI020",
   "tripUpdate": {
    "trip": {
     "tripId": "75XI020",
     "startTime": "24:45:00",
     "startDate": "20261031",
     "routeId": "R75X",
     "scheduleRelationship": "SCHEDULED"
    },
    "vehicle": {
     "id": "2104",
     "label": "2104"
    },
    "stopTimeUpdate": [
     {
      "stopSequence": 2,
      "stopId": "RSL00768",
      "departure": {
       "delay": 0,
       "time": "1793519400"
      },
      "arrival": {
       "delay": 0,
       "time": "1793519400"
      },
      "scheduleRelationship": "SCHEDULED"
     }
    ],
    "timestamp": "1793520705"
   }
  },
  {
   "id": "TU-1101-90N007",
   "tripUpdate": {
    "trip": {
     "tripId": "90N007",
     "startTime": "27:00:00",
     "startDate": "20261101",
     "routeId": "90",
     "scheduleRelationship": "CANCELED"
    },
    "timestamp": "1793520702"
   }
  }
 ]
}
```
