Janet,

The York workpaper is finished: checklist, findings and scorecard, dated August 14. York rates **Non-conforming at 80.6%**, with 31 findings: 2 Critical, 9 High, 15 Medium and 5 Low. Five are repeats.

| Device | Conformance | Findings | Rating |
|---|---|---|---|
| YRK-WAN-RTR01 | 80.6% | 6 | Non-conforming |
| YRK-CORE-SW01 | 78.1% | 7 | Non-conforming |
| YRK-IDF1-SW01 | 90.9% | 3 | Conforming with findings |
| YRK-IDF3-SW01 | 84.8% | 5 | Non-conforming |
| YRK-OT-SW01 | 67.7% | 10 | Non-conforming |

**Most urgent**
- **`yrkadmin` is back on the core (Critical, due Aug 28).** Last year's finding on it was closed as removed. It also made the last change on that switch, on March 16.
- **Office PCs can open RDP to the refrigeration HMI (High, due Sep 13).** The rule has no registered conduit. Its remark reads "temp Elkhorn Refrig commissioning 3/16 TW", the same date as that last change, so ask Tyrone.
- **The v2c community on IDF3 is still there (Critical, due Aug 28).** It is open from the last audit.

**Window, Aug 22:** three fixes wait for it; the other 28 can go in during production.
- The IDF3 software upgrade reloads the switch. This is the only window set before its September 13 due date.
- The other two are trunk changes on the links to OT-SW01 and OT-SW03.

**For Stephanie's team**
- I wrote the config from the captures and have not tested it on a device. Some blocks start with a "CHECK FIRST" note.
- **BGP limit on the router:** 1000 routes is my assumption, because the capture doesn't show the route count.
- **VLAN list for the OT-SW03 trunk:** 30, 31 and 90 are copied from the other two OT trunks. OT-SW03 wasn't sampled, so confirm them first.

**For Dana**
- Evidence is quoted with capture line numbers. I masked stored passwords, keys and hashes because some can be reversed.

**For you to decide**
- EX-2026-009 covers the old software on OT-SW01, so I marked it Excepted. Its compensating measure says "jump hosts only, no user ports", but the switch also admits the management server network and has a laptop dock port. Do you want to take that up with Kelly Riley?

The file is `output/P07-York_NET-STD-014_workpaper_2026-08.xlsx`.
