# Milk warehouse meeting, Tue Oct 13, 2026, 10:00

Burlington, Champlain room. Peggy's notes, typed up after.
There: Anita Jensen, Joshua Butler, Diane Mason, George Tidwell, Lisa Hunter, Willie Rahman, Vincent Yang, Keisha Richardson, me.

- Quick go-round on what everyone wants from the milk tables. It's all in the email thread, so I won't repeat it. Not everybody can have exactly what they asked for and the room more or less knows that.
- George's team will run the production script themselves. They want one that goes the first time.
- Anita has the August register in her drawer and will hold our August numbers up against it. July's is in the folder.
- Scope is milk pickups, lab tests, plant receipts, members, farms and payees. No pricing, no dollars.

**ACTION ITEM (you): design the milk tables and build them. Due Fri Oct 23.**

Everything you need is in the folder. I'm after four things:

1. **milk_ddl.sql** - the production create script for SQL Server 2022, to George's DBS-14. All the tables, keys, indexes, partitioning and reporting views.
2. **milk_pilot.sqlite** - the same design built in SQLite and loaded with Willie's Northern pool extract. Leave out whatever SQLite can't do. One view or set of views per question in Lisa's list, named v_q1, v_q2 and so on (v_q3a, v_q3b where there are parts).
3. **standing_answers.xlsx** - the answers to Lisa's seven questions off the pilot, one tab each (Q1, Q2, Q3a...), laid out the way her doc says.
4. **design_note.docx** - three or four pages to me. What one row means in each table, the calls you made and why, George's sizing, and who isn't getting what they asked for and what they get instead. I'll forward it to the whole group, so write it for them and not just for George.

If two people's asks pull against each other, make the call and tell us. I'd rather argue with a decision than get a list of options.

Thanks! This one's been sitting around since spring and I'm happy it's finally moving.

Peggy

Peggy Gibson
Data Warehouse Manager, Champlain Basin Dairy Cooperative, Inc.
