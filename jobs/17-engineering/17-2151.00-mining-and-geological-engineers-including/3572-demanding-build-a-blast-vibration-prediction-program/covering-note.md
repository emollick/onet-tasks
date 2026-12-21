Vincent,

The program, readme, results workbook, three loading files and one-page memo are ready. 26-07 goes as drawn, 26-08 needs new timing, and 26-09 does not go as drawn.

| Shot | Result | Holes loaded | Tons | Chance of going over the limit (5% allowed) |
|---|---|---|---|---|
| 26-07 | Goes as drawn | 60 of 60 | 33,800 | 0.3% |
| 26-08 | Goes with new timing | 56 of 56 | 31,000 | 0.3% (54% as drawn) |
| 26-09 | Goes with two decks, new timing and 15 east holes empty | 45 of 60 | 25,400, down 8,500 | 4.9% (over 99% as drawn) |

- **26-08:** as drawn, up to four holes count as one 624 lb charge. Its row delay also breaks DS-04.
- **26-09:** the Grange Hall controls this shot. It has plaster walls, so its limit is 0.50 in/s, and it sits on alluvium, which shakes about 1.9 times as hard as the rock under G-3. Donald ends up 6,600 tons short of his 32,000.

**Your decision on 26-09, by Wednesday, February 25:** do you accept 45 holes?
- The 4.9% comes from the curve for all 2025 shots. The five decked shots ran about 1.36 times that curve. If 26-09 does the same, the chance is 19%.
- I included a fallback file that allows for this. It loads 27 holes for 15,300 tons.
- I recommend raising it with Linda Clark, and loading the fallback if it isn't settled by the 25th. The memo says this too, so read that paragraph before you forward it.

**Before firing:**
- **26-07:** Linda Clark should get the workbook first. Monday is a State holiday, so make the resident calls Friday.
- **26-09:** it cannot fire until a seismograph is working at the Grange.

**What the results rest on:**
- **Distance to the Grange:** our closest alluvium reading was 1,382 ft from a hole, and the Grange design is at 424 ft. The curve is extended inward to cover that gap.
- **Records:** of 259 seismograph records, 142 are relied on and 117 set aside, each with its reason. I also used 81 cases where a working seismograph did not trigger. Leaving those out makes the curve read low.
- **Water main:** I used the 2.0 in/s quoted in the receptor list. I have not seen Harbison's letter, so put a copy in the county package.

I ran the program on all three shots and on altered and faulty shot files, but not on the blasting office laptop. Have Ronald run it there once before Tuesday.

Files are in output/:
- Memo_26-07_to_26-09.docx
- Vibration_Design_26-07_to_26-09.xlsx
- 26-07_loading_timing.csv
- 26-08_loading_timing.csv
- 26-09_loading_timing.csv
- fallback/26-09_FALLBACK_27_holes.csv
- program/blastvib.py
- program/README.md
- program/site_corrections.csv
