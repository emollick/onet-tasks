I've built the workbook and the PFD, and the answer is to run arrangement C. It is the cheapest of the arrangements that make Emeka's flake spec and stay inside nameplate and Joan's utilities.

| At 8,000 lb/h | A | B | C | D |
|---|---|---|---|---|
| Hourly total | $133.62 | $157.89 | **$99.09** | $96.46 |
| PET lost, lb/h | 170 | 240 | 85 | 85 |
| Steam, lb/h (limit 2,600) | 2,064 | 1,846 | 2,352 | 2,123 |
| Polyolefin in product, ppm (limit 100) | 86 | **639** | 78 | 78 |
| Label film in product, ppm (limit 200) | 171 | **1,508** | 94 | 94 |
| Label film into CR-370, ppm (limit 250) | 171 | **1,508** | 94 | **934** |
| Result | Passes | Out | **Run** | Out |

- **A (Kevin's preference):** it works, but costs $34.53/h more than C, about $273,000 a year. Ahead of the hot wash, the air classifier throws away 114 lb/h of PET on glued labels. After the dryer it throws away 28 lb/h.
- **B:** it misses the flake spec on polyolefin and label film, and puts too much film into the crystallizer.
- **D:** it is $2.63/h cheaper than C, but the crystallizer would see nearly four times its film limit. Andre's trial at 600 ppm fused film on the paddles.

I ran the Line 2 case through the same method. Its steam, water, caustic and key product flows match the Line 2 sheet to within rounding.

**Margins on C**
- **Feed rate:** SF-310 reaches nameplate at about 8,315 lb/h. Above that C is out, and the workbook switches to A with a warning that the balance and PFD no longer apply.
- **Polyolefin:** SF-310 has to remove at least 99.81% to hold the spec. The trials averaged 99.85%, and the worst run was 99.83%.
- **Steam:** 248 lb/h is left under Joan's limit, and CR-370 is at 91% of its steam duty.

**Before Samuel starts on Monday 21 December**
- **Sign-off:** drawn, checked, approved and "by" are blank on the PFD, and so are prepared and checked on the workbook. I worded Rev A "Issued for design", as on Line 2, and dated it 11 Dec 2026.
- **Classifier fan:** the files don't say where BL-306 sits relative to the cyclone. I drew it on the cyclone air outlet, so someone should check the skid in Building 4.
- **Plant air:** no file gives a demand, so I did not check Joan's 120 scfm. It does not affect the choice.
- **Sewer:** I counted the sink-float overflow plus the liquor in the filter reject. Water in the floats and fines goes out with the rejects. The other assumptions are on the "Notes and checks" sheet.

Files are in output/:
- Line3_Wash_Dry_Arrangements_and_HMB.xlsx
- PFD-3-001_RevA_Line_3.pdf
