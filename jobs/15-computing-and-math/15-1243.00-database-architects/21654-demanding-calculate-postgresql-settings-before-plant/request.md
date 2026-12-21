**Irwin Creek Textile Services, IT Service Desk**
**Request REQ-20814** | Database / configuration | Opened Thu 6 Aug 2026, 4:52 PM
**From:** Dakota White, IT Operations Manager, Charlotte (dakota.white@irwincreektextile.com)
**Needed by:** Fri 14 Aug 2026, for the change on Sun 30 Aug

Hi! Okay, so this is the one I keep mentioning in the hallway.

Rock Hill goes live on the tracking database Mon 14 Sep. Before that I want the PostgreSQL settings on icdb01 and icdb02 worked out properly, with math, not by feel. Half of what's in there dates from when we had two plants. Gabriel also says his dispatch board crawls at shift start, and Jack says the item table is "fat". Wanda would love the month-end close to be quicker, but she says that every month.

Tagwell sent their tuning guide and Jack figures we could just paste it in. Maybe! I'd like to know either way. Our own standard is in the folder too, and that's the one I have to sign against.

What I need back:

1. **An Excel workbook (.xlsx)** with the calculation for each value you set or deliberately leave, formulas live, so I can change a number and see what moves.
2. **Two settings files**, `icdb01.conf` and `icdb02.conf`. Arjun drops them into conf.d on each box (the include is the last line of postgresql.conf). Only the lines we're setting, please, not all 380.
3. **A change record (Word, 3 pages max)** that I can take to Gabriel and Elizabeth Kelley. What's changing and why, what we're not taking from Tagwell, anything in the standard we can't meet, and the steps for the night in order. Arjun will type exactly what's written there at 1 in the morning, so include anything he has to run that isn't in the conf files.

Settings only this time. No new hardware, no table redesign, and the pooler sizes are already agreed. Arjun pulled everything in the folder this week, and the staging numbers are Jack's from July. You can't get onto the servers from where you are and I'm in Hickory with no signal most of next week, so if you have to assume something, write it down and keep going.

Oh, and Elizabeth's morning loss report has to keep landing by 8:30. She'll notice.

Thank you!! Coffee's on me.

Dakota
