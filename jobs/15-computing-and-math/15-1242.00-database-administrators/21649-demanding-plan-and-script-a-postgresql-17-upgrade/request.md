**From:** Lisa Andrews, IT Manager, Lamberts Point Equipment Pool
**To:** Ingrid Allen, Database Administrator
**Date:** Monday, November 9, 2026, 8:20 AM
**Subject:** PostgreSQL 17 upgrade, 21 November: I need the full package

Ingrid,

poolops moves from PostgreSQL 14 on lpdb01 to 17 on lpdb03 on Saturday the 21st, 22:00 to 04:00. The version, the servers and the date are settled. How we get there is yours. Ruben left timings but no plan.

Andre Turner runs it that night. You will be on a plane, so what you give him has to work without you. Everything we have is in the folder: the schema, the inventory from both servers, the index lists, Ruben's rehearsal, his log, the scripts, the vendor's letter, our change standard and what people told me they need.

I want these by end of day Wednesday:

1. **upgrade_plan.docx**, eight pages at most, for Alice and me. The method and why you turned down the others. The timetable for the night, with the go/no-go time. What has to be done before the 21st and by when. How we go back, both before and after users are on. What will be missing or different on Sunday and Monday, and for whom. A straight answer to Alice about the lane board. Anything you need me to decide.

2. **runbook.zip**, with a numbered runbook (.md or .docx) and every script it calls (.sh, .sql), covering the preparation, the night, the follow-up work on Sunday, and going back. Include replacements for any of our own scripts or functions that need to change.

3. **postgresql.conf** for lpdb03 on 17.

4. **index_worklist.csv**, one row for each index in Friday's list: rebuild or leave, when (before, in the window, after), estimated minutes, and the reason.

You have no copy of poolops to try this on before Wednesday, so say plainly what you have not been able to test and what Andre should rehearse before the 21st.

I will read every line, and I will check your times against Ruben's. If something can't be done in six hours I want to hear it from you this week, with what you propose to do about it.

Lisa
