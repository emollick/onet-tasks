Maxine,

UG-14 Rev 3 and the calculation workbook are ready. Rev 3 is one page, dated 12/2026, with the approval left blank. I checked the layout in LibreOffice, not Word, so give it a quick look before it goes to Terry.

**What changed**
- **Maximum lengths are much shorter.** Of the 27 lengths in Rev 2, 22 drop and 5 stay at 400 ft. For example, a 5 ton unit on a 25 kVA pad with 4/0 goes from 260 ft to 85 ft. Anything already laid out from Rev 2 should be rechecked.
- **What sets the length:** Voltage drop sets most of the lengths under 400 ft, largely because of the charger load. Flicker sets 25 kVA pads at 3-1/2 ton and up, 37.5 kVA at 5 ton, and 50 kVA at 5 ton with 350. They are marked VD and FL.
- **Bigger pads add little length.** With 4/0 and a 5 ton unit, 50 kVA gives 225 ft, and 75 or 100 kVA gives 230 ft.

**Minimum trench length for 10,000 A, feet**

| Pad kVA | 1/0 | 4/0 | 350 |
|---|---|---|---|
| 25 | none | none | none |
| 37.5 | none | 5 | 10 |
| 50 | none | 15 | 30 |
| 75 | 25 | 50 | 80 |
| 100 | 35 | 75 | 110 |

**For Floyd:** A house 12 ft from a 75 or 100 kVA pad is over 10,000 A with all three cables, at 11,200 to 17,800 A. A new 25 kVA pad gives 5,000 to 6,900 A. The "Fault at length" sheet gives the figure for any trench length.

**Please check before you sign**
1. **Note 9 is my addition.** It sends short runs from reconditioned or older pads to Engineering. EG-07 uses new pads only, but our lowest-impedance rebuilt 50 kVA needs 10, 25 and 45 ft, against none, 15 and 30 ft in Table 2. Strike it if you don't want it.
2. **Note 8 is also mine.** If a run is too short, it tells crews to use a smaller cable where Table 1 allows, or call Engineering.
3. **50 kVA with 1/0 only just earns "none".** It comes to 9,962 A at zero trench. A future pad below the 1.77% lowest impedance we've received could change that.
4. **UG-15 and UG-16 haven't been brought onto the new EG-07 yet.** They will be in the same reprinted book, so their lengths may not agree with this page.

Note 4 now has the new limits and the charger. I shortened notes 1, 2, 3 and 7 and the drawing to fit the page, without changing what they say.

I left out pole units, shop rebuilds, and inverter and soft-start compressors, as EG-07 directs. That leaves 51 pads and 45 nameplates.

Files are in output/:
- UG-14_Rev3_Service_Lateral_Lengths.docx
- UG-14_Rev3_Calculation.xlsx
