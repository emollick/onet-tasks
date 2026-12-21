Anna, the include file, the workbook and the memo to Stephen (three pages, dated July 10) are ready for you and Judith to read. Nothing has been run in Abaqus. I read the constants back from the finished file, and they reproduce the lab tests:
- **Tension, planar and biaxial loading:** within 7%
- **Relaxation:** about 1%
- **Dynamic moduli:** 3%

**Static results, one spring at 23 °C**

| | Nominal | Soft (0.90) | Stiff (1.10) |
|---|---|---|---|
| Empty car, 1 hour | 12.0 mm | 13.3 mm | 11.0 mm |
| Empty car, 30 days | 13.8 mm | 15.3 mm | 12.6 mm |
| Crush load, end of trip on day 30 | 20.5 mm | 22.5 mm | 18.8 mm |
| Left to the stop (6 mm wanted) | 7.5 mm | **5.5 mm** | 9.2 mm |

The nine stiffness and loss factor results are in the memo. My method also predicts Darnell's press pull on serial 0003 to within 2% at 15 mm.

**Where the memo departs from what Stephen asked**
- **Material blocks:** one block can't do every run, because this rubber softens as the motion grows. The file keeps `RB5540` for static work and adds a separate block for each vibration case and temperature.
- **Winter numbers:** the −10 °C results come from 10-minute soaks. Polychloroprene can crystallize and stiffen far more over days in the cold. The memo asks him not to use them for a cold-stood car or show the board as winter ride.

**My judgment calls**
- **Batch scaling:** the lab tested a hard lab-mill mix and our softest released batch. I scaled both to the average released batch using stress at 100% strain.
- **Thirty days:** this is extrapolated from a 2.8-hour test. I put the deflections at about ±1 mm.

**Questions for Judith before it goes out**
1. Are you comfortable telling Stephen that our 15.0 kN press limit is too low for these cars? A spring at that limit leaves only about 3.8 mm. The memo suggests choosing springs that average at least 16.7 kN.
2. Will you back a two-week cold-hold test at −10 °C? The memo proposes it and offers to arrange it. I have no cost or lab date, and Bay Circuit keeps the leftover material only until December 9.

The memo also asks Stephen to confirm clearance under the center plate. At the stop it would sit 10 mm below the outer plates.

Files are in output/:
- RB5540.inp
- RB5540_RS1147_data_reduction.xlsx
- Memo_RB5540_RS1147_to_Hollis.docx
