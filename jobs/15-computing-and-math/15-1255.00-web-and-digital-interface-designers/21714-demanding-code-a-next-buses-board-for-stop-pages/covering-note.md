Hi Kavita,

The board is ready: `next-bus.zip` has the build script, the browser script and stylesheet, the demo page with all six launch stops, the built data and the one-page README. Data is built for all 97 numbered stops, so the other pages only need the block added. My working copy is still in a `build` folder beside `output`, and you can ignore it.

**What I tested**
- I compared the timetable rows with a separate calculation from Liam's feeds. That covered 104 moments at every stop, including the clock change and the holidays, with no differences.
- I ran the board in Chrome with Andrew's security headers on, and with late, early, canceled and silent-tracker feeds.
- **Not tested:** I had no iPhone, so someone should open the demo on iOS 15.6 before launch. I also ran the build script on Python 3.13, not Andrew's 3.11.

**Where it differs from Tamika's picture**
- The minutes are a darker orange, and routes 1, 22 and 58 have navy numbers. The original colors are too pale to read.
- The live dot pulses twice and then stays steady. Motion that never stops fails the accessibility standard.
- Canceled buses are crossed out and listed on top of the five a rider can catch.
- If the tracker goes quiet for more than three minutes, the board says so and shows timetable times.

**Please check before launch**
1. **Andrew:** pages are held for 24 hours, so publish by Sunday morning, October 25, or clear the cache.
2. **Liam:** the winter feed moves the Night Owl at Vine Street from Bay D to Bay A. Is that intended? The board will show Bay A from November 1.
3. **Liam and Joan:** on the night of October 31 the clocks go back. By the feed, the Night Owl trips printed for 2:00 AM or later run an hour earlier by the clock. The printed 2:10 AM from Harvill leaves at 1:10 AM, after the change. Please make sure the drivers and Joan's team expect that.
4. **You:** the printed Night Owl timetable is wrong from November 1. The winter times differ, and the feed also has no Night Owl on December 24 or January 1. The stop pages still link to the printed timetables.
5. **Liam:** the winter timetable ends on February 27. The nightly build starts alerting Andrew about a week before if the spring feed isn't in.

Peter
