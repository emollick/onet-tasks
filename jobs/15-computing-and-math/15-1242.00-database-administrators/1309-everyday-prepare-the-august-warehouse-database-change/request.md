**MEMO**

**Shingle Creek Cold Storage**, Minneapolis

**To:** Database administrator
**From:** Selam Welch, operations systems
**Date:** Tuesday, August 18, 2026
**Re:** August change packet for the WMS database

Hi,

It's that time of the month again. I signed off on seven change requests for this Sunday, August 23. They're the ones marked "Approved - Aug 23" on the Open tab of the request log, 26-028 through 26-034. Leave the parked one and the two new ones alone.

Could you go through the manual pages for each of them and put together the packet? Same three files as always:

- `2026-08_wms_change.sql`
- `2026-08_wms_backout.sql`
- `2026-08_wms_runsheet.docx`

Tyler is running it again, and he'll be on his own with it at 1:30 in the morning. Plain steps, please, and tell him what he should see and what to do if he doesn't. The blast freezer crew will be scanning and the temperature gateway will be writing the whole time, so keep those moving like we always do.

What's in the folder:

- `change_request_log.xlsx`: what everybody asked for
- `wms_schema_2026-08-17.sql`: schema dump from yesterday
- `prod_checks_2026-08-17.txt`: row counts, sizes and timings Tyler pulled yesterday
- `pg16_manual_pages.pdf`: the manual sections we use for this
- `db_change_procedure.docx`: our house rules
- July's change script, backout script and run sheet, so this one looks like the last one

Don't run anything on production. If you want to load the schema into a scratch database and try things out there, go for it.

If I could have it by end of day Thursday, Tyler gets Friday to read it through and ask questions.

Thanks!

Selam
