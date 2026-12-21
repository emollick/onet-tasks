Walter,

The v2.0 spec for Greendale is ready. It is one Word document, 29 pages, in the HTM-IT-07 section order, and it replaces v1.3 in full. It describes job version 31 as it runs today. I ran the mapping rules against the files for the 13th. Every row maps, and the control totals agree.

**What Judy will notice**
- **Two fields don't fit their layouts.**
  - Software version can be 15 characters and they allow 10. Seven pumps are over on the 13th. I recommend they widen the field, because a cut version number reads as a different version.
  - Description can be 50 and they allow 40. That affects 107 of the 175 units, and cutting it is safe.
- **Three fields are marked "not supplied":** acquisition cost, warranty end and requested by. DepotTrak does hold our purchase cost, but the data dictionary says it is not released to clients. The spec says only that we don't release unit cost.
- **Released units just disappear from the equipment file.** Their loader has to mark them as removed, and the spec gives the rule.
- **Go-live needs action now.** Our feed has no history, so movements for units that have already left would fail in an empty CMMS. I recommend they keep every nightly set from now on and load them in order before March 2.

There are eight open points for Greendale, each with a recommendation. Most need an answer by January 26, when Hassan starts.

**Please have Igor confirm before it goes out**
1. On a night with no rows, does the control file show a hash total of 0? The spec tells Hassan to accept 0 or empty.
2. Is the first resend of a night that was missed completely named `_R1`? I read the job file that way.
3. Can a GRH-owned unit drop out of the feed because its contract ended or it went out on a swap? The spec tells Greendale to check these by hand and not mark them removed.

**Other points**
- The 10% row-count drop that stops a load is my suggestion, and the spec labels it that way.
- Richard and Timothy are gone from the document. Support goes to the feeds desk, with Igor named as owner.
- We have no phone or e-mail for Hassan, so I ask for them in the open points.
- The document is dated January 14. Change the date if you issue it later; it appears in the footer, document control, the revision history and the file name.

Omar

Files are in /work/output:
- WCE-IS-GRH_v2.0_2026-01-14.docx
