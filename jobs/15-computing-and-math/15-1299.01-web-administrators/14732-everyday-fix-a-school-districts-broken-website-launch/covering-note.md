Hi Malia (and Gary),

I've fixed everything on your list. The zip has Gary's four corrected files under the same names, and the one-page Word doc is ready for Denise and the secretaries. Nothing changes on the live site until Gary loads the files Friday at 5:30 am.

**For Denise, about Tuesday:** The calendar page and the three school pages were still asking the old, shut-off server for events. Each visit waited 20 seconds, and the site could only help five visitors at once, so a few families held up everyone. I fixed both problems. By my calculation from Tuesday's visits, the same crowd wouldn't have had to wait. The next delay morning will be the first real test.

**Malia, after Gary loads the files:**
- **Lunch menus:** Before November 30, add `?v=2` to the end of both menu links. Without that, some parents could see November's menus past mid-December.
- **Gifted Services:** This page is still a draft, so its old link goes to Academics for now. Tell me when you publish it and I'll switch the link.
- **Residency papers:** At least 23 people tried to send them and couldn't. Please have the offices ask families to try again.
- **Business Office:** Russell may still land on the bus page, because his browser remembers the old wrong turn. Clearing its history and cache once fixes that.
- **Athletics:** Please try it on an iPhone before the game. I could only test Chrome, where it worked.

**Gary:**
- **Before you reload:** Keep copies of the current four files. Run `php-fpm8.3 -t` as well as `nginx -t`, because a mistake in the pool file could take down all three districts.
- **What I tested:** I ran the web server files on a test copy. Every address in the tracker and the logs went where it should. I had no PHP-FPM, WordPress or live calendar here, so please open the calendar and the three school pages right after loading.
- **Memory:** The site now gets 25 workers. That leaves about 1.4 GB free with all three districts full.

**Two things I noticed but left alone:**
- A multi-day event, like Thanksgiving break, drops off the calendar after its first day.
- A photo replaced under the same file name can show the old version for up to 30 days, so upload new photos under a new name.

Fingers crossed for donuts.

Files are in output/:
- harrowcreek-fixes.zip
- website-fixes-summary.docx
