Heather, the portal model is done as one Excel workbook with live formulas. It meets every rule from the 13 May meeting, and only one of the 18 combinations we could have built does.

**The setup**

| Item | Choice |
|---|---|
| Antenna | Halden HA-9065C, all 24 |
| Mounting heights | 18 in low, 50 in high |
| Power into each antenna | 28.87 dBm target; reader steps put each antenna between 28.88 and 29.11 |
| Radiated power (EIRP) | At most 35.11 dBm, against the FCC limit of 36 |
| Reader settings | 30.00 to 31.25 dBm by port, listed on the Antennas sheet |
| Shield panels | B, C, E, F and G |
| CL-400 cable | 9 runs: Lane 3 left low, all of Lane 4, all of Lane 6. The other 15 are CL-240. |

- **Margin:** with the terry load (642 lb), the hardest check points are the cart center at shelves 3 and 5, at 6.0 dB. With flat linen the lowest is 9.7 dB.
- **Other combinations:** the closest alternative, 24 and 50 in, needs more power than the reader can push down the longest Lane 6 run. The HA-6100C always needs more than the 30 dBm allowed into an antenna.
- **Panels:** A has nothing beyond the wall. D isn't needed because distance alone keeps those tags 5.7 dB short of waking. At G, a rewash tag would be only 0.8 dB short without a panel.

**Before ordering or switching on**
1. **Laura, Lane 5 left high:** this 20 ft run is two joined pieces, but the schedule doesn't give the split. Can it be one piece? If not, Omar needs both lengths and a joining adapter. The other 23 cables have order numbers.
2. **Little power in reserve:** Lane 6 left low is 0.4 dB from the reader's maximum. A load much harder to read through than terry would break the 6 dB rule there.
3. **Between shelves:** the 6 dB holds at the 25 check points. In between, terry drops to about 4.2 dB at the cart center, and 2.6 dB at the very top. Those tags should still read, with less to spare.
4. **Stephen, rewash queue:** keep carts within about 6 ft of the Lane 6 portal line, or the end cart reaches past panel G. I scaled that off the drawing.
5. **Try one lane first:** floor and metal reflections aren't in the model. Test a full terry cart, then a cart in the next lane with and without its panel.

I calculated at 915 MHz, where the data sheets quote their figures. At the top reader channel the tightest point is about 5.9 dB. I listed six readers in case they aren't already in hand.

To try changes, edit the blue-on-yellow cells. Cable lengths are on the Antennas sheet and loads are on Inputs. The setup, cables, settings and panels all update, so once Omar has ordered, use the "Your choice" and "Force cable" cells to lock in what was bought.

The workbook is `output/clean_dock_portal_RF_model.xlsx`.
