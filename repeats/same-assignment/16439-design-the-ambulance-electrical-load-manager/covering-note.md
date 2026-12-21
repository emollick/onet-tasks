Cheyenne,

`load_mgr.c` and `load_mgr_cal.h` are ready for Terry, and the design sheet for Opal is five pages. The code meets FR-214 on the bench and in my own checks, except for one case in 07 that no logic can fix. It builds clean on the desktop with gcc and clang, but it hasn't been through the BCM-24 compiler.

**Opal's two questions (page 1 of the sheet)**
- **Fast idle is 1200 rpm.** Hot output there is 281.4 A against the 278 A needed. 1150 rpm misses by 3.2 A.
- **On a hot night with everything on, the crew loses the USB outlets and the inverter, so no blanket warmer.** Both go within about 25 seconds of parking and stay off. Going to the 1250 limit would not save the inverter.

**June 30 call on Christian's bench**

| | v2 | New |
|---|---|---|
| Hold-offs, all outputs | 60 | 6 |
| Inverter hold-offs | 18 | 2 |
| Inverter time off | 37 min | 39 min |
| A/C hold-offs | 5 | 0 |
| Secondary warning light hold-offs | 8 | 0 |
| Deepest net discharge (limit 5 Ah) | 0.82 Ah | 1.46 Ah |

With either sensor dropped, the new logic stays within the same limits.

**Things to know before Friday**
- **Long waits at red lights:** the longest light in the log is 45 s, so I stretched the stops to 60 s to cover FR-214-16. Any one stop at 60 s is fine. With all ten at 60 s, the A/C goes off for 12 minutes on the way to the call.
- **Thin margin:** a truck drawing about 3% over the load list also loses the step and ground lights, then dome high.
- **After the flash:** Terry should check the climb to 1200 rpm on 0001, and stud voltage and current at a hot scene.

**Questions for you and Opal**
1. Can FR-214-07 be limited to "until critical is shown"? Hot, at curb idle with no fast idle, base plus class A alone outruns the alternator by 21.5 A. With everything on, the buzzer sounds at about 2 minutes and 5 Ah is passed at about 5. I recommend accepting that and telling crews the buzzer means Park, brake set, foot off the pedal.
2. Should the inverter stay off during transport? I kept it off because Wexmere's crew wanted it to stay off rather than blink. Changing one calibration value brings it back for that leg, but discharge at the lights then reaches 2.67 Ah, close to the 3.0 Ah point where loads start going off again.

I also included my check program and the stretched log, so Christian can rerun them.

Minh

Files are in output/:
- load_mgr.c
- load_mgr_cal.h
- S153_load_manager_design.pdf
- tests/test_fr214.c
- tests/call_60s_lights.csv
