#!/bin/bash
# All numbers of "even more rounds" in one go: results/more/ (results.json, tables.txt, *.csv) and the chart for the report. usage: final_more.sh
set -e; cd "$(dirname "$0")"; L=.; O=$L/results/more; T=$(mktemp -d); mkdir -p $O
python3 analyse_more.py --json $T/all.json > $T/tables.txt; sed -i '/^written /d' $T/tables.txt
python3 old_new_more.py --json $T/old_new.json > $T/old_new.txt
{ echo; echo '===== NOT PLANNED, see plan/additions.md, points 17 and 18 ====='; echo; echo '## Old and new mistakes in the count of our graders'; cat $T/old_new.txt
  echo; echo '## What the reviewers find in each version'; python3 reviewers_count.py
  for lv in everyday demanding; do echo; echo "## $lv: the same number of looks for every version"; python3 window.py $L/more/$lv; echo; echo "## $lv: only mistakes with real or serious harm"; python3 window.py $L/more/$lv --serious; echo; echo "## $lv: how many are really there"; python3 stock.py $L/more/$lv; echo; echo "## $lv: the same, only with real or serious harm"; python3 stock.py $L/more/$lv --serious; done
  echo; echo '## Which tasks get finished'; python3 split_more.py; echo; echo '## How serious are early and late mistakes'; python3 severity_more.py; } >> $T/tables.txt
python3 - $T $O <<'P'
import json, pathlib, sys
T, O = map(pathlib.Path, sys.argv[1:]); d = json.loads((T / 'all.json').read_text()); n = json.loads((T / 'old_new.json').read_text())
for lv in d:
    for k, x in d[lv]['rounds'].items(): x.pop('tokens', None); x['old_mistakes'] = n[lv][k]['old']; x['new_mistakes'] = n[lv][k]['new']
(O / 'results.json').write_text(json.dumps(d, ensure_ascii=False, indent=1))
P
cp $T/tables.txt $O/tables.txt; python3 export_more.py --out $O; python3 report/chart_more.py $T/old_new.json > /dev/null; cp $T/old_new.json report/; ls -la $O; rm -r "$T"
