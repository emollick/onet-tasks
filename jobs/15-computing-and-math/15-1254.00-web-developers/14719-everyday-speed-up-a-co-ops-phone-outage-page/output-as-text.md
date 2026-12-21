# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## fvec-outage-page\_2026-03-19.zip

[Open the file](output/fvec-outage-page_2026-03-19.zip) · ZIP archive, 1.7 MB

```
src/img/tip-generator.png  (51,389 bytes)
src/img/hero-lineman.jpg  (278,639 bytes)
src/img/logo.png  (34,433 bytes)
src/img/tip-downed-line.png  (140,148 bytes)
src/img/tip-kit.png  (139,512 bytes)
src/img/tip-811.png  (74,755 bytes)
src/data/territory_2025-07_full.geojson  (463,912 bytes)
src/theme.css  (94,325 bytes)
src/fonts/OpenSans-Regular.ttf  (217,360 bytes)
src/fonts/OpenSans-Bold.ttf  (224,592 bytes)
src/fonts/Montserrat-Bold.ttf  (280,640 bytes)
src/fonts/OpenSans-Italic.ttf  (212,896 bytes)
src/make-territory.py  (4,641 bytes)
img/tip-downed-line.jpg  (24,103 bytes)
img/hero-lineman-1600.webp  (27,558 bytes)
img/tip-generator.webp  (9,234 bytes)
img/tip-811.jpg  (22,726 bytes)
img/hero-lineman-2400.webp  (51,932 bytes)
img/logo.png  (12,995 bytes)
img/tip-kit.jpg  (19,432 bytes)
img/hero-lineman-1200.webp  (18,532 bytes)
img/hero-lineman-1200.jpg  (32,019 bytes)
img/tip-811.webp  (9,008 bytes)
img/hero-lineman-800.webp  (11,292 bytes)
img/tip-kit.webp  (8,032 bytes)
img/tip-generator.jpg  (22,581 bytes)
img/tip-downed-line.webp  (14,900 bytes)
img/hero-lineman-1600.jpg  (48,461 bytes)
favicon.ico  (5,135 bytes)
README.md  (7,381 bytes)
index.html  (7,858 bytes)
data/territory.geojson  (57,897 bytes)
data/notice.json  (554 bytes)
data/outages.json  (385,653 bytes)
conf/outage.conf  (2,704 bytes)
count.gif  (45 bytes)
fonts/OpenSans-Regular.woff2  (16,748 bytes)
fonts/OpenSans-Bold.woff2  (17,440 bytes)
fonts/Montserrat-Bold.woff2  (22,800 bytes)
fonts/OpenSans-Italic.woff2  (15,976 bytes)
css/main.css  (10,609 bytes)
js/outage.js  (12,723 bytes)
js/count.js  (717 bytes)
js/lang.js  (4,676 bytes)
```

## outage-page-before-and-after.pdf

[Open the file](output/outage-page-before-and-after.pdf) · PDF, 160 KB

```
For Maxine Dean, General Manager  |  Finley Valley Electric Cooperative outage page  |  March 19, 2026
In testing, the new outage page meets both storm limits
On the board’s phone test, outage numbers and the list now show in about 1.3 seconds. They used to take about
20. The new page is finished and ready for Crossbranch to put live. Members still have the old one until then.
Board
limit
Before
(March 12)
New page
Wait for the numbers
and list
3 sec
20 sec
1.3 sec
Download on a first
visit
500 KB 3,515 KB 153 KB
The map, area tap, search, sorting, Español, printed list, red
notice and page counts all work as before. Members will
notice one difference: the lineworker photo stays, and the
two other rotating photos are gone.
Before, 3 seconds
after opening
Before, 18 seconds
after opening
New, 3 seconds
after opening
What was slow, and what we changed
The numbers came last. The page waited for every photo, then the map, before it asked for outages. It now asks for
the numbers first.
Everything was sent full size. Photos, fonts and the map were far more detailed than a phone can show. We cut them
to fit, and the server now compresses files.
Open pages kept downloading the same things. Every 15 seconds each one fetched the map, notice and outage list
again. Pages now check once a minute and download only what has changed.
What the page was sending on storm night
From 8:00 to 8:10 PM on March 6, the page sent out about 13.3 GB. Three quarters of that was files the same phone or
computer already had. The largest part was the map outline, unchanged since July. Half the phones waited 17 seconds or
more before the page even asked for the outage numbers.
March 6, old page
Map outline 5.9 GB
Outage list 4.9 GB
The rest 2.5 GB
Same visits, new page
about 0.2 GB, 98% less (our estimate)
What we recommend next
Recommendation
Who has to act
Ask for a short outage list for the web page. The present file also holds 90 days of history,
crew log entries and equipment numbers, all open to the public. A second file with only what
the page shows would be about a tenth the size. The phone app and dispatch wallboard would
keep the present one.
Your OK, then a request
from Finley Valley to the
outage system vendor
Give the red notice a safer home. Staff type it into a file on the live server during storms. One
stray comma stops the new text from showing, and each new release can overwrite it. We
suggest a simple form that checks the entry.
Your OK, then Member
Services and Crossbranch
Repeat the speed test the day the page goes live, after every later change, and before each
storm season.
Crossbranch (Terry Wong)
Speeds are from the phone profile used on March 12, with the March 6 storm numbers, on a test copy of the server. A stricter version of
the test gave 1.8 seconds at worst. The live server still has to confirm them. Storm night totals are estimated from a server log that holds
one visitor in 40.
```
