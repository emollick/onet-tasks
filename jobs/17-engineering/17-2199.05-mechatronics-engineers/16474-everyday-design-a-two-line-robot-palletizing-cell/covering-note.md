I've drawn the Bay 4 cell as M-4110 Rev A (DXF and a two-sheet D-size PDF) and built the pallet pattern and sizing workbook. The design meets every ENG-STD-014 Rev C clearance and sizing limit I checked.

| | C24 (Line 1) | Q12 (Line 2) | G4 (Line 2) |
|---|---|---|---|
| Cases per pallet | 80 (4 layers of 20) | 64 (8 layers of 8) | 45 (5 layers of 9) |
| Product weight, max 2,500 lb | 2,432 lb | 2,253 lb | 2,138 lb |
| Loaded height, max 60 in | 50.5 in | 49.5 in | 46.75 in |
| Cases per pick | 2 | 1 | 1 |
| Buffer, needed / drawn | 193 / 198 in | 219 / 222 in | 171 / 222 in |

- **Robot time:** utilization is 53% with both lines running, against the 80% limit.
- **Light curtains:** they need 28.5 in and have 33 in.
- **Single picks on Line 2:** pairs of Q12 need a longer pick conveyor and more curtain distance, and then the pallet no longer fits. A pair of G4 is over the weight the robot vendor's cycle formula covers.
- **Q12 and G4 counts:** one more layer would fit under 60 in but goes over 2,500 lb, by 34 lb for Q12 and 65 lb for G4.
- **Tight spots:**
  - The aisle is 144.5 in against 144.
  - The far top-layer C24 position has 27 mm of reach to spare.
  - The robot's rear swing clears the Line 2 pick conveyor by 2.2 in.

**Questions for Thursday**
1. Gerald: does anyone need to get between the two lines? The new conveyors close off that 74 in strip, so you may want a crossover.
2. Raymond and Gerald: is 36 in wide enough for the path to the gate, HMI and panels? It runs between the south pallet stack and the fence.
3. Oscar: will one lift serve both lines? It would be at the cell 22 to 27 minutes an hour. Each buffer covers one pallet change, so if both pallets finish together the second line can stop.
4. Oscar: is the north pallet stack all right 48 in in from the aisle? That keeps station 1 in view from its request button.

**Before it goes to the vendors**
- I left Drawn by, Checked and Approved blank.
- I assumed the pick conveyor end stops are no more than 4 in high. That isn't on the drawing, so please tell the conveyor vendor.
- The request/reset stations and pallet-present sensors still need models.
- Open the DXF on the SH1 and SH2 tabs. The Model tab still shows Noah's M-4102 title block because I left his layers unchanged.

Files are in output/:
- M-4110_RevA_Bay4_palletizer_cell.dxf
- M-4110_RevA_Bay4_palletizer_cell.pdf
- M-4110_Bay4_pallet_patterns_and_sizing.xlsx
