**From:** Janice Payne, Director of IT Infrastructure, Norumbega Freight System
**Date:** Tuesday, March 10, 2026, 11:52
**Subject:** St. Croix cutover: need the build by Thursday

I'm between two meetings so this is short. St. Croix Valley Express comes off its own servers the weekend of the 21st, and I need you to build what we load. George does DNS, web and mail that Saturday, Arthur does files. They'll be pasting in what you give them, so it has to be finished, not a sketch. There's no lab copy of any of this, so read it through like it's live.

I need:

1. The zone file for stcroixexpress.com, for ns1 (BIND, .txt).
2. The nginx config for edge01 covering every St. Croix host name we keep, redirects included (.conf).
3. The Postfix changes for mx1: the new virtual entries in full, plus any edits to what's in there now and to main.cf (.txt).
4. The share plan in Excel: every share on SCX-FS1, where it goes on BGR-FS02 or that it doesn't go, its new name and path, when it copies, and what each volume looks like after.
5. A cover note to me in Word, two pages at most. What happens when, with days and times, starting with whatever has to happen before that weekend, and who does it. Then the calls you made and why, and what you need me to decide.

Everything I have is in the folder: the working group notes from Thursday, Dwight's handover, his exports and logs, and what's running on our side now.

A few things from my end. Bradley has told me twice that if a customer's mail bounces or a link goes dead on Monday he'll be standing at my desk. Gloria wants her redirects in as she sent them. And I told Downeast they can pull the rack Sunday night the 22nd, so plan on that.

If two people want opposite things, pick one and tell me. I'm in Portland tomorrow and won't be picking up.

Thursday, end of day please.

Janice
