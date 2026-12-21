Carmen,

The Arroyo Blanco Rev B check is done, and the disposition is **Revise and recheck**. Rev B shouldn't go to Charles as it stands. The marked-up set (all seven sheets) and the filled-in QC-07 log are attached. There are 18 comments, and 13 are Priority 1. Each one gives Roger the fix.

**Most serious**
- **B4:** P-2 has no over-temperature stop. Without it, the pump's explosionproof listing is void.
- **B5:** The new FS-4 float is wired at 120 V straight into the wet well. It needs an intrinsically safe relay like the other floats.
- **B15:** The P-2 conductors were left at #10. They need to be #8, the same as P-1.
- **B2:** Moving the rack for Anna's comment left 3'-0" in front of the panel. Code needs 3'-6", so the rack moves 12 inches back north.
- **B3:** The load calculation still has the 20 HP motors. Corrected, it is 89.0 A, so the 100 A service is still adequate. Charles asked us to confirm that.

**Brenda: please don't order from the Rev B bill of material.** These items are wrong:

| Item | On Rev B | Should be |
|---|---|---|
| 1, enclosure | 304 stainless | 316 stainless |
| 4, pump breakers | Treacher KEF | Treacher KHF (with KEF the panel is only rated 10 kA; spec is 22 kA) |
| 8, soft starters | SSV3-037-480 | SSV3-043-480 (the 37 A model is too small at 6,250 ft) |
| 15, PLC | 16 inputs | add an input module |
| 18, relays | 12 | 16 |
| 22, intrinsically safe relays | 3 | 4 |
| 25, silence button | one contact | add a second contact block |
| 31, generator receptacle | 60 A | 100 A |

Part numbers for items 1, 4, 15 and 31 still need to come from the vendors. The spec also wants the Engineer's approval before fabrication.

**Anna's Rev A comments:** eight of ten are closed. A2 (phase colors, still wrong on E-7) and A4 (short-circuit rating) stay open.

**Questions for you**
1. Can you ask Charles about the sleeves from the wet well to the junction boxes? They have no seals, and the first seal is at the panel, past the boxes. Roger drew it the way the spec says, but NEC 501.15(A)(4) wants a seal within 10 feet of the boundary with no box in between. I did not write it up against Roger.
2. Can someone get the make and configuration of the Village's generator plug, and its breaker size? We need both before the receptacle is ordered.

B6 (starter contacts) relies on the Kestrel data sheet. If Kestrel offers extra contacts as an option, that would also work. I dated the log 11/19/26 and left the "Checked" block on the drawings blank until the recheck.
