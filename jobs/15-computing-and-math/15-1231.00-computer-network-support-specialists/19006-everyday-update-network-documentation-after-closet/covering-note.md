Rebecca, Rev 15 of the workbook and the diagram are done, both dated March 16, 2026.

**Closet door copy:** The IDF-B port map prints on two landscape 11x17 sheets, one per switch, in 11-point type (Rev 14 shrank to about half that on letter paper). I checked the print layout in LibreOffice, not Excel, so glance at print preview first. Ronald should take the old copy down, because many drops are on different ports now.

**George's copy:** The diagram is one 11x17 page with a plain-English guide to reading it.

**How it compares with the switch:** Otis's notes, his patch sheet and the saved switch output all agree. IDF-B now has 83 ports in use, 4 patched with no link, 8 spare and 1 bad, out of 96. The four with no link are the ones Otis expected, and his reason is beside each. That is how things stood Tuesday the 10th, so anything plugged in or moved since won't show.

**For you or Otis:**
1. **Empty fiber ports on the new switches:** Six are still turned on and in the default VLAN. The house rule is to shut spares, and the core's are shut. The book lists them as Spare. Someone should shut them.
2. **Bad port (Gi2/0/16):** It's marked "Do not use". If Cisco replaces the whole switch, the serial number will change and the book will need a Rev 16.
3. **Both IDF-B uplinks run in the same fiber cable:** One can fail without trouble, but a cut cable takes the whole closet down. IDF-A is the same. I noted this on the diagram for George.

**My calls:**
- I dated the new switches, the new access points and the retirement of the old gear March 7, the day of the swap.
- Rev 14's footers had no date, though the house rules call for one, so I added it.
- I put "W. Herrera" as the author of this revision in both files.
- Revision History lists every change, one per line. Changed cells are yellow, except on the IDF-B port map, which has a note under its title because the whole tab was redone.
- The IDF-A and IDF-C port maps have no changes.

Files are in /work/output:
- SFC_Network_Documentation_Rev15.xlsx
- SFC_Network_Diagram_Rev15.pdf
