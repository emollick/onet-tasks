Selam,

The August packet is ready for Tyler to read Friday. The seven requests became 11 steps, and Tyler should expect 40 to 75 minutes in all. Nothing was run on production.

I loaded your schema into a scratch PostgreSQL 16 database with made-up data, including a full-size scan table and two full-size months of readings. I ran the change and the backout there while simulated scans and gateway writes kept going. The longest any scan waited was about half a second. The full backout put everything back except the new status, which can't be removed. I also made several steps fail on purpose and restarted from them.

**Please settle these before Sunday**
1. **Does the app know about `recall_hold`?** Lisa should check. The on-hand screen and portal will handle it, but any QA screen that asks only for `qa_hold` will stop showing the 43 recalled pallets. If that's a problem, pull steps 4 and 5, because the new status can't be removed once it's in.
2. **Are those the right 43 pallets?** Judith should look over the list. I took every QA-hold pallet whose note starts with "recall", in any capitalization, the same way Tyler counted. Their last-updated time will change to Sunday morning; the old times are saved.
3. **Do new agency workers get set up before their first shift?** Jeanette should confirm. After step 8 the database refuses scans from anyone not in the employee table.
4. **Do the app or the ASN import have their own 15-character limit on lot numbers?** That's also for Lisa. I could only fix the database side.

**Good to know**
- **New months go in first.** Without September, the gateway's readings start failing at midnight on August 31. If Sunday is called off, step 1 still has to go in before then.
- **The sensor index is the long step, 30 to 65 minutes.** That's my estimate from Tyler's past timings. Scans and readings continue while it builds. It shouldn't start after 3:45, and if it's cut off, the finished months are kept.
- **Some steps can only be undone for a while.** The longer lot numbers can be undone only until the first one over 15 characters is saved. The archived months can be undone only until Tyler drops those tables.
- **One difference from July:** Tyler can restart at any step, or undo a single step, by adding a step number to the command. The run sheet shows how. Without a number, the backout script undoes the whole night.

Files are in /work/output:
- 2026-08_wms_change.sql
- 2026-08_wms_backout.sql
- 2026-08_wms_runsheet.docx
