**Ticket SD-2026-031**
**Opened:** Mon 2 Feb 2026 by Amber West, Strain Data, Nordhem Cultures, Inc., Minneapolis
**Type:** Change to existing tool
**Needed by:** Fri 13 Feb 2026

**Request: make strainq easier to use**

strainq.py is the command-line tool the labs, Quality and Regulatory use to look things up in the strain genome database. The searches are fine. The way you have to ask for them, and what comes back on the screen, is not. People are working from sticky notes, and some have read a blank result the wrong way.

Please rework the interface. I collected comments from users over the winter and marked each one In or Out. Everything marked In should be dealt with in this version. My notes are in the last column.

What has to stay as it is:

- The old options keep working, with the same output. Every call in the svc-strain crontab and in the weekly safety screen script has to produce the same file it does today.
- Same identity and coverage cutoffs by default, and the same hits for the same cutoffs.
- One file, Python 3.9, standard library only. Don't change the database.

Please hand over:

1. `strainq.py`, version 2.0, ready for Randy Castro to put on the server.
2. `strainq_quick_guide.docx`, updated to match as SD-G-014 Rev D. Two pages at most. It's for bench people who use this a few times a month, so use examples they would really run.

Attached:

- `strainq.py` (current, v1.6)
- `strains.db` (copy of the live database)
- `strainq_comments.xlsx`
- `putty_log_2026-01-28.txt` (Joyce Chavez and Patricia Jenkins using it, so you can see what they see)
- `crontab_svc-strain.txt` and `weekly_safety_screen.sh`
- `strainq_quick_guide.docx` (Rev C, 2021)

Amber
