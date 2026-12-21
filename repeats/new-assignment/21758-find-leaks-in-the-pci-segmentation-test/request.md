**PCI segmentation catch-up, Wed 9/16/26**
Typed up by Peggy Nakamura. In the room: Angela Washington, Ruben Banks, Emeka Pruitt, me.

- Emeka's done scanning. The data center, HQ, the vendor VPN, and yards 14 and 27 are all in. One yard 27 run is a dud because the laptop was on the wrong VLAN. It's marked in the run log.
- Lots of stuff answered. Some of it is supposed to. Nobody has sorted which is which yet, or why the rest gets through.
- Ruben pulled the three firewall configs (data center, yard 14, yard 27), trimmed to interfaces, objects and policies. He has a change window Sunday night and needs his changes in by Friday noon.
- Angela hands the results to the assessors, who start 10/5. Same annual segmentation test as always.

**Action item: you**

Take Emeka's scans and work out where the segmentation actually leaks. One Excel workbook, to Angela and Ruben, by Friday 9/18, 10am. In it:

1. A pass/fail grid, every source segment against the data center card VLAN, the PCI support VLAN and each yard's POS VLAN, for whatever was scanned.
2. The weaknesses. One row per underlying cause, not one per port. For each: what can reach what, the firewall and policy ID letting it through, the rating (scale's in the scope workbook), the exact rule change Ruben should make, and what Emeka should rerun to prove it's fixed. If one gets worse when you string it together with something else, say so.
3. The hits behind it: everything that answered, marked approved (with the BF number) or tied to a weakness.

Ruben's one ask: don't break the approved flows, and watch the shared service groups, other rules use them.

Emeka's off Thursday and Friday, so his notes are what you've got. Everything's in the folder. Thanks, you're the best. Coffee's on Ruben.

Peggy
