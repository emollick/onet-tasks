Rev B of the model and the memo to Anthony (3 pages) are finished. The memo recommends slot S4, closest approach 2032-07-21 12:00 TDB, 12 hours after nominal.

**Why the nominal slot changed**
- Rev A's period was off by one orbit between the 2014 and 2018 HST visits. It is 4.213859 ± 0.000006 d, not 4.22893 d. The occultation and five eclipses in Sara's data rule out every other period.
- Rev A therefore placed B 154° and about 1,350 km from where it will be at arrival.
- The nominal slot S3 still meets all three requirements, but it passes B at 1,574 km and misses goal G-1 (1,400 km).
- S4 meets the three requirements and G-1, passing B at 1,145 km for 2.3 m/s. It misses G-2 from 5.5 h to 1 h before closest approach, which is after the last image used for the ground update.

**Data set aside or corrected**
- **VISIR size:** the visit fell mid-eclipse, so it is not the mean size. The bodies are larger than in Rev A, and density drops from 1.68 to 0.98 g/cm³.
- **Occultation station TT03:** I kept the chord length but not the times, because its clock was 1.44 s off.
- **Keck images:** A and B were swapped in two of the four. I corrected the labels, and Keck does not drive any result.

**What the data cannot support:** separate densities for A and B, an eccentricity, and the phase curve beyond 12°.

**Check before this goes out**
1. Approach magnitudes are extrapolated from 12° to 82.6° phase. The ±0.3 mag is my judgement, not a measurement. V = 12.0 falls on 2032 May 15, ± 9 days.
2. I read "the angle at its CA value" in TDM-REQ-014 as the incoming angle, 82.6°. At the moment of closest approach itself the angle is 7°, and using that would make every magnitude 2.4 brighter.
3. Roy Lane should confirm before January 8 that the on-board tracker can hold A with B about 240 km away in projection. If it can't, S3 is the only fallback that meets every requirement.
4. The "Checked" field in the workbook is blank, because nobody has reviewed Rev B independently. The memo suggests a check before it goes to Alejandra's team.

The workbook keeps Rev A's sheets, and its parameters stay in the same rows. New rows and sheets come after them.

Files are in output/:
- TT-2_TRM_RevB.xlsx
- TT-2_RevB_memo.docx
