"""Puts a file that GitHub will not take into parts, in what is published.
usage: big.py <repository>
GitHub refuses a file larger than 100 MiB. A published file above that is written in parts of 90 MiB, and keeps its own
name as a few lines of text that say where the parts are and how to join them again. The work itself is not touched.
Run it after the build in every round: a folder that is built again holds the whole file once more. It says so when
there is nothing too big, and running it twice changes nothing."""
import hashlib, pathlib, sys

R = pathlib.Path(sys.argv[1]).resolve()
LIMIT = 100 * 1024 * 1024   # what GitHub refuses
PART = 90 * 1024 * 1024


def sha(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        while c := f.read(1 << 20): h.update(c)
    return h.hexdigest()


n = 0
for d in ('jobs', 'repeats', 'grader-tests'):
    if not (R / d).exists(): continue
    for p in sorted((R / d).rglob('*')):
        if p.is_symlink() or not p.is_file(): continue
        b = p.stat().st_size
        if b <= LIMIT: continue
        k = -(-b // PART); names = [f'{p.name}.part{i}of{k}' for i in range(1, k + 1)]
        h = sha(p); got = 0
        with p.open('rb') as f:
            for name in names:
                q = p.with_name(name); q.write_bytes(f.read(PART)); got += q.stat().st_size
        g = hashlib.sha256()
        for name in names: g.update(p.with_name(name).read_bytes())
        if got != b or g.hexdigest() != h:
            for name in names: p.with_name(name).unlink(missing_ok=True)
            raise SystemExit(f'the parts do not give {p} back; nothing changed')
        p.write_text(f'''This file is published in {k} parts: GitHub refuses a file larger than 100 MiB.

The work handed in holds {p.name}, {b / 1048576:.1f} MB ({b:,} bytes, sha256 {h}).
Here it lies beside this note, in {k} parts:

{chr(10).join('  ' + name for name in names)}

To put it together again, in this folder:

  cat {' '.join(names)} > {p.name}
''')
        print(f'{p.relative_to(R)}: {b / 1048576:.1f} MB, now in {k} parts', flush=True); n += 1
print(f'{n} file(s) put into parts' if n else 'nothing over 100 MiB')
