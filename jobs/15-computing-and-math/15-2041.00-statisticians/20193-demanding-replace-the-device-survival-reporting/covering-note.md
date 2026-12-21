Raul, the program, result tables, chart book and memo are done. Please hold the spring section for now: the fall report has an error in print, and Katherine needs to decide what to do about it.

**What's wrong with fall.** Using the database as it stood at the October 17 lock, the old method gives all 335 published figures in Tables 1–4. The data were right, but the method has two faults:
- **Survival is too high for four of the seven models.** The old program counted years before a patient joined the registry as years we had watched. Arc-8 at five years was published as 91.8% and should be 85.0%.
- **Table 4 can add to more than 100 people.** Meridian 16 at year 9 adds to 136.

**Where spring lands.** On the corrected method, little has moved since fall. Solace is at 94.6% at four years and Meridian 32R at 96.8%. Solace Mini is reported for the first time, with no malfunctions, though only 36 have been followed for a full year.

**Astrid: no to both.** The corrected Meridian 16 figure at four years is 83.3%, with limits of 46 to 96. It is that loose because only 8 of the 423 were followed from implant and one of those failed early. The "highest" claim doesn't hold. The memo says which parts of the corrected Table 4 she could use once Regulatory clears the method.

**Kelly.** Solace's shape is 1.82 (1.18 to 2.81), which points to wear. That leaves out five units that failed at implant, so it doesn't settle screening against the header redesign.

**Decisions needed before release:**
1. Will Katherine correct the fall report? I recommend it.
2. Will Regulatory and Quality accept the method change? SM-0147 requires that both be told first. The results use the corrected method, and I've suggested wording for a Rev D.
3. How should Meridian 16 be shown? I recommend printing survival from year 1 only and leaving out its removal table.
4. Can we get laboratory or committee decisions on eight spring malfunctions that rest only on the site's word? The report says every malfunction is confirmed.

I dated the memo May 28 and put it under Amy's name. I also added a table of old against new figures for Katherine. All the tests pass here; please run them once on the validated image, which I couldn't do.

Everything is in `output/`; start with the memo:
- `PPR_spring_2026_memo.docx`
- `program/`
  - `ppr_curves.py`
  - `test_ppr_curves.py`
  - `README.md`
  - `published_2025F.csv`
- `results/`
  - `survival_by_year.csv`
  - `removal_by_year.csv`
  - `weibull_fits.csv`
  - `chart_book.pdf`
  - `old_vs_new_method.csv`
  - `run_log.txt`
