Fatima,

`genload.c` is finished and all eight bench cases end where FD rev C says they should. It builds with no warnings, and the log and summary come from the code in this hand-off. In `genload.h` only `gl_t` changed. It is bigger now, so rebuild everything that includes the header before Jesse loads it.

| Case | Ends | What the log shows |
|---|---|---|
| C1 | ONLINE | 4 starts: 2 day SOC, 1 top-up, 1 quiet-hour. 3 normal stops |
| C2 | ONLINE | Overcrank after 3 tries. F4, F3 and F2 shed on SOC. After reset they restore in order at about 10 % SOC |
| C3 | ONLINE | Load start on the second crank. F4 sheds 5 s after the extra 20 kW and returns at 18:29, when there is room |
| C4 | OFF | Low oil trip 2.9 s after the pressure is lost, then reset |
| C5 | LOCKOUT, 0x0080 | Sync timeout at 30 s, then full cooldown |
| C6 | OFF | Welded KG keeps the engine running until it opens, then cooldown, lockout and reset |
| C7 | ONLINE | First reset ignored, second accepted. Feeders return 30 s apart |
| C8 | OFF | Quiet stop, HAND restart from cooldown, then AUTO stop after 45 min plus 60 s |

Generator peaks above 48 kW (57.6 kW at worst, in C2) last 0.3 s or less, as FD section 9 expects. My own timing and random-input tests also pass. They caught one bug, now fixed: the module would not go to LOCKOUT while the E-stop was still pressed.

**Two choices of mine for Randy to confirm**
1. **PCS setpoint limit:** `pcs_chg_kw` stops at ±60 kW, the range in the signal list. Linh will see this in one C3 row (t = 604.9 s), which shows -60.0 against a 66.2 kW load. KG is open there, so the PCS isn't using the value.
2. **KG closed in COOLDOWN:** the cooldown time doesn't run and fuel stays on until KG opens. FD 6.2 only says "cooldown stop", but 6.4 warns against cutting fuel with KG welded.

**Two gaps in the FD, for Randy before Friday's test if possible**
1. **KG opens by itself while ONLINE:** there is no rule or fault bit for this. The module stays ONLINE with the engine running, `kg_cmd` on and no alarm, while the battery carries the camp.
2. **Engine trips with KG welded:** section 7 still counts the generator as available, so SOC shed stays off. In my test all four feeders were still on at 6 % SOC, and the BMS opens at 5 %.

I built both as written. Jesse should watch for them in the yard, because the bench cases don't cover either one.

The history line in `genload.c` has the WO number but no date or initials. Please add those at release.
