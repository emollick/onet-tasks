Christine,

The Gen 2 light engine meets all of PRS-0417 by calculation, at 133.7 W against 180.9 W for Gen 1. The design workbook and the LED placement drawing (DXF and PDF) are attached. The drawing's CHECKED box is blank and needs a signature before release.

**Selected design**
- **LEDs:** 648 Halvorsen HO-3030G, 324 on each of two identical boards.
- **Circuit:** 12 strings of 54 LEDs, six strings per board.
- **Driver:** Tennant Ridge TR-150-C105, set to 0.85 A.

| At 25 °C, lowest-flux LEDs in the bin | Gen 2, calculated | Requirement |
|---|---|---|
| Delivered flux | 24,063 lm | 24,000 to 25,500 lm |
| Efficacy at 277 V | 180.0 lm/W | 170 lm/W |
| Efficacy at 120 V | 175.9 lm/W | 165 lm/W |
| Cost | $84.02 | $85.00 |

**Why this design:** it has the lowest input power of the 168 arrangements that meet every requirement.
- **Sunmere SM28-L2:** it would use about 6 W less at a similar cost, but it keeps only 81.5 % of its flux in the hydrogen sulfide test; 95 % is required.
- **TRX drivers:** they are more efficient, but their extra $9.15 leaves money for fewer LEDs, and the result is at least 1.7 W worse.

**Where the margin is thin**
- **Flux:** it is only 63 lm above the minimum, because we asked for the lowest power. If the prototype measures low, each 10 mA step on the driver adds about 270 lm and 1.6 W.
- **Life:** L90 calculates to about 99,900 h, but with 10,000 h of test data we may claim only 60,000 h, exactly the requirement.
- **Cost:** $0.98 remains. The total leaves out the wiring from the driver to the two boards and assembly scrap, because R10 does not name them.

**For Theresa, before copper release**
- Please check the LED's cathode corner and pad polarity against the full Halvorsen data sheet. Our extract does not say which corner is notched.
- Take the connector pad positions from the part 41226 land pattern. The drawing shows polarity only.
- The + and - bus runs on the STRING layer are a guide for single-layer copper, not finished routing.

**For the prototype:** please have flux, input power and driver case temperature measured. The driver has the longest lead time, 12 weeks. The LED and driver quotes both expire December 31.

Gregory

Files are in output/:
- BL24_Gen2_light_engine_design.xlsx
- BLD-20431_RevA_LED_placement.dxf
- BLD-20431_RevA_LED_placement.pdf
