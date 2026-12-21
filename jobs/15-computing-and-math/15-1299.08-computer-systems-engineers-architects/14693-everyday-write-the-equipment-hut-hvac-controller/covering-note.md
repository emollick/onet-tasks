The controller, the settings for all nine huts and the Grabill replay are done. The replay gets through the storm with no generator trip. I tested only against Sven's simulator and my own simulated checks, not on a real RTU or on Python 3.9.

**Sunday the 28th at Grabill, from the replay**
- **5:18 pm:** mains drop and everything opens on that scan. The generator picks up 20 seconds later.
- **5:23 pm:** unit A starts, alone, after its 5 minutes off. The lag unit stays locked out for as long as the generator is on.
- **11:48 pm:** the hut goes back to utility. Everything opens again, and A restarts at 11:53.

| Simulator summary | |
|---|---|
| Generator trips | 0 |
| Both compressors on generator | 0 min |
| Hut temperature | avg 79.0 F, max 84.9 F |
| Compressor A | 57.3 h, 8 starts |
| Compressor B | 11.0 h, 7 starts |
| HVAC energy | 198.8 kWh over 78 h |

**Run hours:** Both compressors ran together for only 1.4 h, and free cooling covered 9.5 h. Grabill's equipment heat takes about all one unit can do in hot weather, so the lead ran nearly nonstop on the 27th and 28th. A has far more hours than B because rev 3 makes the 9:00 changeover wait for the cooling call to end. That could take more than a day in hot weather.

**Randy:** I also tried a 4-hour outage at about 95 F. One unit held Grabill to about 86 F with no trip. The top of the program has a "start here" page with what each mode means and what to check if a compressor won't start.

**Generator limits (rev 3, 9.5)**
- **One compressor:** Grabill, New Haven, Ossian and Woodburn. Woodburn misses the limit for two by only 0.1 kW.
- **Two compressors:** Churubusco, Huntertown, Leo, Monroeville and Roanoke. Churubusco drops to one if its DC load grows by about 5 A.

**My calls where rev 3 is silent**
- **Welded contactor:** at a one-compressor hut, a stuck compressor counts as the one allowed on generator, so the other waits. If the current switch is wrong and nothing is really running, that hut gets no compressor cooling until mains return. You would see UNIT_x_STUCK.
- **RESET:** it must be pressed after the smoke clears. It doesn't shorten the 30-minute wait after a unit fails.
- **Hydrogen:** the 10-minute hold starts over after an RTU restart.

**Questions before the other eight load**
1. **Sven:** does GEN_ON come on at Monroeville when the trailer is feeding the hut? The survey shows only an inlet box. If it doesn't, the controller will see no AC and keep both units off.
2. **Monique and Pamela:** is New Haven acceptable on generator? Its DC plant makes about 52,000 BTU/h, and I estimate one 5-ton unit removes about 44,000. It will likely pass the 80 F contract limit in a hot outage.
3. **Monique and Pamela:** is the lag start point right for Huntertown and New Haven? At a 75 F set point, the second unit waits for an 80 F average for 3 minutes, so rack intake can pass 80 F even on mains.

When Churubusco's damper is fixed (WO 26-1187), change `econ_b` to `true` in `sites.json`.

Files are in output/:
- hut_controller.py
- sites.json
- grb_replay.csv
