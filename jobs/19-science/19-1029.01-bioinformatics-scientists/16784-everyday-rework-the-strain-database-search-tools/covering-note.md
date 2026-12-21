Amber,

`strainq.py` 2.0 and the quick guide (SD-G-014 Rev D, two pages) are ready. Every comment marked In is dealt with, and the three marked Out are untouched.

**What users will see**
- **Commands are words:** `list`, `gene`, `amr`, `compare`, `report`, plus `genes` and `species` to look up names. `strainq.py help` covers all of it.
- **Names are forgiving:** `tetW`, `lacz`, `ND-0427`, `ND427`, `rhamnosus` and `Lactobacillus rhamnosus` all work. A name it doesn't know gets a message, and suggestions where it can, not a blank.
- **Percent in and out:** if someone types 0.9, it stops and tells them to type 90.
- **Results explain themselves:** you see hits and strains found, whether the list was cut short, retired strains left out, and strains with no genome.
- **Patricia's three strains:** ND0645 has 1 hit, ND0633 is "Screened, nothing found", and ND0622 is "NOT SCREENED, no genome in the database".
- **Excel:** `--out name.csv` saves a file with every value in its own column. For `amr`, each strain screened gets a line.

**Old options**
- I ran all the crontab commands and the weekly script with 1.6 and 2.0 on your copy of the database. Every file was byte-identical.
- About 100 other old-style calls also matched, and the new commands found the same hits as the old ones in over 1,300 comparisons.

**Please check**
1. **Different AMR cutoffs:** the weekly safety screen uses 80% identity, but the default is 90%. ND0264 has an *erm(B)* match at 84.13%, so it is in the weekly file but not in a default `amr` search. I kept the default and added a note about weaker matches. Quality and Regulatory should agree which cutoff applies to customer letters.
2. **"Nothing found" covers only seven resistance genes:** those are the only ones in the database, and the screen lists them. Letters should not claim more than that.
3. **Guide date:** I used 13 Feb 2026. Change the footer if you go live on another day.

**For Randy**
- I had no Python 3.9 here. I ran it on 3.11 and 3.13, and a check of the code against 3.9 found no problems. Please run one or two commands on the server before swapping it in.
- It replaces the old file in the same place and opens the database read-only.
- Old-style commands typed at a terminal now show a two-line pointer to the new command. Jobs and redirected output don't get it.
