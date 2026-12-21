Gerald,

The as-built record and the updated equipment register are ready for Mark to check. All six read points passed acceptance, and all 18 antennas are inside the FCC limits. The record is 13 pages, with the connection diagram on page 4. The register has 60 new Phase 2 rows (29 to 88), and the Phase 1 rows are unchanged.

**Know before June 29**
- **Door 7 cables:** ANT-24-3 and ANT-24-4 are at 29.9 dBm against a 30.0 dBm limit. A shorter cable or a different type there could put them over, so Mark's crew should replace those cables like for like. I noted this in both files.
- **Door 7 east post:** the upper antenna is on port 3 and the lower is on port 4, the reverse of the other two portals. It was left that way on purpose, and the record and diagram show it as wired.

**Gaps to close**

No source gives these, so the record lists the first four as not recorded:
1. Who holds the reader MQTT passwords and the Fleet Manager login? I think Alice would know. Without them, a replacement reader can't be set up at night.
2. For EDGE-02, what circuit feeds it, what are its gateway and time server, where is its configuration backed up, and how does it connect to the linen system? (Alice)
3. Which side holds each photo-eye, and which holds its reflector? (Mark)
4. What are the four enclosure serial numbers? They are blank in Floyd's log.
5. Did Floyd mean to leave RDR-23 without a receive threshold? The other three four-port readers are set to -72 dBm. I recorded it as exported.
6. Where is the 10 ft cable bought for the deleted repair bench antenna? It isn't in the log, so it has no register row.

**Assumptions**
- I dated the record 2026-06-22, your due date. All signature and date lines are blank, including mine.
- Where the log gives no separate install date for a part, I used the day its read point was installed.
- I listed Redbird as maker of the shield panel, with the 12-month term for fabricated items.
- The spare antenna (SPR-001) has no install date. Mark should confirm that his system accepts a blank there.
- On the register's Notes sheet, I changed only the "Last change" line.

Leticia

Files are in output/:
- RFID-AB-002_Rev0_As-built_RFID_Phase2.docx
- RFID_equipment_register.xlsx
