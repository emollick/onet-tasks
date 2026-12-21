Guadalupe, both programs for CF4-2071 Rev B are done and ready for the CF card. I checked them on the computer, not on the machine or in the control. I ran every move against the blank, the jaw heights and the print. There were no rapids into stock, nothing went below Z-.780 outside the profile in OP10, and the finished shape matched the print. Tariq's DXF agrees with the print.

Both are marked PROVE-OUT with OW and Friday's date. Tool order, speeds and feeds are Helen's. The subprograms use O8240 to O8249, so your whole block is taken.

**For Logan before he loads:**
- **D13 is .0800 for both programs.** It's worked out for the tip at Z-.110 and isn't the tool radius. A bigger D13 makes a smaller chamfer. The other D values are plain radius, and all of them are in the headers.
- **The vise jaws need to stay clear of the six mounting holes** at X.75, X7.5 and X14.25, because T9 breaks out underneath. Helen's sketch looks that way, but it's not to scale.
- **OP20 facing stops at Z.150, .080, .015 and 0.** The .080 pass is the one that opens the nozzle holes. I picked that level so it doesn't leave a paper-thin skin.

**Where the sheet left it to me:**
- **Plus-only tolerances:** the nozzle counterbores and CIP slot are programmed to the middle, at 1.7524 and .5024.
- **Facing:** it takes four passes at a 1.500 step. Three passes at 1.75 would not cover the 6.25 blank.
- **O-ring grooves:** they are roughed down the middle, then both walls are finished with comp. Logan can adjust wall size with D14.

Cutting time is roughly 42 minutes for OP10 and 54 for OP20, before tool changes and pecking. About 33 minutes of OP20 is the grooves at Helen's 8 in/min.

The number log still shows both programs as RESERVED, so that needs updating on your end. I don't have the edge finder.

Files are in output/:
- O4118.NC
- O4119.NC
