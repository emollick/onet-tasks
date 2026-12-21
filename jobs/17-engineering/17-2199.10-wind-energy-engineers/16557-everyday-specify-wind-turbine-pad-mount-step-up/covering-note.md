I've finished both files: the GSU purchase specification in Word (31 pages with the three attachments) and the backup calc in Excel with live formulas. They are ready for Amber Abebe's check. I reviewed the spec as a LibreOffice PDF, not in Word itself. In Word, select all and press F9 once so the contents page and cross-references refresh.

| Value | Result | Basis |
|---|---|---|
| Nameplate | 3,300 kVA | 3,111 kVA at the turbine, corrected for 1,482 m and 32 °C average, needs 3,270 kVA |
| Nominal impedance | 6.25% ±7.5% | The turbine breaker's 50 kA limit needs at least 5.97%; Caleb's study holds up to 6.50% |
| Factor A / Factor B | $3,070/kW / $890/kW | Exact values are 3,066.12 and 886.20 |
| Quantity | 47 | 45 installed plus 2 spares, in lots of 16, 15 and 16 |

The usual 5.75% impedance would give 51.9 kA and fail. The 6.0% in the study passes with almost no margin.

**For Amber to check: my design choices where the inputs were open**
- **HV terminals:** these are 600 A deadbreak, because loop current reaches 427 A. The loop bus, bushings and ground path are set at 16 kA for 0.5 s, against a 15.0 kA maximum.
- **Switch:** it needs a 16 kA fault-closing rating, or fuse let-through data proving a lower rating is safe. I allowed the second route because switches of this type may be rated lower.
- **Cold start:** natural ester is solid or nearly so at -34 °C. Units must energize at that temperature, and bidders state the lowest temperature for operating the switch and fuses. Operations will have to live with that limit.
- **Relay curve:** I wrote out the standard U3 formula for bidders. Please confirm it matches Caleb's relay.
- **My own figures:**
  - 5-year outdoor storage for the spares
  - first-unit tests done by December 17, 2027
  - review and notice periods
  - some test limits, such as the tank leak test and power factor
  - minimum base width of 88 in, worked out from Matt's 4 in bearing rule

**Before the January 6 release**
1. **Matt Stephens:** the inputs give conduit sizes but not positions, and I assumed the pad opening is centered on the base. I suggest sending drawing 26118-C-DWG-0120 with the bid package.
2. **Katherine Griffin:** three items border on commercial terms: the warranty period, DAP delivery, and the use of A and B for losses above guarantee. The purchase order needs matching wording.

The spec does not name the turbine supplier or type, cite the prime contract, or show the Owner's energy value, discount rate or duration table. The calc does contain them, so it must stay in house.

Files are in output/:
- 26118-E-SPC-0007_RA.docx
- 26118-E-CAL-0014_RA.xlsx
