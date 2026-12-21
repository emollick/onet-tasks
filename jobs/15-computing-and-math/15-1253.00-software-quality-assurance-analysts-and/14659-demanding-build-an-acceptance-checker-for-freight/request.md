**From:** Ruth Brooks, Transportation Manager, Sapphire Stoveworks
**To:** Daniel James, Software QA, Hellgate Motor Freight
**Cc:** Steven Carter, Olga Cunningham, Linh Fields
**Date:** Tuesday, April 14, 2026, 7:48 AM
**Subject:** something to check your rating module before we load it

Hi Daniel,

Steven says you're the one to ask, and thank you in advance!

Every time you folks send a new rating module we load it, cross our fingers, and find out three weeks later from a freight bill. Olga sent 6.4.0 on Friday and I'd like to not do that again. Could you build us an automated checker? We point it at whatever module file you send, it puts the thing through its paces, and it tells us whether we can load it. Not just this one, every one after it too. It should be able to catch anything in my log that was the module's fault.

Linh says (she runs the server): Python 3.11 with nothing extra installed and no internet, one command, done in under five minutes. Her job scheduler only looks at the exit code, zero means go ahead and anything else means hold. Her dashboard reads JUnit XML, so one of those each run please. I add the diesel number to the fuel file on Mondays and don't want to write to you every time I do.

6.3.1 has been good to us since January so feel free to use that as your yardstick. And please no wall of red over pennies, I don't care about pennies.

I've attached all three modules I have (6.2.0 is the one Olga pulled), the tariff and rates, our agreement, my log, and everything we've shipped since mid November. Oh, and Steven threw in an email from your pricing people.

What I need back:

- the checker, as a zip, with a short how-to that Linh can follow without calling you
- a Word document, three pages at most, that I can read: what it found in each of the three modules, how each one does on our real shipments and what that comes to in dollars, and whether we should load 6.4.0. The new rates start May 4 so I can't sit on this forever.

Friday the 17th would be wonderful. I'm at the plant until 3 most days, then it's soccer.

Thanks so much,
Ruth

Ruth Brooks
Sapphire Stoveworks, Inc., Stevensville, MT
