"""Turn the pages into HTML as GitHub does and look for signs of Markdown that did not work. usage: lint.py <repository> [how many, 0 = all] [name of the page]"""
import collections, html, multiprocessing as mp, pathlib, random, re, subprocess, sys
BAD = {'stars': r'\*\*', 'link': r'\]\(', 'table': r'(?m)^\s*\|.*\|\s*$', 'rule row': r':?---+:?\s*\|', 'escape': r'\\[$~*_|]', 'tag as text': r'</?(details|summary|br|b|i|p|div|span|a|img)\b[^>]{0,80}>', 'entity': r'&(lt|gt|amp|quot|#\d+);', 'fence': r'```'}


def one(p):
    t = pathlib.Path(p).read_text(errors='replace'); b = subprocess.run(['cmark-gfm', '--unsafe', '-e', 'table', '-e', 'strikethrough', '-e', 'autolink', '-e', 'tasklist', '-e', 'tagfilter'], input=t.encode(), stdout=subprocess.PIPE).stdout.decode(); out = []
    n = {k: b.count(f'<{k}>') + b.count(f'<{k} ') - b.count(f'</{k}>') for k in ('details', 'table', 'blockquote', 'ul', 'ol')}
    out += [('unbalanced ' + k, str(v)) for k, v in n.items() if v]
    if '<del>' in b: m = re.search(r'<del>(.*?)</del>', b, re.S); out.append(('struck out', html.unescape(m.group(1))[:150] if m else ''))
    x = re.sub(r'(?s)<(pre|code)\b.*?</\1>', ' ', b); x = html.unescape(re.sub(r'<[^>]+>', '', x))
    for k, r in BAD.items():
        for m in list(re.finditer(r, x))[:3]: out.append((k, x[max(0, m.start() - 50):m.end() + 60].replace('\n', ' / ')))
    return p, out


if __name__ == '__main__':
    R = pathlib.Path(sys.argv[1]); n = int(sys.argv[2]) if len(sys.argv) > 2 else 0; name = sys.argv[3] if len(sys.argv) > 3 else 'README.md'; F = sorted(str(p) for p in R.rglob(name) if '.git' not in p.parts and '/inputs/' not in str(p) and '/output/' not in str(p)); F = random.Random(3).sample(F, n) if n and n < len(F) else F; C = collections.defaultdict(list)
    with mp.Pool() as pool:
        for p, o in pool.imap_unordered(one, F, 20):
            for k, s in o: C[k].append((p, s))
    print(len(F), 'pages'); 
    for k, L in sorted(C.items()):
        print(f'== {k}: {len(L)} in {len({p for p, _ in L})} pages')
        for p, s in random.Random(1).sample(L, min(8, len(L))): print('   ', re.sub(r'.*/(\d+-(everyday|demanding))[^/]*/', r'\1 ', p)[-60:], '|', s)
