Brittany,

The Flock Tracking design package is ready for you to read. All three files are version 1.0, dated 01/22/2026:

- **ERD:** 28 tables on one 11 x 17 page.
- **Data dictionary:** all five tabs. The source map covers every column on every tracker tab, in tracker order, with a reason for each one we leave behind. The database comes to about 2 GB at seven years.
- **Create script:** it runs clean on an empty SQL Server 2022 database.

I tested it by loading the Nettleton tracker into a scratch database. It reproduced every number on Lisa's N-25-0597 closeout. It also matched the tracker's totals on all 29 flocks with closeout numbers. The other six outputs can be pulled from the tables too. The scratch copy is Microsoft's free Developer edition, so I accepted its license; it is still running on this machine and can be removed.

**To settle before the review or the load**
1. **HR:** can we get employee numbers for the techs? The trackers don't have them, and farms and visits can't load without them. Roy needs one too, because he covered 12 visits in November.
2. **Lisa:** is it all right to drop Route from the Farms tab? It isn't in your notes, and on this sheet route 4 is just Jorge's farms. If it means more than that, I'll add it back.
3. **Guadalupe:** can a follow-up item still be marked done after the flock closes? Your notes say nothing changes after closeout, but N-25-0428 had two items finished two days later. I allowed the done date only.
4. **Lisa:** is it all right if an old closeout reprints with the farm's current tech? That follows from keeping no tech history.
5. **Tammy:** do feed ticket numbers start over after 99999? Nettleton would run through them in about 4½ years, and we keep seven. I put the date in the key so either answer works.

**What Thomas may ask about**
- Measured square feet is also kept on each flock's houses, so an old closeout holds if a house is rebuilt. The reason is in the dictionary.
- The script has 18 triggers for rules that cross tables, such as the closed-flock lock and one contract at a time. His standard doesn't list triggers among the script's contents.

I only had Jorge's route, so check the Okolona and Russellville trackers for odd codes, remarks and initials before loading.

Files are in /work/output:
- FlockTracking_v1.0_ERD.pdf
- FlockTracking_v1.0_DataDictionary.xlsx
- FlockTracking_v1.0_Create.sql
