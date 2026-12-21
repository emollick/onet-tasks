Pedro,

I've put together the Word report for design review and the Excel file behind it. Each of the four parts has a material on your lists that meets every limit in section 4. None of the penciled ones does.

| Part | Pick | Why the penciled one is out | Weight | Cost (target) |
|---|---|---|---|---|
| Cover | AP-320 PC/PBT | PC has no 5V rating, is brittle at −20 °C, and cracks with sunscreen/DEET/quat | 0.90 kg | $6.19 ($7.00) |
| Contact carrier | AP-425H glass-filled PBT | Nylon grows too much with moisture | 0.10 kg | $0.77 ($1.00) |
| Contact fingers (2) | C70250 TM02 copper alloy | C17200 makes twice the allowed heat and is over on cost | 0.01 kg | $0.37 ($0.70) |
| Post tube | 6061-T6, 1/4 in wall | Right alloy, but the 1/8 wall is too weak at the weld | 2.45 kg | $21.15 ($25.00) |
| **Total** | | | **3.45 kg** | **$28.48 ($33.70)** |

**Three things need settling, and the first two affect parts of the drawing you consider fixed:**
1. **Base weld:** The 3/16 fillet doesn't keep up with the thicker post. By my hand calculation it has a factor of about 1.7 against breaking, and usual aluminum practice is at least 1.95. I recommend a 1/4 in fillet, which gives about 2.3.
2. **Base plate:** At 3/8 in, aluminum looks overstressed next to the weld. Aaron should run it in FEA before you freeze the callout. I estimate it needs 5/8 in, which adds about 0.5 kg.
3. **RoHS and REACH:** None of the supplier lists shows compliance. Get the declarations, plus a UL card for AP-320 in your green, before tool kickoff.

**Also worth knowing:**
- **No real backup for the cover:** The next best resin crazes in the wipe test and is over on cost. Ask Nathan about a second PC/PBT.
- **Carrier resin:** AP-425H is only a one-line note on Nathan's list. I assumed its strength matches AP-425, so he needs to confirm.
- **Dock weight:** I can't confirm the 14 kg total because most of the other parts have no weights in your files.
- **Tube quote:** Yolanda's quote from Taft expires April 2.

The weld filler strengths I used are standard reference values, not from your files, so Aaron should check them. His callouts are on one page of the report, and the weld size and plate thickness are marked as waiting on items 1 and 2.

Files are in output/:
- RD-1_Material_Recommendations.docx
- RD-1_Material_Selection_Data.xlsx
