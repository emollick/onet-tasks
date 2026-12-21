"""The results by the first way of counting "no human effort needed": the word of the middle one of our three judges, whether or not the checker had confirmed a mistake that matters. All tests written before 2026-12-12, 05:35 UTC, mean this measure, and the paper shows it beside the stricter one (additions.md of that time; sample.strict).
usage: said.py <results folder>      makes <results folder>/said/ with copies of the tables and results and the file SAID, by which every program knows which way to count. final2.sh then runs the programs there again."""
import json, pathlib, shutil, sys, time
X = pathlib.Path(sys.argv[1]); Y = X / 'said'; Y.mkdir(exist_ok=True); n = 0
for f in sorted(X.iterdir()):
    if not f.is_file() or not (f.suffix in ('.csv', '.json') or f.name == 'MEANINGLESS'): continue
    for _ in range(30):      # other programs may be writing their results at this moment (since 2026-12-13 several run at once), so a file that cannot be read yet is copied again
        shutil.copy(f, Y / f.name)
        try: f.suffix != '.json' or json.loads((Y / f.name).read_text()); break
        except ValueError: time.sleep(1)
    n += 1
(Y / 'SAID').write_text('Here "no human effort needed" is the word of the middle judge alone, as until 2026-12-12 05:35 UTC.\n'); print(n, 'files copied to', Y)
