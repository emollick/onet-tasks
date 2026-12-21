**WORK ORDER WO-26-0817**
**Queue:** Quant and Analytics
**Opened:** Mon 10 Aug 2026, 1:42 PM
**Requester:** Maria Romero, SVP Capital Markets, Calico Basin Acceptance Corp.
**Priority:** High. Needed Fri 21 Aug
**Subject:** Build the credit curve library (QL-07) and run 2026-B through it

Typing this between calls, sorry.

We need QL-07 built. Capital Markets, Finance and Pricing each run their own default curve and no two agree. I want one library that estimates default and prepayment from our own loan tape and projects any set of notes. Soo-ah's requirements doc has the calls, the conventions and the tables. Please stick to it, other people are coding to those names.

First use is the 2026-B pool. The base case goes to the rating agency on the 28th and gets tested against the triggers in the term summary, so the monthly timing matters to me as much as the lifetime number.

Hand over:

1. `calico_curves`, a Python package with its tests and a short README on how to run it
2. `curves_2026Q3.xlsx`, the results workbook, tables T1 to T6
3. A model note, Word or PDF, four pages max

Two things people will ask about:

- Sharon Hill (CFO) has seen 20.15% lifetime default on 2026-B from the current tool. Whatever you get, she'll want to know why it moved or why it didn't. That's the bridge table.
- Lantern Mesa. Lucas and Wayne disagree and the thread is attached. I need one answer in the base case, and the reasons in the note.

Selam Wilson in Finance will use the same library on the whole book for the September reserve, so it can't only work for this pool.

Attached: July tape and dictionary, the 2026-B pool file and term summary, the developer purchase agreement (the two articles that matter), Svetlana's cutover email, Legal's letter log, the Lantern Mesa thread, Ryan's current tool with its output, and QL-07.

I'm in New York through Thursday and won't be picking up. If something's unclear, make the call and say so in the note.

Maria
