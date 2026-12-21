Dear Ms. Thompson,

The Preliminary data sheet for the QT75-48S12 is attached: PDS-1187 Rev 1, dated 18 September 2026, 14 pages. It replaces ADS-1187 Rev 1 and is confidential under NDA BT-26-0332. It describes hardware Rev C, which is what we supply until Rev D replaces it.

**Two points need action in your power section before your September 24 review:**

1. **Cooling.** In natural convection at 65 °C, the bare module is limited to 3.70 A, below your 4.5 A. With our heat sink kit HSK-QB13 the limit is 5.65 A. Please fit the kit or equivalent cooling, and measure the baseplate in your own enclosure.
2. **Cold start.** Below -20 °C the module may not start with 4,700 µF and more than half load. At -30 °C and full load, 7 of 8 modules started. We have not tested your 72 % load. Either hold the load to 3.1 A or less until the 12 V output is in regulation, or reduce the total capacitance to 3,300 µF. We plan to correct this in Rev D.

**Your three requests**
- **Limitations:** Section 9.1 gives all five, with the workaround and plan for each. Section 9.2 applies them to your row controller.
- **Changes from the Advance sheet:** Section 11 lists them all. The main changes for the worse:

| Item | Advance sheet | Now |
|---|---|---|
| Typical efficiency, 48 V, full load | 92 % | 90.8 % |
| Maximum full-load ripple | 120 mVpp | 148 mVpp |
| EN 55032 conducted emissions | Class B with external filter | Class A with our recommended filter; Class B needs a second choke |

- **Status, dates and price:** These are in sections 10 and 12. Qualification is not complete.
  - Rev C samples are available on 28 September 2026 and Rev D samples on 15 January 2027. Production release is 14 May 2027.
  - Budgetary prices are USD 71.80 each for your 300-unit pilot and USD 57.90 each for releases of 1,200. The heat sink kit is USD 6.85.
  - These prices are valid to 31 December 2026, before your deliveries, so please ask Ms. Perkins for a firm quotation. To ship on 1 June 2027, we need the order by 9 March 2027.

**Please confirm:**
- Does your battery bus stay between 18 and 65 V, with the output left at 12 V? I assumed both.
- Does your equipment need EN 55032 Class A or Class B?
- Can the controller idle below 0.5 A, or does it switch the module through On/Off? Each brings in one of the limitations in section 9.

Sincerely,

Omar Reid
Senior Electronics Engineer
Bexley-Thorne Electronics Corporation, Las Cruces Design Center

Attachment: output/PDS-1187_Rev1_QT75-48S12_Preliminary_data_sheet.pdf
