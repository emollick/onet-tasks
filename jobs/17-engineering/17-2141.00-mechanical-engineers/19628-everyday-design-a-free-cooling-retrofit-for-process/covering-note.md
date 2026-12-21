Gerald,

The calculation workbook, M-602 and M-603 are ready for the August 27 review. Both sheets are Rev A, marked NOT FOR CONSTRUCTION. DRAWN and CHECKED are blank for you to fill in.

**Result**
- **Exchanger:** Selection B, GX-85-143, $41,900. C saves about the same on paper, but it is 10 in. too long for the floor and puts the condenser water pump over the ES-M-07 head limit. Its 14-week lead time also misses the Thanksgiving tie-in. A meets every limit but saves 36,000 kWh a year less.
- **Savings for Yolanda's plan:** 434,800 kWh a year net, or $22,400 at $0.0516. That is 32% of the chiller, tower and pump energy in the trend, after added fan and pump energy.
- **Pipe and pumps:** 8 in. on the process side and 10 in. on the tower side. The existing pumps work: worst-case condenser water head is 90.3 ft against 96.9 ft allowed.

| Mode | Hours | When it runs |
|---|---|---|
| Chiller only | 3,571 | All other conditions |
| Exchanger plus one chiller | 2,178 | Starts at 52 °F wet-bulb, stops above 54 °F |
| Exchanger only | 3,006 | At 300 tons, starts at 39.4 °F wet-bulb, stops above 41.4 °F; varies with load |
| No trend data (3/10/26) | 5 | No saving claimed |

**For the review**
- **How firm the kWh is:** If the tower runs 2 °F warmer than its tables, the saving drops 13%. If the exchanger also fouls by 15%, it drops 17%, to about 361,000 kWh.
- **No-cost option:** About 60,000 kWh a year is available without the exchanger, by lowering the tower setpoint from 72 to 61 °F. The exchanger's own gain over that is about 375,000 kWh.
- **Changes to existing controls:** The lead chiller's valves now stay open when it is off, because they fail in their last position. The chiller enables need rewiring so a power loss leaves a chiller available. I also used the capped stubs for a condenser bypass.
- **Tight fit:** The exchanger uses the full 7 ft 6 in. of east-west clearance, with nothing to spare.

**Needed from you and others**
1. Release the exchanger by **September 16** to have it on site for November 25.
2. Kestrel needs to accept up to 20 minutes below 60 °F condenser water during changeovers, and confirm which way the AO-3 signal moves. If they refuse, the changeover between the exchanger-plus-chiller and exchanger-only modes has to be redesigned.
3. Billy needs to confirm the condenser water pump drives will take a remote speed signal.
4. The valve supplier needs to confirm 80 VA or less per actuator. That is my limit, set to stay within the 500 VA spare.

I did not price piping, valves, controls or installation, so there is no payback figure yet. The workbook is 17 MB and may take a moment to recalculate.

Files are in output/:
- CUP_free_cooling_calculations.xlsx
- M-602_CHW_flow_diagram_free_cooling.pdf
- M-602_CHW_flow_diagram_free_cooling.dxf
- M-603_sequence_of_operation.pdf
