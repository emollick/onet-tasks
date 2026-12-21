Jessica, the prototype and Donald's pages are ready.

**What I'm recommending:** stop making carriers guess a time. Show them every time they can have, with about when they'll be out. I'm advising against two things Donald asked for:
- **The SlotBoard-style door board.** Open doors often have no crew. For the first sample load, a cooler door is open at all 73 half hours he could use, but he can book only 17.
- **Greying out 7 to 10.** It would hide real openings. The out times make the case for later starts instead.

**Donald's two numbers change his argument.** Most of what that report counts is our own carrier desk and one broker's automated script. Without them, 57% of loads are tried on a phone, and 29% of empty searches are for 6 to 9 AM, not 64%. You may want to tell him before he opens the document.

**Before Julia sends it on November 4:**
1. **Send a link, not the file.** iPhones usually open an emailed HTML file in a preview where the buttons don't work. Tariq would need to put it on a web page.
2. **Regina needs to approve the out-time wording first.** The exact words are on page 3. If she says no, set `SHOW_OUT_TIMES` to `false` near the top of the script and they disappear.
3. **Tell carriers it's practice.** It pretends to be Friday, October 30, 6:00 AM, because that's where Tariq's data starts. The screen says so too.

**What I assumed:**
- A start exactly when the delivery window closes is allowed.
- A two-stop load needs no crew during its 30-minute move.
- Carriers can book two-stops themselves. Hector should confirm.
- Cancelling stays as it is today. I only redesigned changing a time.
- The targets in the document are my proposals.

I checked all five loads' open times against the board with a second, separate calculation. I ran the full booking in Chrome at phone and desktop sizes, but not on a real phone, in Safari or with a screen reader. Please try it on an iPhone and an Android first.

"Switch load" is at the top of every screen. At the bottom of the load list, Julia can make things go wrong on purpose, such as someone else taking the time. No carrier names or door numbers are in the file.

Files are in output/:
- docktime-find-a-time-prototype.html
- docktime-recommendation.pdf
