**From:** Tammy Warren, Director of Digital Services  
**To:** Web Administration  
**Date:** Tuesday, September 22, 2026, 7:48 AM  
**Subject:** FW: GatePass at 6am, Slipway's proposal  
**Attachments:** 12 files

I'm giving this to you. GatePass has fallen over at six every working morning since the new release. We've changed things three times and nobody has told me what is actually wrong. The config and logs Andre pulled are attached. The server logs cover 05:30 to 07:00 on three Thursdays: September 3, 10 and 17.

By end of day Wednesday I need four things:

1. **A memo to me and Linda Munoz (Word, three pages at most).** Say what is causing each thing customers and the gate are complaining about, how you know, and yes or no on Slipway's proposal below. Linda is not technical.
2. **The corrected config files (zip).** Use the same folders as the snapshot and send only the files you changed. They go straight onto the servers.
3. **A run sheet for Andre (Word).** He has the window on Thursday, 02:00 to 02:45, and he'll be on his own. Include what to check and when to back out.
4. **A list for Cheryl Fox (Excel).** She needs every double booking GatePass made in the Thursday the 17th log, and which appointment number her people should void. Those slots are for this Thursday, so it has to be right.

Slipway won't touch the application before 7.3, so work with what we can set ourselves.

Tammy Warren  
Hobcaw Marine Terminals, Charleston, SC

---

**From:** Christian Foster, Applications Manager  
**To:** Tammy Warren  
**Cc:** Cheryl Fox, Andre Payne, Astrid Petrov  
**Date:** Monday, September 21, 2026, 4:52 PM  
**Subject:** GatePass at 6am, Slipway's proposal

Tammy,

Slipway's engineers say we've outgrown the setup. They propose:

- a fourth web node
- DB_POOL_MAX from 20 to 30
- max_connections on db01 from 200 to 500
- the load balancer's server timeout from 20 to 120 seconds

It's $41,760 a year, and the price holds until Friday.

Astrid looked at the 499s in the web logs and thinks some of this is drivers' phones dropping off the network. Slipway agrees that wouldn't help.

Separately, Cheryl's people keep finding double bookings, and customers say they have to sign in twice. Slipway hasn't seen either one anywhere else.

I'd like to say yes this week. Okay with you?

Christian
