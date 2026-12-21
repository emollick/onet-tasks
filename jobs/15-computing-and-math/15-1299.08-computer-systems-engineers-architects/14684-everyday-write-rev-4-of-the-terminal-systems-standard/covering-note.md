I've finished SIS-014 Rev 4 in Word and the sizing workbook in Excel. All 64 terminals come in under Daniel's ceilings, at approved prices that hold until September 30.

| Class | Terminals | Reference terminal | Build | Ceiling | Primary / backup circuit, Mbps |
|---|---|---|---|---|---|
| A | 15 | Carlisle | $135,270 | $159,500 | 100 / 50 |
| B | 28 | York | $61,100 | $74,000 | 50 / 12 |
| C | 21 | Clearfield | $39,930 | $44,000 | 25 / 6 |

- **Scanning with no circuit:** the dock has to keep scanning for 8 hours, up from 2. That rides out 76 of the 80 circuit outages in 2025.
- **Waivers:** 4.4, 5.3 and 6.1 each had three or more, 19 in all. I rewrote them so those waivers aren't needed. Clause 7.2 (access point height) has only two, so I left it alone.
- **Not priced:** fiber optics for the uplinks, because they aren't on the approved list.

**To settle before the Board meets on Friday, March 20**

1. **Patrick: can 56 terminals be off MPLS by December 31?** The contract ends then, but OR-11 gives terminals until 2029. I added clause 6.6, which moves them to fiber by December 31 whether or not they have been refreshed.
2. **Doris: do Bethlehem, Cheektowaga, Milton and Richfield have what Class A needs?** They move up from Class B. They need a second equipment room circuit, 12,000 BTU/h of exhaust and a second cable entry. Their builds would overload a single circuit and the Class B exhaust.
3. **Fatima: is the list of traffic allowed between segments right?** S-1 calls for a list but doesn't give one. I drafted it under section 9 from what the devices need.
4. **Piotr: can Class C terminals keep one spare dock and one spare yard access point on the shelf?** P-2 doesn't list them, but OR-5 wants a failed one working again within 4 hours. They are in the Class C price. Someone on site also has to be able to reach the mount.

**Nicholasville:** it is Class B with one IDF, and its build is $55,710 against a $74,000 ceiling. Test cellular there before ordering, because it needs 12 Mbps. It is one of 25 Class B and C terminals with no test yet.

**My assumptions**
- The three-month backup circuit test in clause 6.13 is my figure.
- I took "working week" in OR-7 to mean all hours outside the OR-8 windows.
- I took "everything waiting" in OR-4 to mean scans and photos. Dimensioner images also clear within the hour if software distribution and camera viewing pause.

The approval line in the standard reads "Pending" until the Board acts.

Files are in /work/output:
- SIS-014_Rev4_Service_Center_Systems_Standard.docx
- SIS-014_Rev4_Sizing_Workbook.xlsx
