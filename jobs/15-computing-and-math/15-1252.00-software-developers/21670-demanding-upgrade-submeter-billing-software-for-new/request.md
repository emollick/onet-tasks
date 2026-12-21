**#mallocate** · Tuesday, June 16, 2026

**Stephen Murray** (Director of Operations), 8:52 AM
Good morning. I am assigning you version 4.8.0 of mallocate, our submeter allocation program. The current release is 4.7.2, and the source is attached.

Field Services has begun replacing the DL-16 logger channels with Corvane M400 meters. Harkness Mill was changed over on May 27 and most of Tillinghast Dye House on June 3. Calder Street Works will follow. Both kinds of meter will be in service for the rest of the year, so the program must handle either, including a point that changes partway through a cycle.

**Tariq Crabtree** (Field Services), 9:04 AM
I have attached the Corvane interface document and our changeout log. The gateway files are in the June readings archive, in their own folder next to the logger files.

**Martha Little** (Billing Manager), 9:11 AM
Billing needs three further things from this release.

1. The LeaseLedger import file must move to layout version 3. The specification is attached.
2. A full cycle must run in under one minute.
3. The open tickets must be resolved, apart from the one deferred to 5.0. On T-231, I need an answer I can send to the owner.

The May cycle has been issued. When 4.8.0 is run on the May readings, it must return the allocation figures exactly as issued, because the owners' auditors rerun past cycles. The issued files are attached.

Ms. Howell has keyed the June utility bills, and they are in the source archive. I have attached the printed bills and Exhibit C of the metering agreement for reference.

**Stephen Murray**, 9:20 AM
Thank you both. Please deliver the following by end of day Thursday:

- `mallocate-4.8.0.zip`, the complete source with configuration and tests, run with the same command as today
- `alloc_2026-06.csv` and `LEDGER_2026-06.txt`, as produced by 4.8.0 for the June cycle. Billing will issue the June statements from these on Friday.
- `release_note_4.8.0.docx`, two pages at most, addressed to Ms. Little and me. It should say what changed, answer T-231 and tell Billing what it needs to do.

**Martha Little**, 9:23 AM
Thank you. I will be at the owners' meeting until Friday, so please make the note complete enough to act on without a call.
