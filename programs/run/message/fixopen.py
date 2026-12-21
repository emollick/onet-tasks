"""How many pieces on the list of the third question about time have no answer yet? prints: number, and which kinds"""
import json, pathlib
from collections import Counter
O = pathlib.Path('/mnt/shared/fix'); L = json.loads((O / 'list.json').read_text())
import os
have = {k: set(os.listdir(O / k)) for k in ('e', 'h', 'gdp') if (O / k).exists()}
left = [x for x in L if f"{x['id']}.{x['key']}.json" not in have.get('gdp' if x['set'] == 'gdp' else x['set'][0], ())]
print(len(left), 'of', len(L), dict(Counter(x['set'] for x in left)))
