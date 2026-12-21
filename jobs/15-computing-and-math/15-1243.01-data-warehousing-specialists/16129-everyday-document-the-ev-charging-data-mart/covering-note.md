The data dictionary and ERD are done, both from the 5/12 schema dump. I worked only from the files in the folder and did not touch the database.

**Data dictionary (Excel).** It keeps Austin's four tabs and headings.
- It covers all 16 live tables and their 188 columns, plus the `v_site_current` view.
- Notes give the old name wherever a table or column was renamed.
- The backup table gets one line saying don't use it.
- Session, statement and bill rows each use one made-up example, so Latoya can follow the sums down the page.

**ERD (PDF).** It fits on one 11x17 page. It shows every live table, its keys and all 33 joins, with the many side marked. Dashed lines are joins the database doesn't enforce.

**Odd things.** There are ten, each starting with "Odd:" in Notes, so you can filter for them. These need an answer from someone:

1. **Yasmin, suspended ports:** the uptime sum ignores port status. EGR01-04 only counts as down while a fault that counts as down is open on it; otherwise it scores 100%. Does it have one open?
2. **Yasmin, overlapping faults:** if an excluded fault and one of ours are open at once, the whole overlap is excluded. Is that what you want?
3. **Kimberly, electricity reimbursement:** the script pays on billable kWh only. Your email says kWh delivered. Which do the agreements say?
4. **Kimberly and Elijah, late bills:** a utility bill entered after the statement run never reaches that statement. The electricity cost is then too low, and a net host's share can be too high.
5. **Elijah, bill corrections:** if you correct a bill's period end date in your sheet, the mart adds a second bill and keeps the first. Corrections to the start date, bill date or file name don't carry over at all.

**Please check**
- The script that loads the lookup tables (`load_dims.py`) wasn't in the folder. Those descriptions come from Austin's notes and his 2024 dictionary.
- "Personal data?" follows Austin's list. I also noted that `driver_key` follows one person around, so session lists by driver should be treated as personal.

Files are in output/:
- mart_data_dictionary_2026.xlsx
- mart_erd_20260512.pdf
