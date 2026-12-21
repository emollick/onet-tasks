I've completed the parameter sheet (PS-2417 Rev 1), the control loop diagram (84-21760) and the loop calculation (LC-2417). One parameter set meets R1 to R14 by calculation, but R13 holds only if motor current is removed between moves.

| Requirement | Wheel lifted | Laden, rolling | Limit |
|---|---|---|---|
| Speed loop crossover | 18.7 Hz | 18.7 Hz | at least 16 Hz |
| Speed loop phase margin | 56.4° | 61.2° | at least 50° |
| Speed loop gain margin | 13.8 dB | 13.7 dB | at least 10 dB |
| Highest gain from 50 Hz up, mode moved ±6 % | −10.1 dB | −10.0 dB | −6 dB or lower |
| 5° step, settling time | 0.235 s | 0.234 s | 0.30 s or less |
| 150 N·m load, deflection | 0.22° | 0.21° | 0.5° or less |

The laden 180° move at 28 V finishes in 2.28 s against the 2.5 s limit. I set the two filters as notches at 91 and 107 Hz, because the resonance is at 96.2 Hz lifted and 102.6 Hz laden.

**Please act on these:**
1. **Holding current (R13), before Tuesday's test.** RMS motor torque is 1.68 N·m against 2.2 N·m, using the CRS-2417 assumption of no current at rest.
   - The SDC-36 manual extract shows no function that removes this current. In simulation it stays on, up to about 82 A peak, and RMS torque rises to 2.7–2.8 N·m.
   - Please ask Norvane whether firmware 4.12 has a standstill function.
   - Emeka should record motor current for at least 10 s after one laden 180° move, before any repeated moves.
2. **Current limit (P2.04).** Please do not raise it above 103 A peak on the truck. The planetary reducer's 85 N·m peak rating sets this limit.
3. **Reducer life.** The laden move loads the planetary reducer to 57–64 N·m for 28 % of the duty, and its continuous rating is 45 N·m. CRS-2417 does not cover this, so the supplier should confirm it.
4. **ME-2417-04.** The measured laden stiffness is 724,000 N·m/rad, 11 % above the calculated value and just outside its ±10 % band. The data sheet should be updated.

**For Emeka:** load each filter's coefficients before setting its enable to 1. The grey rows are unchanged.

I dated the documents August 24. The prepared, checked and approved fields are blank for signature. The step times do not include CAN delay. Backlash is also left out, as CRS-2417 directs.

Files are in output/:
- PS-2417_Parameter_Sheet_Rev1.xlsx
- 84-21760_Control_Loop_Diagram.pdf
- LC-2417_Loop_Calculation.pdf
