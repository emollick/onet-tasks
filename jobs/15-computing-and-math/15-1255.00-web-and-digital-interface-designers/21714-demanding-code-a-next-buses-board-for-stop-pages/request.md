**From:** Kavita Murphy, Digital Manager
**To:** Peter Rose
**Date:** Monday, October 5, 2026
**Subject:** The next-buses board

Hi Peter,

I hope the weekend was a good one, and thank you again for the new stop pages. Drivers have been telling Carl how much easier they are to read.

Now the part riders have been asking for. I'd love each stop page to have a "next buses" board, so somebody coming off shift at Harvill at one in the morning can see when their bus is leaving. Joan's team gets most of its calls on nights when something is running late or has been cancelled, so it should be worth trusting then too.

Please write the code for it, start to finish:

- a build script that turns Liam's timetable feeds into the small data files the board needs, for every stop in the feeds
- the browser script and stylesheet that draw the board wherever an editor has dropped the next-bus block into a page, and keep it current while the page is open
- a demo page with all six launch stops on it

Tamika's picture is the look we're after. Andrew and Liam have each written you a note about how their side works. I've also put in the stop page template, our stylesheet, the server headers, the list of launch stops, the printed Night Owl timetable and two saved copies of the live feed.

Joan's team will check the demo page at different moments, so please let them set the time and the live file in the address, like this:

`demo.html?now=2026-10-30T22:14-07:00&live=tripupdates_2026-10-30_2214.json`

Without `now` it uses the real time, and without `live` it shows the timetable only.

The six stops go live on Monday, October 26. The board then needs to run on its own through the winter timetable, and the other stop pages will follow.

Please send me one file, `next-bus.zip`, with the built data already inside so the demo opens from any plain local web server. Add a `README.md`, a page at most, that I can forward to Andrew, Joan and Tamika. It should say how to install the board, and anything you did differently from the picture or the notes and why.

Friday, October 16 would be lovely. Thank you, Peter. I can't wait to see this one.

Warmly,
Kavita
