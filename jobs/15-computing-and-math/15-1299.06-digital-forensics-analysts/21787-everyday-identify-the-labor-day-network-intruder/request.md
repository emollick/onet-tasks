**From:** Anthony Lopez, IT Manager, Loup Prairie Cooperative (Columbus, NE)
**To:** Chidi Hart, Forensic Analyst, Midlands Cooperative Data Services (Omaha, NE), chidi.hart@midlandscoopdata.com
**Date:** Thursday, September 10, 2026
**Subject:** Who was in our network over Labor Day weekend

Chidi,

Somebody got into our network over Labor Day weekend. Tuesday morning Tamika Lynch, our grain merchandiser, was locked out of her account. Then I found a domain admin account called helpdesk2 that nobody here made, and the Security log on our truck scale server had been cleared.

I need you to go through the logs and tell me who it was. I have a guess, but I want it to come from the logs and not from me.

Please send back one Excel workbook with these sheets:

1. **Who did it.** One page. Who it points to, what ties them to it, how sure you are, and what the logs can't prove.
2. **VPN sessions.** Every VPN session since August 1 on scalevendor, helpdesk2, tlynch and jhenderson. Mark each one intruder or legitimate and say why. Our scale vendor uses scalevendor too, so I need theirs separated out.
3. **Timeline.** What the intruder did, from first try to last, in Central time, with the log file and the line or record number for each entry.
4. **Files.** Every file they opened or deleted on LPFS01, with the time and the account used.
5. **Addresses.** Each outside address the intruder used, who it's registered to, and the start and end of each use in UTC. This sheet goes to our attorney, Janice Kim, who will use it to request subscriber records from the providers.

Janice and our general manager will both read the first sheet, so keep it in plain English.

Attached: the firewall log, exports from the domain controller, file server and scale server, our account and equipment list, address lookups, the exit checklist for the one IT person who left this summer, and my notes on how I pulled everything.

I need it by end of day Monday, September 14.

Thanks,
Anthony Lopez
IT Manager, Loup Prairie Cooperative
