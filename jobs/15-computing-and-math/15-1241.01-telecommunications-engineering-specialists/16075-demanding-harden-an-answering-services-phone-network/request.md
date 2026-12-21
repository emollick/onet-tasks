**#phones-and-network** · Monday, April 20, 2026

**Yolanda Shaw** 8:41 AM
Mill Creek Valley's security exhibit takes effect May 1 and Gerald has to sign that we meet it. I need you to work out the controls for the edge firewall, the switch and the phone system, and write them up ready to load. Zachary will load them on Sunday, April 26, 2:00 to 4:00 AM.

**Zachary Cox** 8:49 AM
Everything I pulled Thursday and Friday is in the folder: edge1, the switch, both PBXs, the live dialplan, two weeks of flows and the March outbound calls. The on-call list, systems register, exhibit and carrier guide are there too, with the last emails from Folake at Harbor Point and George at the carrier.

**Yolanda Shaw** 8:55 AM
Five files please:

1. `edge1.nft`, the full ruleset to replace what's on edge1
2. `pbx-host.nft`, the host firewall, same file for pbx1 and pbx2
3. `sw-core1-changes.txt`, switch commands in the order they go in
4. `extensions.conf`, the full replacement dialplan
5. `change-plan.docx`, four pages at most

The plan is for Zachary, Susan, Gerald and me. It needs the order and timing, what to check at each step, how to back out, and anything one of us has to decide or do, with the date.

**Susan Hart** 9:02 AM
I'm sending the exception requests to Earl Arnold at Mill Creek. Please write those out in the plan so I can copy them straight into an email.

**Yolanda Shaw** 9:06 AM
We answer for 143 practices around the clock. Whatever works for them today should still work when the window closes: patching, paging, the physician callback line, the remote agents, the lot. If something has to stop, I want to read it in the plan first. No money for new equipment or licenses before June.

**Zachary Cox** 9:10 AM
Put `<SECRET>` where a password or key goes and I'll fill it in. Otherwise I want to load these as they are, no editing at 2 AM. I can put things on in the weekday slot too if you need that, just say which.

**Yolanda Shaw** 9:12 AM
By end of day Tuesday please, so we can read it Wednesday.
