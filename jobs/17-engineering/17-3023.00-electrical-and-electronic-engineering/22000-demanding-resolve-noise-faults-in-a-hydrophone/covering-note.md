Aloha Teresa,

The report (five pages, with the one-page rework sheet at the back) and the workbook are done. I recommend releasing the rework for Monday, SN04 first, with the other eleven waiting until it passes. These figures are calculated. The noise model matches Malia's runs to 0.1 dB from 100 Hz up and 0.4 dB at 20 Hz, but no board has run with all the changes yet.

**What's wrong**
- **Low end:** this is thermal noise from R3. At 2.20M it is too small for the hydrophone.
- **Whistle:** the 12th harmonic of the buck lands beside the ADC's 6.144 MHz sampling rate. That sum predicts the line on all eight noisy boards to within 0.05 kHz. The four "clean" boards have it too, above the top of the record. It isn't assembly, so no reflow.

**What we change on every board, all from the drawer**

| Item | New value |
|---|---|
| R3 | 10.0M |
| R5 | 1.50k |
| R31 | 59.0k |
| R33 | 0 Ω fitted |
| Buck clock | core clock ÷ 128 (500 kHz) |
| Header sensitivity | about −176.2, set per unit |

**Why not the two fixes as proposed**
- **Malia's 100M:** it would clip in winter swell, and would already have clipped in 16 of the 24 wave bursts from May.
- **Zachary's 512 kHz:** it moves the whistle to somewhere below 340 Hz, where her SN09 run shows it at 130 Hz and just as loud. His other route, through PA12, is sound and is our fallback.

**Where we stand on the spec:** I expect every line to be met except self-noise at 100 Hz, at 35.2 dB against a limit of 32. No part we can fit gets there, because the hydrophone element and U1 alone come to 33. Line 4.4 (response) I can show for the electronics only.

**What I need from you**
1. Release the rework sheet.
2. Agree to ask Grace for a deviation to 36 dB at 100 Hz. The quiet level at Maili in May was 23 dB above that. A draft is in the report; please hold it until SN04's results are in, by about the 17th.
3. Get the bell jar back, for a run with the real element.
4. Ask Pali for a response curve to 40 kHz. Their sheet's ±1 dB is looser than line 4.4 allows.

**Two margins to watch:** battery life comes to about 126 days against 120, based on one board's current. The swell test has never been run on any board, so it is check 7 on the sheet.

Mahalo for the haupia.

Files are in output/:
- KR2_RevC_rework_report.docx
- KR2_RevC_rework_calcs.xlsx
