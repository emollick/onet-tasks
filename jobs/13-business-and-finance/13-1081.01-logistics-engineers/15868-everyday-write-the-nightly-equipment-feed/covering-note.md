Walter,

The v2.0 spec for Judy is ready: one Word document, 27 pages, in the section order HTM-IT-07 asks for. It describes the feed as it runs today and replaces v1.3 in full.

I converted every row of the set for the 13th with the mapping rules in section 8, and all the fields they require came out valid. The row counts and control totals match the control file too.

**What GRH has to decide (section 12)**
Each point has a recommendation and an interim rule, so Hassan can start on January 26.
1. **Software version:** their field takes 10 characters and we can send 15. Seven pumps are over the limit now. I recommend they widen it.
2. **Description:** their field takes 40 and we can send 50. That affects 107 of the 175 units, and their system rejects long text rather than cutting it.
3. **Units that leave:** we send no removal row, so the loader has to infer it when a unit drops out of the equipment file. For GRH-owned units I recommend their staff decide each case.
4. **Starting history:** movements and work orders can arrive for units that left before their first load.
5. **Open recalls:** three units with an open recall are still in use on the floors.

The spec also says plainly that we don't supply acquisition cost, warranty end or the requester's name. We do hold purchase cost, but the data dictionary marks it as not for release to clients.

**For Igor to confirm before it goes out**
- The first resend of a night is `_R1`, and a night that was missed entirely is also sent under an `_R` name.
- The feeds desk starts resends only when asked. A failed Saturday or Sunday run therefore waits until Monday at 07:00.
- A data file with no rows shows 0 for both count and total in the control file.

**Please check**
- Richard and Timothy Simmons are both out. I put myself as author and Igor as feed owner.
- The issue date is January 14. If you send it later, change it on page 1, in section 1 (including the revision history) and in the footers.
- I had no phone number for Hassan or Igor, so Igor is listed through the feeds desk.

Judy needs it by end of day Wednesday, January 21.

Omar

Files are in /work/output:
- WCE-IS-GRH_v2.0_2026-01-14.docx
