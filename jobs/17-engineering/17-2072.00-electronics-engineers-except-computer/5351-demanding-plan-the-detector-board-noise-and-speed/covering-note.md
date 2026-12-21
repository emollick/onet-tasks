Brenda,

I've done the modification plan (6 pages), the calculation workbook and the marked-up schematic. One kit meets every limit in DSR-0812 except white flake on channel 1.

**What can't be met.** Channel 1 white comes out at 70.6 dB, and DSR-0812 asks for 72 plus 1 dB of margin. The noise is in the 1,550 nm laser, so no board change fixes it. The classifier needs about 62 dB, so I recommend moving the limit to 69 dB and telling Toledo now.

**Predicted at 58.1 °C and the new laser power**

| | Ch 1 today | Ch 1 modified | Ch 2 today | Ch 2 modified |
|---|---|---|---|---|
| Bandwidth, MHz | 1.37 | 2.27 | 1.35 | 1.49 |
| Black SNR, dB | 41.9 | 51.5 | 41.7 | 46.2 |

**The kit**
- **Op amps:** U-1192 goes in U1 and U-1187 in U2.
- **Bias:** each photodiode gets its own bias voltage.
- **Harness:** a new 0.45 m harness with Katherine's bracket. Channel 2 black cannot pass without it.
- **Board rework:** ten parts swapped and two added, with no track cuts or wire links.

**Piotr's clamp faults** are dark current in the channel 2 photodiode, which doubles every 10 °C. The new bias fixes them.

**Decisions needed**
1. Will Caleb accept 69 dB for channel 1 white?
2. Do you approve the bracket on all 64 machines? It is about 43 hours of fitting in total.
3. Will you release one board first, then the kits? I recommend it, because every modified figure is a prediction. The model does match Minh's bench data closely, including a trial it was not built on.

**Before kits are picked**
- **Part numbers:** nine resistor and capacitor numbers are marked with an asterisk. I inferred them from the BOM pattern, so Documentation should confirm them.
- **Channel 2 black margin:** if tolerances and op amp noise all go the wrong way, it falls to 44.7 dB. That meets the 44.5 limit but not the extra 1 dB.
- **Missing capacitor:** the bench data shows a bypass capacitor at the head that neither drawing shows. The modified board doesn't depend on it, but someone should look when the first head is opened.
- **Malia:** she must not power a modified board with J1 unplugged, because channel 1 will oscillate. Some of the pass limits in her table are my judgement and are marked so.
- **Paperwork:** ECN numbers and the new harness drawing are still to be done.

Files are in output/:
- DB-4417_modification_plan_Series8.docx
- DB-4417_calculations_Series8.xlsx
- DB-4417_markup_Series8.pdf
