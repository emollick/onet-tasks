**Bogue Phalia Healthcare Linen Cooperative, Leland, MS**
**Notes: RFID to PlantLedger, Tue 9/22/2026, 9:00**

In the room: George Clark (GM), Curtis Marquez, Leilani Ortega, Nicholas Palmer (notes). On the phone: Ama Li (Tallis, ReadBridge), Sean Fuller (Corvane, PlantLedger).

**Settled**
- Pilot reads are good. From Mon 11/2 the readers replace hand counts of tagged linen for the three pilot accounts.
- No new licenses or modules this fiscal year. No custom program in the middle that we would have to look after.
- Billing rules don't change. See Leilani's write-up.

**Action: RFID specialist, due Tue 9/29**

Work out how ReadBridge ties into PlantLedger and write it up. Two things back:

1. **Interface specification (Word).** Ama builds the export job from it and Sean sets up his side from it, so neither should have to call us. Cover:
   - how the two systems connect, and why that way
   - which read events post to PlantLedger, as what, and which don't
   - every field: where it comes from and how it is converted, with the code tables
   - timing
   - re-runs, duplicates, rejects, and tags or sessions we can't place, and who here picks each one up
   - what has to be set up or changed, and by whom, before 11/2
2. **Sample import file (.csv).** The whole pilot day, Mon 9/14, in one file, built to your spec. Sean loads it in the test company, which will be set back to the start of 9/14. It's our first file there. In the spec, list any event you left out of it and why, and any tags you couldn't count.

Curtis and Leilani will read the spec too, so keep the front part plain.

**Files**
- ReadBridge_3.2_Events_and_Export.pdf
- PlantLedger_7.4_Transaction_Import.pdf
- Read_Points_Leland.xlsx
- Tag_Registry.xlsx
- PlantLedger_Master_Extract_2026-09-18.xlsx
- How_Counts_Get_Posted_Today.docx
- pilot_events_2026-09-14.jsonl (one event per line)

Nicholas
