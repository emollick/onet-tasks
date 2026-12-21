# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## redbanks-site-note.pdf

[Open the file](output/redbanks-site-note.pdf) · PDF, 31 KB

```
For Linda Wagner
Thursday, March 19, 2026
New passenger website: the calls, and what I need
The site is finished and ready for Lars on Monday. The one thing to settle first is Casco, at the top of the questions below.
The home page
Times come first. Evelyn’s picture and words sit beside them. Charters have their own section below, plus a quote button at
the foot of every page. There is no slideshow.
The charter page isn’t really the most visited. Of its 49,738 views, 47,335 lasted zero seconds. Almost all came from
Ashburn, Boardman and Council Bluffs, where the big data centers are. That’s automated traffic. Real views were 2,403,
fifteenth on the site.
People come for times. Timetables and stop pages are 59% of real views. On Guadalupe’s sheet 100 of 204 calls are
about times and 13 are about charters. Eight in ten views are on a phone.
Pamela’s form works, with a catch. The new host can’t send mail and blocks outside form services. The form writes the
request as an email to charters@ in the customer’s own mail app, and they press send. For one that sends by itself we’d
need a different hosting plan, or a link to an outside form page.
Other calls
Nobody has to touch it. Timetables change over on March 29 and May 22, fares on April 1. Holidays and the 3rd Avenue
closure come and go by date. After September 7 it tells people to call.
Escanaba and Ford River show both clocks. Luis’s times are Central and those towns are on Eastern. That explains the
“hour late” calls.
Marilyn’s connections table is winter only. I checked it against Luis’s file and made a new one from March 30. Only one of
her six connections survives unchanged.
Marilyn’s copy says every Route 10 coach stops at the Medical Center. The late campus coaches don’t, so I added that. I
also left out one line in her lift paragraph that was a note to me.
Each route prints on one black-and-white sheet. Every stop-sign sticker, the ticket-folder and visitor-guide addresses and
the hospital’s bookmark go to the right page.
Route numbers 20 and 30 are dark, not white. White can’t be read on the yellow or the teal. The paint colors are
unchanged.
What I need before it goes live
Linda
Is Casco meant to lose its stop? From March 29 no coach in Luis’s file stops there and Lorraine’s new fares
leave it out. Luis’s email says only that the run is six minutes shorter. Guadalupe took a call on March 2
from someone who rides from Casco to Green Bay every day. The site says the last coaches are March 28.
If that’s a mistake, the site needs fixing before the 29th.
Please read three things I wrote: the privacy lines (Contact), the rule that we don’t carry people between
Green Bay stops, and “for a coach before 7:15 am, call the day before” (both How to ride).
Luis (or
Guadalupe,
while he’s
away)
Is there a lift landing at the temporary stop on 4th Avenue? Until I hear, the site says to call first.
Do Suamico and Bonduel have lift landings? His file leaves them blank, so the site says “not checked yet.”
Is the lost evening connection intended? Appleton now arrives at 5:08 pm and the Route 20 coach leaves
at 5:15. We tell people to allow ten minutes.
Marilyn
Please read the Accessibility page once. Her policy wording is otherwise as she wrote it.
Lars
The zip has a hidden file, .htaccess. It has to go up with the rest, or the stop-sign stickers stop working. I
tested on a copy of his setup, not the real server. Could he load it on the test address before Monday and
open /stop.php?id=2022 there? It should show the downtown Sturgeon Bay stop.
After launch
Fall pages must be up by Tuesday, September 8, so I need Luis’s fall file by mid-August. The new host also
blocks Google’s visitor counter, so there won’t be a visitor report.
```

## redbanks-site.zip

[Open the file](output/redbanks-site.zip) · ZIP archive, 269 KB

```
.htaccess  (1,590 bytes)
index.html  (16,746 bytes)
404.html  (5,186 bytes)
about.html  (5,328 bytes)
accessibility.html  (8,930 bytes)
assets/img/bluff.svg  (448 bytes)
assets/img/logo_reversed.svg  (4,998 bytes)
assets/img/coach_side.svg  (9,127 bytes)
assets/img/share.png  (21,340 bytes)
assets/img/scene.svg  (12,500 bytes)
assets/img/logo.svg  (4,998 bytes)
assets/img/mark.svg  (452 bytes)
assets/img/scene-small.svg  (11,609 bytes)
assets/img/apple-touch-icon.png  (4,761 bytes)
assets/fonts/roboto-400.woff2  (15,604 bytes)
assets/fonts/LICENSE.txt  (194 bytes)
assets/fonts/roboto-700.woff2  (15,604 bytes)
assets/fonts/roboto-condensed-700.woff2  (15,476 bytes)
assets/css/site.css  (26,107 bytes)
assets/js/boot.js  (41 bytes)
assets/js/data.js  (31,690 bytes)
assets/js/site.js  (24,253 bytes)
charters.html  (8,481 bytes)
contact.html  (6,053 bytes)
fares.html  (28,825 bytes)
favicon.ico  (4,396 bytes)
holiday.html  (8,030 bytes)
how-to-ride.html  (10,040 bytes)
map.html  (33,775 bytes)
robots.txt  (74 bytes)
rt10.html  (89,292 bytes)
rt20.html  (34,389 bytes)
rt30.html  (87,804 bytes)
rt40.html  (25,401 bytes)
rt50.html  (58,167 bytes)
sitemap.xml  (3,240 bytes)
stops/2074.html  (7,502 bytes)
stops/2031.html  (6,396 bytes)
stops/2079.html  (7,655 bytes)
stops/2041.html  (7,154 bytes)
stops/2048.html  (6,768 bytes)
stops/2072.html  (7,840 bytes)
stops/2068.html  (7,803 bytes)
stops/2045.html  (6,402 bytes)
stops/2022.html  (10,454 bytes)
stops/2071.html  (7,852 bytes)
stops/2087.html  (6,540 bytes)
stops/2076.html  (8,178 bytes)
stops/2001.html  (18,941 bytes)
stops/2081.html  (6,861 bytes)
stops/2110.html  (8,114 bytes)
stops/2036.html  (6,401 bytes)
stops/2044.html  (6,785 bytes)
stops/2084.html  (6,368 bytes)
stops/2107.html  (8,128 bytes)
stops/2114.html  (8,208 bytes)
stops/2021.html  (9,578 bytes)
stops/2101.html  (8,488 bytes)
stops/2033.html  (6,408 bytes)
stops/2015.html  (9,074 bytes)
stops/2004.html  (9,864 bytes)
stops/2093.html  (6,163 bytes)
stops/2066.html  (7,801 bytes)
stops/2051.html  (6,845 bytes)
stops/2063.html  (8,431 bytes)
stops/2104.html  (8,146 bytes)
stops/2012.html  (9,444 bytes)
stops/2090.html  (6,471 bytes)
stops/2061.html  (8,657 bytes)
```
