**To:** Denise Torres
**Cc:** Terry Wong
**Subject:** Outage page: finished files for March 19

Denise,

The new outage page is ready for Terry's team to put live, and the one-page summary for Maxine is attached. In my tests it meets both storm plan limits. Those tests ran on a copy of your server setup, so the live server still has to confirm them.

| First visit, Terry's phone profile, March 6 numbers | Limit | Before | Now |
|---|---|---|---|
| Numbers and list on screen | 3 sec | about 20 sec | 1.3 sec (1.8 at worst in a stricter test) |
| Whole first load | 500 KB | 3,515 KB | 153 KB (up to about 285 KB on the oldest iPads) |

**What was wrong:** The page waited for every photo and the map before it asked for the outage numbers. Almost nothing was compressed. Every open page also downloaded the map and outage list again every 15 seconds.

**What stays the same:** I compared the old and new pages side by side on phone, tablet and desktop sizes, in English and Spanish. Search, sorting, area tap, the red notice and the printed list all match. The lineworker photo stays, and the storm and spring photos are gone. An open page shows a feed change within about a minute.

**Your monthly report:** Page counts may rise slightly. The old page didn't count a phone visit until about 6 seconds in, so people who gave up sooner were missed.

**Terry, before this goes live** (full steps are in the README):
1. **Copy the live red notice into the new folder first.** The zip holds the March 6 notice, and it would reappear on the page.
2. **Install the new server settings file with the page.** With the old settings the page misses both limits (3.5 sec, 577 KB). I had no nginx here to test the file on, so run `nginx -t` before you reload.
3. **Check what I couldn't.** Try a real old iPhone or iPad, the phone app and the dispatch wallboard, then rerun the speed test on the live address.

**Two things need Finley Valley's OK.** Neither holds up the launch:
- **A shorter outage list for the web page.** This means a request to your outage system vendor. The current public file also carries 90 days of history, crew log entries and equipment numbers.
- **A safer way to post the red notice.** Today one typing slip in that file keeps the new text from showing.

The storm-night totals in Maxine's page are estimates, scaled up from the log's one visitor in 40.

Yuki

Files are in output/:
- fvec-outage-page_2026-03-19.zip
- outage-page-before-and-after.pdf
