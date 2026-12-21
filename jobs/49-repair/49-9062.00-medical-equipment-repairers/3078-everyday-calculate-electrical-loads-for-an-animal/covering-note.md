Janet,

The load calc workbook and Gerald's one-page circuit list are attached. LP-2 can carry the rear wing, but not on the circuits as Bernice has them laid out. It takes six new circuits from LP-2, one from the MDP for the X-ray, and one re-pull.

| Design amps | Phase A | Phase B | Phase C |
|---|---|---|---|
| As laid out (floor autoclave, compressor and vacuum pump have no feed yet) | 81.3 | 52.0 | 69.2 |
| As we'd wire it, everything fed | 92.8 | 92.0 | 90.0 |

That leaves 7.2 A on the heaviest phase of the 100 A main, so there is little room for later additions.

**What fails as laid out**
- **Circuit 5 (Prep/Dental):** 24.1 A on a 20 A breaker. The dental cart gets its own circuit. Dropping the wet table instead doesn't fix it; the circuit is still at 20.1 A.
- **Circuit 7 (Treatment):** 25.0 A on 20 A. The ICU cage plate also calls for a separate circuit, so it gets one.
- **Circuit 11 (Pack):** 24.0 A on 20 A. The tabletop autoclave plate also calls for a separate circuit, so it gets one.
- **Circuit 8 (Treatment):** voltage drop only, 3.57%. Re-pulling it in #10 brings it to 2.24%, with no new circuit.

The floor autoclave, compressor, vacuum pump and X-ray have no feed today, so those four circuits can't be avoided. The vacuum pump uses the spare breaker in space 16.

**X-ray feed:** 60 A breaker, #4 wire, #8 ground. The usual #6 comes to 0.121 ohm against the maker's 0.10 limit; #4 comes to 0.087.

**To tell Bernice**
- The floor autoclave will work on 208 V, but at about 75% of its rated heat. Expect heat-up to take at least a third longer.
- The ICU cage, tabletop autoclave and dental cart plug into new outlets beside R9, R16 and R6. All existing outlets stay live.
- Nothing more should go on R9 or R10, because circuit 7 is close to the drop limit.

**Before Gerald orders Friday**
1. How far is it from the X-ray wall disconnect to the generator? The survey stops at the disconnect. #4 is good for another 21 ft; beyond that he needs a larger size.
2. What make and series are LP-2 and the MDP? The survey doesn't say, and he needs it to buy breakers.

Please send Gerald the floor plan with his list, since it uses the outlet and equipment numbers.

In the workbook, change only the blue cells. The "why" and "fix" wording and Gerald's PDF won't update if you do.

Sanjay

Files are in output/:
- LP-2_load_calc_job_26-004.xlsx
- Circuit_list_G_Rivera_job_26-004.pdf
