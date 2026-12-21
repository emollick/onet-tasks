Hi Aaron,

Thank you, and please thank the crews. The design specification (17 pages, Word) and the Excel workbook behind it are ready. On paper the design meets everything in revision B, with three things below to settle. Nothing has been built or bench-tested yet, so the specification ends with a check for each requirement on the first boards.

The board is built around the STM32U575 processor from Marvin's list. Unit 2-07 at the Terminal dock had the busiest stretch in the log, so I sized everything to it.

| | Your limit | Design |
|---|---|---|
| Days on one battery | 50.4 (42 plus 20 %) | 56.9 |
| Cellular data, busiest month | 400 MB | 319 MB; 388 MB if every file packs as badly as Liam's worst |
| Parts for one board | $125 | $122.24 |
| Processor busy, worst second | 50 % | 38 % |
| Flash and RAM free | 30 % each | 50 % each |
| Beacon contact closes | 100 ms | 41 ms |

**Three things to settle.** None of them stops work on June 8.

1. **Can your server unpack the waveforms?** The data plan only works if they are sent packed with Liam's lossless routine; unpacked, the busiest month is 557 MB. I didn't have the server's interface, so section 11 says what the unit needs from it. Could Wei confirm by June 8?
2. **How tall is the 2,200 uF capacitor (TEA 20-0150)?** Marvin's list doesn't say. Parts like it are often about 16.5 mm, and Steven's limit is 14 mm. If it is too tall, shorter ones would have to come from off the list.
3. **Can Marvin add one small inductor, 2.2 uH, by July 17?** The processor needs it and it isn't on his list. I allowed $0.30. Without it the unit still works, at about 53 days on a battery.

**Two behaviors to know about**
- The morning self-test shakes the geophones well past the normal alarm level. The beacon and trigger are held off for about 5 seconds while it runs.
- Over USB, a laptop can read the files but not change them, so it can't damage a recording in progress.

**Assumptions and checks**
- My assumptions are marked where they come up in the specification, and most are in yellow in the workbook. The one Liam should measure first is the 60 seconds I allowed for each GNSS fix.
- Liam also needs to supply the self-test limits for frequency and damping.
- I worked from your papers, not the manufacturers' data sheets. Section 4 lists what Steven should check as he draws.

Liam can change any blue number in the workbook, or pick another processor, and the budgets recalculate.

Files are in output/:
- CVM-3_design_specification.docx
- CVM-3_design_workbook.xlsx
