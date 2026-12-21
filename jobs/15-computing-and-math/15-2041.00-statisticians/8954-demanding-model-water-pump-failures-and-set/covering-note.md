Crystal, Tim: the pump study is done, and everything to open is in `output/pump_study/`.

**Answers**
- **Schedule:** Yes, change pumps during C services. A planned change costs $984, against $5,168 for a road breakdown.
- **Mileage:** Change at 300,000 pump miles on OTR, and 200,000 on REG and LOC. On cost alone, 200,000 is cheapest for all three. That needs about 32 jobs a month and Logan has 25, and OTR loses the least by waiting.
- **Reman:** Stop fitting it. By 100,000 miles, 18% of reman pumps had failed, against 1% of new replacements. Leave the 217 reman pumps now in service until they fail.

| FY27, tractors owned today (95% range) | As we are | With the plan |
|---|---|---|
| Pump road breakdowns | 167 (141 to 193) | 114 (93 to 136) |
| Cost of those breakdowns | $864,000 ($729,000 to $998,000) | $590,000 ($481,000 to $703,000) |
| All pump costs | $1,039,000 ($904,000 to $1,180,000) | $1,026,000 ($915,000 to $1,141,000) |
| Cash part of all pump costs | $736,000 ($640,000 to $837,000) | $818,000 ($739,000 to $900,000) |

**For Andrew:** year one takes about $82,000 more cash, because we pay for 300 planned jobs up front. In the long run, total pump cost falls by about $355,000 a year.

**Before you use it**
- The 167 may be a little high. Tested on the last two years, the method ran 10% to 15% over.
- About 14 tractors have probably had a road pump change whose invoice hasn't posted yet. Check Accounts Payable before pulling a unit.
- Units 5257 and 5280 show no campaign 23-118 pump change.

**An earlier draft is in the same folder**
- **What it says:** `output/` already held a finished draft of this job, including `memo_coolant_pumps.docx`. Its forecast is nearly the same (168 and 116), but it recommends 200,000 miles for every tractor. Please send out only one version.
- **My mistake:** I overwrote four of the draft's files before I noticed it.
    - Its modeling file is restored and matches the draft's saved data.
    - `config.py`, `run_all.py` and `requirements.txt` are rebuilt, not the originals. They reproduce the draft's pump-life model, and its forecast to within one breakdown.

**Question for you**
- Can Logan find about 33 slots a month? If so, use 200,000 for everybody, which saves roughly another $31,000 a year.

Files are in `output/pump_study/`:
- pump_memo.docx
- pump_analysis.xlsx
- pump_charts.pdf
- pump_modeling_file.csv
- pump_modeling_file_columns.docx
- code/ (start with README.md)
