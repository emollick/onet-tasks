**Ticket HW-1187: DW8 power supply spec**
Opened by: Kimberly Yang, DW8 program
Queue: Hardware Engineering
Opened: Mon Jan 12, 2026
Due: Tue Jan 20

Hi hardware folks!

We need the power supply spec for the DW8 control box. Nicole is sending it to two power supply houses for quotes on Thursday the 22nd, and they'll quote exactly what it says. The DW4 supply is too small, and this time the backup is going inside the supply. No more external UPS, yay.

Two things please:

1. The spec, as a Word doc, laid out like the DW4 one (SMD-PS-0041, attached). Sophia has reserved SMD-PS-0058 for it, rev A, and the part number is 310-0058. Joe will sign it off. Include a block diagram of the supply configuration and the pinouts for J2 and J3. You can pick the pin order.
2. The power budget behind it, in Excel with live formulas. Emma's load list will change again (the stereo camera is still pre-production), and Joe wants to see where each number came from.

One supply has to cover both builds, 8 cameras on 24 V boats and 4 cameras on 12 V boats.

Oh, and Raymond needs the breaker size for each kind of boat so he can warn the installers. The DW4 spec has a line for that, so just put it in the same spot.

Attached:
- Emma's power and thermal requirements
- her load list, r5
- Joe's budgeting guide, HDG-07
- Raymond's boat survey from last season
- Pamela's power-on capture from last week, since the drives and the compute module both jump at startup
- the DW4 spec

If you have to make a call on something, make it and say so in the workbook. The spec itself should read clean for the vendors.

Thank you!! Kimberly
