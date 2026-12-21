"""Map data the AI handed in as a raster (temperatures, heights, classes) has no colors of its own, and the picture of it came out black. This draws such a file the way map programs show one band: gray, from the 2nd to the 98th percentile, white where there is no data.
usage: rasters.py make <records root> <store>    draws the files listed below from the finished tasks, into <store>/<level>/<id>/
       rasters.py put <records root> <store>     puts the stored pictures into the records (after unpack2.py, before build2.py)"""
import filecmp, io, json, pathlib, shutil, subprocess, sys, tarfile
import numpy as np
from PIL import Image
LIST = [('h', 16994), ('e', 6028), ('e', 16984), ('e', 16868), ('e', 16998), ('e', 19806), ('e', 18268)]; P = pathlib.Path('/mnt/shared')
def draw(raw):
    im = Image.open(io.BytesIO(raw)); nod = im.tag_v2.get(42113); a = np.array(im).astype('float64'); ok = np.isfinite(a)
    if nod is not None:
        nod = float(str(nod).strip('\x00 ')); ok &= a != nod
    v = a[ok]; lo, hi = (v.min(), v.max()) if len(np.unique(v)) <= 16 else np.percentile(v, (2, 98)); g = np.clip((a - lo) / max(hi - lo, 1e-9), 0, 1) * 225 + 5; return Image.fromarray(np.where(ok, g, 255).astype('uint8')).convert('RGB')
def main(how, rec, store):
    rec, store = pathlib.Path(rec), pathlib.Path(store); n = 0
    for l, i in LIST:
        d = rec / l / str(i); s = store / l / str(i)
        if not (d / 'rec.json').exists(): continue
        F = [f for f in json.loads((d / 'rec.json').read_text())['files'] if f['n'].lower().endswith(('.tif', '.tiff')) and f.get('pages')]
        if how == 'make':
            from siterec import fitw, squeeze
            raw = {}; z = subprocess.run(['zstd', '-dc', str(P / ('run3' if l == 'h' else 'run2') / 't' / f'{i}.tar.zst')], capture_output=True, check=True).stdout
            with tarfile.open(fileobj=io.BytesIO(z)) as t:
                for f in F: raw[f['n']] = t.extractfile(f'{i}/real/sub/{f["n"]}').read()
            s.mkdir(parents=True, exist_ok=True)
            for f in F:
                im = draw(raw[f['n']]); p = f['pages'][0]; im = fitw(im, 1000 if im.width > im.height else 800); assert [im.width, im.height] == p[1:3], (i, f['n'], im.size, p); squeeze(im, s / p[0]); n += 1
        else:
            new = 0
            for p in s.glob('p*.webp'):
                assert p.name in {f['pages'][0][0] for f in F}, (l, i, p.name)  # the record must still be the one the picture was made for
                if not filecmp.cmp(p, d / p.name, shallow=False): shutil.copyfile(p, d / p.name); new += 1
            R = json.loads((d / 'rec.json').read_text())
            if s.exists() and not R.get('drawn'): R['drawn'] = 1; (d / 'rec.json').write_text(json.dumps(R, ensure_ascii=False)); new = new or 1  # so that build2.py packs the task again
            n += new
    print(how, n, 'pictures')
main(*sys.argv[1:4])
