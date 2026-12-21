Leilani,

Revision 7 of the Flagstaff DC record is done: the full workbook and the redrawn one-page diagram. Both are dated 2026-06-12 in my name, with approval left as Pending for Homer. I checked every patched jack, port and fixed address against Tariq's switch output and Raul's patching sheet, and the two sources agree throughout.

**For Ama and Tariq**
- **Tracing a jack:** look it up in Cabling to get the switch and port, then check that port in Port Map. If they only have an aisle, filter Location in Port Map.
- **IDF-C has no spare path until 6/23.** Its second uplink (L-28, fiber strands 3-4) is down. If L-03 fails, everything on the IDF-C switch goes offline.
- **Bad port:** FLG-IDFB-AS01 Gi1/0/17 is dead and marked FAULTY.
- **IDF-B switch moved:** it is now in U7 on UPS outlet 2. The old one was in U8 on outlet 1.
- **Refrigeration has new addresses:** the network is 10.20.70.0/25, not the /24 most of our networks use. The supervisor, four controllers and new ammonia panel are .10 to .15.

**Port count:** 196 ports, of which 157 are active, 10 patched with no link, 28 spare and 1 faulty.

**Please check**
1. Four patched desks had no link Monday, and Raul left no explanation: A1-08, A1-17, A1-28 and B1-24. A1-17 was already like that in rev 6. The other three had PCs in February, so someone should confirm those desks are simply empty or off.
2. I assumed the four new jacks sit on the panel port matching their number (B1-45 on port 45, for example). Raul's sheet doesn't say.
3. Five management cables (both firewalls, both host iDRACs, NAS) are in Port Map and on the diagram but have no Link IDs, same as rev 6. Read strictly, NET-STD-004 would give them IDs. I can add them in rev 8 if you want.

I also made one correction to rev 6: Port Map now shows ACS-01 and REF-SUP on the MDF wall, matching Endpoints, instead of in the rack.

After the 6/23 repair, send me fresh output from the core and IDF-C switches, plus the new fiber test result, for rev 8.

Christine

Files are in output/:
- NR-FLG-DC_rev7.xlsx
- NR-FLG-DC_rev7_diagram.pdf
