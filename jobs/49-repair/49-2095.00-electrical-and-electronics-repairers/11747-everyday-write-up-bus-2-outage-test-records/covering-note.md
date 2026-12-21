Sophia,

The SUB-3 Bus 2 test records and the updated register are ready for your review. There are 13 records, TR-26-028 to TR-26-040, behind the index. The review line is blank on every one.

**What the records show**
- **In service:** all 12 devices now in service on Bus 2 test within limits as left.
- **F24, old breaker (YNV1107-07, HVB-032):** rejected, code 3, result C, on HOLD.
  - The C phase bottle broke down at 14 kV, and at 15 kV on the retry. The test is 27 kV.
  - It opened in 58.6 ms as found and 49.4 ms after lubrication. The limit is 45 ms.
- **F24, replacement (YNV1107-12, HVB-033):** all readings in limits, code 1.
- **F23 breaker:** code 2. B phase contact resistance was 96 µΩ as found and 43 µΩ after the finger cluster repair. It is due again 30 Jun 2027, not 2029.
- **F22 relay:** tested at Rev C as found and Rev D as left, all in limits.
- **M2 and tie breakers:** result B, each for an open cubicle item.

**Register**
- **F24 swap:** each breaker keeps its asset number and history. HVB-032 is now at the HV Shop, out of service. HVB-033 is at 52-F24, in service.
- **Closed:** DEF-25-11 (F21 shutter) and DEF-26-06 (F22 Rev D).
- **Still open:** DEF-26-03 (M2 door gasket). There was no gasket on hand, so one needs ordering.
- **New:** DEF-26-07 (tie cubicle heater dead) and DEF-26-08 (rejected F24 breaker).

**Please check before you sign**
1. **Priorities:** I set both new deficiencies to priority 2, within 90 days. The heater can be changed with the breaker racked out. The rejected breaker is already out of service, but the spare stall is empty until it is repaired. Change DEF-26-08 to 1 if you want it expedited.
2. **M2 inspection item 10:** Wayne gave no code for it. I entered D because the gasket is still torn.
3. **Preparation date:** I used 15 Jun 2026, the day the work order opened. Correct it if you want a different date.
4. **F23 relay:** one 51P C phase run did not operate because a test lead was off. Following HVM-210, I entered the good run and noted the lost one in the remarks.

I made two small changes to the forms. "Same as found" spans the As left cells where nothing changed, and the last index row holds a key to the codes for the insurer's engineer.

Files are in output/:
- SUB3_Bus2_Test_Records_Jun2026.xlsx
- HV_Maintenance_Register.xlsx
