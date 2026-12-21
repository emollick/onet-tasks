I've finished the fit screen for Astrid and the customer guide, AG-114 rev A, which runs to three pages. Of the 15 live requests, 12 pass: 8 Fit and 4 Conditional, worth $695,120 a year at list.

**The main results**
- **Biggest by value:** plastic flake sorting ($127,800), the road ice sensor ($117,600) and the fiber power meter ($74,400).
- **Conditional:**
  - The thulium laser monitor needs a filter in front of the detector.
  - The FT-NIR is short of light at one end of its range.
  - Skin hydration is medical and the HF alarm is life safety, so both wait on Stephen Kim.
- **No:**
  - The CO2 sensor, at 20,000 a year, needs 4.26 µm, and no KD part sees past 2.6 µm.
  - The singlet oxygen glow and the drone range finder have far too little light.
- **Our own ideas:** plastic film thickness, ammonia slip and fiber Bragg grating readers all come out as Fit and are in the guide. Their light levels and quantities are my typical figures, so they are kept out of the total.

The workbook runs on live formulas and reproduces the worked example in CN-12. If a change alters a verdict or part, the front sheet re-sorts and flags any reason that needs rewording.

**To settle before anyone quotes**
1. **FT-NIR:** how much total light reaches the detector with a sample in? CN-12 counts noise only from the weakest light, but an FT instrument sees all wavelengths at once. At the full open-beam level the margin would drop from 1.5 to about 0.2.
2. **Plastic sorting:** is 900 a year detectors or machines? I read it as detectors. At list, 1,000 detectors cost $112,000, less than the 900 they want.
3. **Brass strip temperature:** can their amplifier hold its offset? The uncooled part passes, but 1 °C of strip is only about 27 nV at the detector. The one-stage cooled part is the safer choice.
4. **Methane finder:** would they heat the roof box? If it stays above −25 °C, a $46 part replaces the $142 one, and the yearly value falls from $56,800 to $18,400. The guide says so openly, so check Astrid is happy with that.

**Before Lucas publishes**
- Stephen Kim should see the skin moisture and HF alarm entries. They are printed as Conditional, with "talk to us before you design it in".
- The silicon guide offers an evaluation board. I found no sign of one for KD, so this guide asks customers to send their numbers instead.

Files are in /work/output:
- KD_fit_screen_2026.xlsx
- AG-114_KD_guide_revA.docx
