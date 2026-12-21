**#hw-eng** · Tuesday, August 18, 2026

**Walter Santiago** 9:52 AM
Need you on this today and tomorrow. Everything we design to for PCIe is HS-014 Rev C, from 2018, and nobody in this group has built past Gen3, me included. The new module and the new accelerator card both talk Gen5. I want us caught up before the hardware session Thursday at 2:00.

**Walter Santiago** 9:54 AM
Three things:
1. HS-014 Rev D, Word. Replaces Rev C. Covers 8, 16 and 32 GT/s. Go through every Rev C rule and keep it, change it or drop it, add what's missing, and say why each time. Ruth starts layout from it Friday and the rest of us will be learning from it.
2. Excel workbook with the numbers behind it: loss per inch from Susan's coupons, the loss budget, and SX-7 rev F pair by pair at all three speeds. Live formulas, we'll reuse it on the next board.
3. Memo to me, Word, two pages max. Can rev F run Gen4 as built? What would Gen5 take? What should we design the SX-8 for? What do we still not know?

**Omar Alexander** 9:58 AM
fyi had a Gen4 card in an SX-7 for two days straight last week, 16 GT/s the whole time, no drops. log's in the data pack. so I think we're already there on Gen4

**Susan OBrien** 10:01 AM
My notebook from Memphis and the coupon day is in the folder, with a quick look at the two laminates. The s4p files are raw off the VNA. Ruth's panel drawing has the strips.

**Keith Fernandez** 10:06 AM
from product: the SX-8 cameras will push about 17 GB/s into the accelerator in J9, up from 7 today. J12 stays as it is. The accelerator people say their 2028 card is Gen6. can we design the board for that now and be done with it?

**Walter Santiago** 10:08 AM
Answer Keith in the memo. Same for Omar.

**Walter Santiago** 10:09 AM
I'm at a customer's mill until tomorrow night with no signal. Use what's in the folder and your own judgment.
