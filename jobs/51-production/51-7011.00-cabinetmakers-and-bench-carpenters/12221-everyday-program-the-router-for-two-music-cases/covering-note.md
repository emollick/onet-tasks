The four Router 2 programs for 26-118 and Kevin's setup sheets are done. They cover all 32 of the 3/4" parts on four sheets, and nothing is nested on the fifth.

**One thing to fill in:** header line 6 reads `(PROGRAMMER TBD 11/18/26)` in all four files. The notes don't give a name for it, so put the initials in before the files go to Kevin. It is only a comment and doesn't affect the cut.

| Program | File | Parts | Tools |
|---|---|---|---|
| O1181 | 26118-S1.nc | 01, 02, 03, 06, three 08 | T4 T5 T2 T1 |
| O1182 | 26118-S2.nc | same nest, second case | T4 T5 T2 T1 |
| O1183 | 26118-S3.nc | two 04, two 05, two 07, three 08 | T2 T1 |
| O1184 | 26118-S4.nc | two 07, three 08, two 09, two 10 | T1 |

- **Left and right sides:** S1 and S2 each cut one left and one right, two of each in all. Mark them before they come off the table.
- **T1:** it is offset for the .370 measured diameter in the 11/16 table, not the old .374. If T1 gets changed or sharpened again before Thursday, these programs need to be reposted.
- **Leftover on S4:** one piece, 43.3 x 48, with the grain along the 43.3. The thin waste frame stays attached to it, so trim it square on the panel saw before it goes back on the rack.
- **S4 is tight in Y:** the parts fill the sheet to exactly .500 from the near and far edges. That meets the standard with nothing to spare, so the sheet has to sit hard on the pins.

**How I proved them:** I read the finished .nc files back and simulated the cuts on screen. I checked them against dimensions typed from the Rev B drawings, separately from the DXF the programs were built on.
- Every outline, hole, dado and rabbet matched, with the fixed shelf at 30".
- Part spacing, depths, feeds, ramps, climb direction, machine travel and the program format all passed.
- No loose scrap is left on the table on any sheet.
- None of this has been run on the machine itself.

The drawings, DXF and cut list agree with each other.

Files are in output/:
- 26118-S1.nc
- 26118-S2.nc
- 26118-S3.nc
- 26118-S4.nc
- 26-118_Router2_setup_sheets.pdf
