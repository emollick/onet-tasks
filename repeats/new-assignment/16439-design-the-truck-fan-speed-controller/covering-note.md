The fan speed controller (`fan_ctl.c` and `fan_ctl_cal.h`) and the design workbook are done. All the VC-CF650-117 targets are met, but only in simulation: I ran the compiled code against the drive model fitted from the June stand runs. No truck or stand has run it yet.

| Target | Limit | Result |
|---|---|---|
| Settling, slowest case at each input speed (800 / 1400 / 1900 / 2400 / 2900 rpm) | 22 / 18 / 15 / 13 / 13 s | 15.7 / 9.9 / 8.4 / 7.1 / 7.7 s |
| Overshoot | 45 rpm | 20 rpm |
| Gain margin | at least 6 dB | 10.3 dB |
| Phase margin | at least 50° | 65° |
| Set-point slip heat at rest | 3.0 kW | 2.99 kW |

**Grade loop energy**

| | New drive | Old clutch |
|---|---|---|
| Engine brake off (costs fuel) | 0.996 kWh | 1.013 kWh |
| Engine brake on (no fuel) | 0.491 kWh | 0.020 kWh |

Please don't quote the 1.6 % fuel difference as a saving, because the temperatures came from the old truck. The slip heat rule costs about 0.15 kWh of the new figure. On the climb most requests fall inside the blocked range, so the fan runs at its top edge.

**To raise on Thursday**
1. **Drive overspeed on engine brake:** Norvane allows 3100 rpm at the drive continuously, and up to 3400 rpm for 60 s. Your 2800 engine rpm is 3220 at the drive, so a long descent goes past that. The fan controller can't prevent it.
2. **Above 2900 rpm input is extrapolated:** the stand stops there. At 3220 rpm, the fully engaged fan is only about 47 rpm above the blocked slip heat range.
3. **Slip heat while passing through at 3220 rpm:** it peaks at 5.01 kW, against Norvane's 5.0 kW short-time limit.
4. **Only one drive was tested:** if a drive responds 15 % less to duty, the 2900 rpm step down takes 13.5 s against the 13 s limit.

**Choices to check**
- **Purge:** the 45 s starts when the engine passes 500 rpm. Norvane's duty rate limit uses the first 4.5 s, so 95 % duty is held for 40.5 s.
- **Engine off:** duty ramps down to 0 % at that same rate instead of dropping at once.
- **Slip heat margin:** the set-point holds 20 rpm above the exact edge, so ripple doesn't push the fan over 3.0 kW.

The other choices are on the Notes sheet.

**For Lawrence:** both files compile clean against his unchanged header with gcc and clang, in single precision. I didn't have the CEC2 target compiler, so that build is still to be checked.
