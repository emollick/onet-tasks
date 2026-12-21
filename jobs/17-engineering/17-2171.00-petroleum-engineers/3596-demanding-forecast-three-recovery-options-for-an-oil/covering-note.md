Lorraine,

The decks, workbook and memo to Anita are ready. **The answer is gas, with DCU-4 as the injector.**

| Jan 1, 2026 to Jan 1, 2041 | Keep pumping | Water | Gas in DCU-4 | My variation: gas in DCU-2, then DCU-4 from 2034 |
|---|---|---|---|---|
| Oil, bbl | 49,400 | 68,300 | 122,400 | 126,500 |
| Extra over pumping, bbl | – | 18,900 | 73,100 | 77,100 |
| Storage gas left down, Mcf | – | – | 227,000 | 269,000 |

**How sure:** I changed nine things in the model one at a time, and gas beat water every time. That includes a better water layout I found (DCU-4 and DCU-3, about 55,000 extra). The closest test was within 5,000 bbl. I'm less sure of the amount, because nobody has ever put gas in this pool; use 60,000 to 80,000 extra.

**Arthur's deck needed fixing before I could run it forward:**
- **Oil and gas properties:** they weren't corrected to our separator, which put about 17% too much gas in the oil. His 1.08 pore volume multiplier was covering for that, so it's gone.
- **Rock data:** he used air permeability as if it were oil permeability, and water curves from cleaned core. I used the preserved DCU-5 core.
- **Thin streak:** a 0.6 ft bed that took 79% of the 2011 water was averaged away. The 2011 injection wasn't in the deck either.

The model now misses the pressure surveys by about 13 psi, against 79 before. Total gas matches; his was 18% high.

**Three things to know:**
- **Water can't reach 1,200 bbl/d.** The rock split at about 3,700 psi in the 2011 test, well below what the permit allows. Held about 10% under that, the two wells take about 690 bbl/d, falling to about 210. On Arthur's deck run at the permit limit, water would have looked best.
- **DCU-4 has to be clear of that thin bed.** The core and gas history say it is. If not, gas there adds only about 34,000 bbl and would have to start in DCU-2 instead. The study should check this first.
- **The new gas line gives the first test.** The pool should average about 60 bbl/d from July through September. If it falls well short, rework the model before converting a well.

**Question for Nadia:** does the write-off go by volume or by the actual storage gas? By volume, 227,000 Mcf stays down, and that is what I used. Following the actual gas, it is 352,000, because some stays and pushes pool gas out instead.

I couldn't check the well skins, rock compressibility or brine properties against anything in the folder, so they are Arthur's values, flagged on the Inputs sheet. I reran the history and the four main forecasts from the zip, and they match exactly.

Files are in output/:
- Doan_Creek_memo_to_Anita_Diaz.docx
- Doan_Creek_forecast_workbook.xlsx
- Doan_Creek_decks.zip
