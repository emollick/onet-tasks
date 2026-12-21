"""words of the program that slipped into a text of the site, such as "match.True For" (Dec 11). usage: straywords.py <file> ...   prints one line for each, or that there are none"""
import re, sys
n = 0
for p in sys.argv[1:]:
    s = open(p).read()
    s = re.sub(r'(?<=[:,\[])(true|false|null)(?=[,\]}])', lambda x: '_' * len(x.group()), s)  # values in JSON
    for m in re.finditer(r'(?<![A-Za-z"])(True|False|None(?! of )|nan|NaN|undefined|null|Infinity)(?=[ .,;:<%)])|(?<=[.!?])(True|False|None)\b|\{[a-z_]+\}', s):
        n += 1; print('LOOK at', p.split('/')[-1], '…' + s[max(0, m.start() - 60):m.end() + 40].replace('\n', ' ') + '…')
print(f'stray words in the texts: {n}')
