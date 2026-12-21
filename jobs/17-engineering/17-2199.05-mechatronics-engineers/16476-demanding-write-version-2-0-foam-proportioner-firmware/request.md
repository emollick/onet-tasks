**FP-6 firmware meeting, Wed Feb 11 2026, shop office**
Tunde, Keoni, Samuel, Billy, Emeka, me. Typed up between calls, sorry for the state of it.

- Spec is frozen at rev C. Nicole's five trucks are the first upgrades, Billy does them in her yard March 2. Tunde wants no second trip.
- Emeka has the PC simulator and the hardware interface file done. The real-board half isn't written. He has the AVR compiler and will build and flash the bench unit Monday the 23rd from whatever is in the folder, so it has to be all there.
- Nobody wants to patch 1.8. Start clean. It's in the folder only so you can see what the field units do now and how they store things.

**ACTION, you: write FP-6 firmware 2.0. Due Fri Feb 20.**

What I need back, in one folder called `fp6_v2`:

1. The C source. Application files that run against Emeka's simulator, plus `hal_avr.c` for the real board. Finished code, commented so Emeka can look after it when you're on something else.
2. The trace CSV from each of the five scenarios in `scenarios.txt`, made with the code you're handing in. If you ran extra ones, include those and the scenario text.
3. A design note, Word or PDF, five pages at the most. It goes to me and Samuel, and Billy gets the upgrade part. In it:
   - how the firmware is put together and the numbers behind the choices that matter (memory, power loss, pump cycling)
   - anywhere the spec can't be met as written, what you did instead, and what you want me to decide
   - every open FW ticket in the service log: what caused it and whether 2.0 fixes it
   - step by step, how Billy takes a field unit from 1.8 to 2.0
   - what still has to be proved on real hardware

Don't change `hal.h` or `hostsim.c`. Samuel and Roger are both out until the 23rd, so if something isn't in the folder make the call and write down what you assumed.

I have the dealer meeting Monday and will read the note first, so put what I need to know at the top.

Glenda

Glenda Tidwell, Engineering Manager
Boxelder Skid & Pump, Inc., Rapid City
