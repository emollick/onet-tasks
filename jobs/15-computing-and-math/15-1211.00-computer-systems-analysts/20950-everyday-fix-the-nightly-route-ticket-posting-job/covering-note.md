Wei,

The posting job is fixed, and the database has Monday, Tuesday and Wednesday posted once each, with the stock numbers corrected. Every ticket line matches the three handheld files. The write-up is a page and a half.

**What broke:** RouteTap 6.0 changed the row format, so the job stopped at the first ticket from an updated handheld. It also saved lines as it went, so each rerun posted the early routes again. That put $10,309.77 in duplicate charges in LinenBill.

| | Tickets | Total charges | Left to invoice |
|---|---|---|---|
| Mon 6/8 | 68 | $14,345.14 | $14,070.14 |
| Tue 6/9 | 64 | $12,662.26 | $12,345.26 |
| Wed 6/10 | 59 | $12,500.58 | $12,500.58 |

The gap on Monday and Tuesday is Alder House's two tickets on invoice 48341. I left those exactly as Carmen had them.

**Before tonight's 8:30 run**
1. Back up the live database and script. Check that `SELECT MAX(line_id) FROM ticket_lines` on the live database still gives 420781. If it's higher, someone has posted since your copy, so don't overwrite it.
2. Copy in both files, keeping the same owner and permissions.
3. Run `/usr/bin/python3 /srv/linenbill/route_post.py --help` on the server. I tested on a newer Python than your 3.10, so this confirms it loads there.
4. Move the three old files from the inbox to the archive, then turn cron back on. If one gets left behind, rerunning it won't post anything twice.

**Carmen should wait for tonight's run before invoicing.** Thursday closes the billing week. Check that the log shows "done" with 0 skipped.

**What works differently now**
- **All or nothing:** one bad row, or a file that doesn't match its own trailer totals, stops that whole night. The log says why, and you can rerun it once it's fixed.
- **Pressing the button twice:** the second press reports success and changes nothing. I tested this with eight runs at once, and also tested a file with both handheld formats.

**For Carmen:** two driver notes might affect bills: Juniper Table ("2 bags short") and Tall Pine Pub ("stains on 4, credit?"). I posted both as the handheld recorded them. Details are in the write-up.

The lines I added are stamped as posted June 11 at 12:00, which is a time I set by hand to mark the repair.

Files are in output/:
- route_post.py
- linenbill.db
- Route_Posting_Writeup.docx
