Maxine,

The database is built from Sunday night's export. All nine of Delia's months match her report to the cent: 363 orders, $1,387,209.93. **The site can't go live until decision 1 below is settled.**

**Decisions I need by Monday, November 16**
1. **Can Adaeze and I add four things the pages can't do yet?** The contract has no way to:
   - save a new password
   - open a customer account
   - log stock received, written off or sold
   - bring back a repair that has no return date

   Every customer has to set a new password, so without the first one nobody can sign in. I recommend adding all four by November 18, and moving the cutover if passwords aren't working by noon on November 20.
2. **Do we keep the 25% extra on jobs of four days or more?** The old system billed it: about $205,000 over the last 12 months. The new site, as specified, doesn't. I recommend keeping it, once Delia confirms the rule.

**Oversold:** there are seven items. The first is urgent: we are 20 garden chairs short from Saturday, November 21, the day before cutover. The other six run from December 5 to January 19. The note has times, orders and a fix for each.

**One record to confirm:** order 42027 had its pickup typed as January 2026. I corrected it to January 2, 2027, from the days billed. That uncovered the New Year's Eve dance floor shortage, so James should confirm the date with the customer.

**Card numbers:** 16 notes held customers' card numbers, most with security codes. I kept them out of the new database, but the old system and every copy of the export still have them.

**How I tested it**
- I recalculated the shortages and 300 random availability checks separately, straight from the export. All matched.
- About 40,000 random changes were allowed or refused exactly as James's rules say.
- When twenty people confirmed the same tables at once, only the seven orders we could fill went through.
- The catalog answers in about 10 ms.
- I also ran the loader on a deliberately broken export. It finished and listed the bad records for a person to check.

**Assumption:** trucks come back on schedule, because the old system doesn't record actual returns.

I added one file you didn't ask for, `calico.db.report.csv`. It lists every record I changed, merged, set aside or left out, and why. The loader writes a new one on cutover night.

Everything is in `output/`:
- cutover_note.docx
- schema.sql
- load.py
- calico.db
- calico.db.report.csv
- queries/

Jacob
