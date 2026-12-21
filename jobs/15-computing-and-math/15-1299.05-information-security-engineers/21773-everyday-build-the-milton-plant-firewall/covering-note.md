Silvia,

The Milton config, the Mifflinburg additions and the two-page install sheet are ready for you to read. They build all 29 approved flows. F-10, F-30 and F-31 are left out.

I had no FortiGate to load these on. I simulated both loads with a script, starting from the factory output and the November 16 running config:
- Nothing is used before it exists.
- Every policy matches its line on the flow list.
- The Mifflinburg back-out returns that config to where it started.

That does not prove FortiOS will accept every line, so the sheet tells Sean and Henry what to do if one fails. The line I'm least sure of is the one that deletes the factory FortiLink interface. If it fails, Sean can carry on, because its ports are shut either way.

**What to know as you read**
- **Numbering:** Policy numbers follow the flow list. F-08 is policy 108 at Milton, and F-05 is 105 at Milton and 305 at Mifflinburg.
- **Change to the live box:** One existing object changes. `GRP-VPN-PEERS` gains Milton's address; without it, Mifflinburg would drop the tunnel. Everything else is new, and the new policies are moved above 999.
- **F-25:** It has a policy only at Mifflinburg. The Milton firewall sends that traffic itself, and policies don't apply to traffic it sends.
- **SNMP and time:** I added two UDP-only services, because the built-in ones open more than the list allows. The whole-VLAN AD flow (F-01) still uses the Mifflinburg group unchanged.
- **No SNMP traps from Milton:** Mifflinburg sends them to wds-mon01, but the flow list has no entry for them. Polling works.
- **Back-out:** Mifflinburg's removal commands are at the end of its file, commented out. Henry makes a separate copy before the window.

**Question for you**
- Are you comfortable with the AIS laptop reaching our servers? Its web access runs only December 7 through 18. But it sits on PROD, so F-01, F-04 and F-27 also let it reach the domain controllers, job tracking and the patch server whenever it is plugged in. I built it as approved. If you want it held to web and DNS, that takes one more allow and one deny at Milton.

Files are in output/:
- wds-mil-fw01.txt
- wds-mfb-fw01_milton.txt
- Milton_install_sheet.docx
