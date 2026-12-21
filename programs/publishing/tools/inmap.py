"""Of a list of new archives, only those whose task is in the map's table, so that this repository and the map show the same tasks (the run goes on while a map is made). usage: inmap.py <list of archive names> <everyday|demanding>     Prints the names that stay."""
import csv, pathlib, sys
have = {int(r['onet_task_id']) for r in csv.DictReader(open('/mnt/shared/results2/tasks.csv', encoding='utf-8-sig')) if r[f'{sys.argv[2]}_assignment']}
for x in pathlib.Path(sys.argv[1]).read_text().split():
    if int(x.split('.')[0]) in have: print(x)
