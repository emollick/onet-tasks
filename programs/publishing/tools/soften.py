"""Takes out of what is published a few invented details that could touch a real person or a real shop: thousands of made-up e-mail
addresses at real mail providers (in four assignments that hold whole lists of customers), a real shop's address in a list that calls it something it is not, and the heading of an invented
state register that a reader could take for a leaked one. What a detail is replaced by is said on the assignment's page (notes.json).

usage: soften.py <work dir>
Run it before the build, like defang.py and after it. It starts from the archives in src/, which stay as they are, and may be run as
often as one likes. Beside every changed task it leaves changed.json: the size and the sha256 of each changed file as the agents used
it, which the build puts into record.json (also for the archive that defang.py changes)."""
import hashlib, io, json, pathlib, re, subprocess, sys, tarfile, zipfile

PROVIDERS = rb'gmail|yahoo|ymail|outlook|hotmail|icloud|comcast|aol|verizon|bellsouth|cogeco|rogers|sympatico|fastmail'
MAIL = [(re.compile(rb'(@(?:' + PROVIDERS + rb'))\.(?:com|net|ca)\b', re.I), rb'\1.example')]
JOBS = {
    'h15711': dict(rules=MAIL, where=''), 'e17617': dict(rules=MAIL, where=''), 'h14744': dict(rules=MAIL, where=''), 'h2578': dict(rules=MAIL, where=''),   # the four assignments with more than a hundred such addresses (counted over all folders on 21 December 2026; the next one has 24)
    'h15724': dict(rules=[(re.compile(rb'(?<![A-Za-z0-9-])caning\.com\b'), b'caning.example'), (re.compile(rb'(?<![A-Za-z0-9-])CANING\.COM\b'), b'CANING.EXAMPLE')], where=''),
    'h4677': dict(rules=[(re.compile(rb'(?<!NOT A REAL LIST\. )Washington statewide voluntary self-exclusion list'), b'SIMULATED FOR A RESEARCH STUDY, NOT A REAL LIST. Washington statewide voluntary self-exclusion list')], where='a/assignment/inputs/'),
    'h14698': dict(rules=[], where=''),   # changed by defang.py; here only the size and the sum of the original are kept
}
PICTURES = ('.webp', '.png', '.jpg', '.jpeg', '.gif')


def swap(b, rules):
    n = 0
    for p, r in rules: b, k = p.subn(r, b); n += k
    return b, n


def pdf(b, rules):
    """the same in the text of a PDF, where it stands in plain letters"""
    if not rules: return b, 0
    import pymupdf
    d = pymupdf.open(stream=b, filetype='pdf'); n = 0
    for g in d:
        for x in g.get_contents():
            s, k = swap(d.xref_stream(x), rules)
            if k: d.update_stream(x, s); n += k
    return (d.tobytes(deflate=True), n) if n else (b, 0)


def change(name, b, rules):
    """the file with the replacements, and how many there were; looks into Office files"""
    if name.lower().endswith(PICTURES): return b, 0
    if b[:4] == b'%PDF': return pdf(b, rules)
    if b[:2] != b'PK': return swap(b, rules)
    z = zipfile.ZipFile(io.BytesIO(b)); out = io.BytesIO(); n = 0
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as o:
        for i in z.infolist():
            c = b'' if i.is_dir() else z.read(i.filename)
            if i.filename.endswith(('.xml', '.rels')): c, k = swap(c, rules); n += k
            m = zipfile.ZipInfo(i.filename, i.date_time); m.compress_type = i.compress_type; m.external_attr = i.external_attr; m.internal_attr = i.internal_attr; m.create_system = i.create_system; o.writestr(m, c)
    return (out.getvalue(), n) if n else (b, 0)


def addresses(b, deep=0):
    """the different addresses at these providers in a file, for the number on the page"""
    if b[:4] == b'%PDF':
        import pymupdf; return addresses(' '.join(g.get_text() for g in pymupdf.open(stream=b, filetype='pdf')).encode())
    if b[:2] == b'PK' and not deep: z = zipfile.ZipFile(io.BytesIO(b)); return set().union(*(addresses(z.read(i), 1) for i in z.namelist() if i.endswith(('.xml', '.rels'))))
    return {m.group(0).lower() for m in re.finditer(rb'[A-Za-z0-9][A-Za-z0-9._%+-]*@(?:' + PROVIDERS + rb')\.(?:com|net|ca)\b', b, re.I)}


def main(W):
    for job, x in JOBS.items():
        d = {'h': 'run3', 'e': 'run2'}[job[0]]; i = job[1:]; src = W / f'src/{d}/{i}.tar.zst'; to = W / f'x/{d}/{i}'
        if not src.exists() or not to.exists(): print(f'{job}: not here yet'); continue
        t = tarfile.open(fileobj=io.BytesIO(subprocess.run(['zstd', '-dcq', str(src)], capture_output=True, check=True).stdout)); was = {}; hits = files = 0; new = False; who = set()
        for m in t.getmembers():
            if not m.isfile(): continue
            rel = m.name.split('/', 1)[1]; b = t.extractfile(m).read(); p = to / rel
            if not p.exists(): continue
            c, n = change(rel, b, x['rules']) if rel.startswith(x['where']) and not rel.startswith('site/') else (b, 0)
            if n:
                hits += n; files += 1; new |= p.read_bytes() != c; p.write_bytes(c)
                if x['rules'] is MAIL: who |= addresses(b)
            if p.read_bytes() != b and rel.startswith(('a/assignment/inputs/', 'real/sub/')): was[rel.replace('a/assignment/inputs/', 'inputs/').replace('real/sub/', 'output/')] = dict(bytes=len(b), sha256=hashlib.sha256(b).hexdigest())
        q = to / 'changed.json'; s = json.dumps(was, indent=1, sort_keys=True) + '\n'
        if new or not q.exists() or q.read_text() != s: q.write_text(s); (W / 'built' / job).unlink(missing_ok=True)
        print(f'{job}: {hits:,} places in {files} files' + (f', {len(who):,} different addresses' if who else '') + (', changed now' if new else ', as before') + f'; {len(was)} published files are not as the agents had them: {", ".join(was)}')


if __name__ == '__main__': main(pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '/home/study/pub'))
