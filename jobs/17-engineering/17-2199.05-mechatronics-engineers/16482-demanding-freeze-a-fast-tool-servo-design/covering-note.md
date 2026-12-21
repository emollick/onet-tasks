Leilani,

The design workbook and the four-page freeze memo to Patricia are ready. On calculation, one configuration does the job, but 3,000 rpm has to go. Please talk to Gary before Friday.

**Configuration**

| Item | Choice |
|---|---|
| Motor | VCM-19 |
| Blades | 0.51 mm |
| Sensor | Kestrel CP-125, front pocket |
| Diamond tool | DT-500-10 |
| Finish feed | 6.0 µm/rev |
| Spindle speed, 1.50 and 2.25 D | 4,800 rpm |
| Spindle speed, 3.00 and 3.75 D | 2,125 rpm |
| Spindle speed, 4.50 to 6.00 D | 1,775 rpm |

**Why not 3,000 rpm.** The tool moves twice per turn, so 3,000 rpm drives L-07 at 100 Hz. The tap test shows its resonance at about 102 Hz. Form error would be 3 to 12 times the limit with these parts, and the heavier motors push the lathe harder.

**Where it stands**
- **Form error:** the worst SKU is 0.389 µm against 0.40 µm with the lathe warm. From a cold start, 11 SKUs in the 2.25 D family reach up to 0.409 µm, so I propose not cutting 2.25 D in the first four hours.
- **Hours:** 4,951 of the 5,000 available, so 1 % more volume uses up the margin.
- **Not met:** one speed for all SKUs (R6) and 24.5 s per lens (R5). Lenses take 16.7 to 37.5 s. I propose a volume-weighted mean of 24.1 s instead; we are at 23.7 s.
- **Drive current:** 1.28 A, right at Scott's limit with nominal parts. It could reach 1.50 A if every part tolerance goes the wrong way.
- **Biggest risk:** 2.25 D at 4,800 rpm. If it fails on the lathe, we are 279 hours short.

**Agreements needed**
- **Gary and Chidi:** R5 and R6.
- **Gary and Maria:** the cold-start rule.
- **Scott:** the current in the worst case.
- **Chidi:** re-centring the toric programs on the mean meridian (PS-0388) and using the 10° tool. The CP-125 runs out of range with today's programs.
- **Maria:** how I read the R3 adding-up rule. On the strictest reading, the worst SKUs land about 0.001 µm over the limit.

**Before Alice orders**
- There are no prices in the files, so the memo does not cover cost.
- Nothing has been cut yet. The memo lists nine checks with pass limits to complete before a lens is cut for sale.
- Blade stiffness is calculated, so it should be measured as soon as the parts arrive. The workbook has a cell for the measured value.
- Aluminium expansion, blade fatigue and tool clearance are my own figures. They are marked orange in the workbook.

Files are in output/:
- FTS_L-07_Design_Workbook.xlsx
- FTS_L-07_Design_Freeze_Memo.docx
