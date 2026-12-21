Folake,

The memo to Frank (three pages) and the model are done. **The pick is MM4-D, with each hinge shortened from 1,300 to 1,150 µm, sealed in dry air.** It meets every must-have requirement on the units we ship. It costs about $40 per accepted module against the $48 target.

**What it misses:** R9, process capability. Cpk is 0.64 against 1.33, because Tierra Alta's etch varies a lot from lot to lot. About 5% of die will be off frequency; we scrap them at wafer test, and the $40 already covers that. R9 is a target, so it needs a written waiver from the VP Engineering.

**Fallback:** MM4-A in the low-pressure package, at about $76 a module, or $192,000 more over the programme. Switching after D's first lot would bring the extra to about $290,000.

**Why the answer differs from Steven's model**
- **Etcher change:** Tierra Alta moved to a new etcher last November. The notice was in Omar's files, and the model doesn't use it. Hinges now come out 2 to 3 µm narrower than drawn, so every concept runs slow.
- **Run 1 match:** the agreement came from two errors cancelling, so it doesn't carry over to the new etch.
- **Swing:** Amy's definition of usable field needs ±11.55° at the mirror, not 10°.

**Hinge lengths for Mason (µm)**

| Concept | Drawn | Needed |
|---|---|---|
| A | 1,360 | 1,200 |
| B | 1,670 | 1,450 |
| C | 2,290 | 2,120 |
| **D** | **1,300** | **1,150** |
| E | 890 | 785 |

**Before the masks go out**
- **Jessica:** please measure the sideways mode on existing Run 1 die. D has about 10% in hand there, and we have never measured it. My predicted frequencies are in the memo. If any reads more than 10% low, hold the masks. More than about 15% low would rule out A as well.
- **Omar:** please ask Tierra Alta to quote a tighter lot limit with a hold after the device etch.

**Judgement calls to know about**
- The lot spread rests on eight lots from the new etcher, and only two of those used D's 75 µm layer.
- Flatness in motion, the sideways mode and low-pressure behaviour are calculated, not tested.
- Silicon and gold properties are handbook values, because Tierra Alta doesn't supply them.

Steven can change any value in `inputs.csv`, where each line shows its source, and rerun `mm4_model.py`. It takes about a minute and rewrites the results files.

Files are in output/:
- MM4_downselect_memo.docx
- model/mm4_model.py
- model/inputs.csv
- model/mm4_results.csv
- model/mm4_run1_check.csv
- model/mm4_etch_lots.csv
- model/mm4_sensitivity.csv
- model/data/ (the raw data files the script reads)
