Mason,

The design for the replacement card (I've called it CPU-2R) is done, along with its program. It has been checked only in simulation; no hardware exists yet. In simulation it printed line 3's recorded tickets character for character, and 24,236 simulated power cuts damaged nothing. Section 8 of the report sets out the bench and frame tests that come before coffee.

**For Paul:** a faster processor won't tighten the weights. The controller shuts the gate 1.85 ms after a weighing, and about 0.017 lb runs through in that time. The scale only weighs every 133 ms, which is worth up to 1.2 lb, and one jog adds about 2.3 lb. What may help is turning line 3's JOG wheels from 25 to 15. You can try that this week on the old card.

**What you should know**
- **E05:** the old program has a fault that can cause E05 even with a good battery. The new card removes it. After an E05 on an old card, have PREACT, TOLERANCE and bulk distance put back, not just zero and span. A factory PREACT of 4 instead of 6 is why line 2 ran heavy.
- **Setting up a card:** electricians load a line's settings from the panel. If a card later fails, they move one chip to the spare and the settings go with it.
- **Old printer:** keep line 3's old printer with its old card until the new one is proven. The old card can't drive the new printers.
- **Program chip:** it is rated for 10 years, not 15, so plan to change it around 2034. The settings memory is good for the full 15.

**Before ordering on October 2**
- Listed parts come to $114.37 a card, or $686 for six. The bare board isn't on Cheryl's list and still needs a source and a price.
- We need to check the chip details in section 7 against current data sheets. They come from my own knowledge, not your folder.
- We also need to compile the logic file in WinCUPL, which I didn't have.
- Dwight should recheck U6 pin 1 on the old card. His list can't be right there, and the new list doesn't carry the error over.

**Questions for you**
1. Can we test the first card in line 4's idle frame before line 3? I assumed yes. If it passes, it could stay there and get line 4 running.
2. Do you want line 4 back sooner? A used $24 processor chip would probably revive its old card, but that breaks your new-parts rule.

Files are in output/:
- CPU-2R_design_report.docx (changeover page is section 9)
- CPU-2R_connections_and_parts.xlsx
- BC40T.PLD
- BC40_R5.bin
- BC40_R5_changes.lst
