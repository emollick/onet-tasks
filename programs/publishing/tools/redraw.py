"""Map data in one band (heights, temperatures, classes) has no colors of its own, and its picture came out black. This finds tasks with such pictures and draws the files in gray, from the 2nd to the 98th percentile, white where there is no data, and puts the pictures in the place of the black ones in the unpacked task. The files that the AI handed in are not changed.
The map's own pictures were made again in the same way (code/rasters.py, whose rule for the shades is used here). usage: redraw.py <working folder>     (round.sh runs it after everything new has been unpacked; a task that has been done keeps site/gray.json and is not looked at again)"""
import io, json, pathlib, sys
import numpy as np
from PIL import Image
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import names as N
W = pathlib.Path(sys.argv[1]); Image.MAX_IMAGE_PIXELS = None
def draw(raw):
    im = Image.open(io.BytesIO(raw)); nod = im.tag_v2.get(42113); a = np.array(im).astype('float64')
    if a.ndim != 2: return None
    ok = np.isfinite(a)
    if nod is not None: nod = float(str(nod).strip('\x00 ')); ok &= a != nod
    v = a[ok]; lo, hi = (v.min(), v.max()) if len(np.unique(v)) <= 16 else np.percentile(v, (2, 98)); g = np.clip((a - lo) / max(hi - lo, 1e-9), 0, 1) * 225 + 5
    return Image.fromarray(np.where(ok, g, 255).astype('uint8')).convert('RGB')
def fit(im, w, h=1500): z = min(1, w / im.width, h / im.height); return im if z > .93 else im.resize((round(im.width * z), round(im.height * z)), Image.LANCZOS)
def dark(p): im = Image.open(p).convert('L'); im.thumbnail((200, 200)); return (np.asarray(im) < 24).mean() > .93
n = seen = 0
for l, d in N.DIR.items():
    for t in sorted((W / 'x' / d).iterdir()) if (W / 'x' / d).exists() else ():
        r = t / 'site/rec.json'
        if not r.exists() or (t / 'site/gray.json').exists(): continue
        s = r.read_text()
        if '.tif' not in s.lower(): continue
        F = [f for f in json.loads(s)['files'] if f['n'].lower().endswith(('.tif', '.tiff')) and f.get('pages')]; seen += 1; gray = []
        if not any(dark(t / 'site' / f['pages'][0][0]) for f in F): continue
        for f in F:
            name, w, h = f['pages'][0][:3]
            try: im = draw((t / 'real/sub' / f['n']).read_bytes())
            except Exception as e: print(f'{l}{t.name} {f["n"]}: cannot be drawn ({e!r})'[:200]); continue
            if im is None: continue
            im = fit(im, 1000 if im.width > im.height else 800)
            if [im.width, im.height] != [w, h]: print(f'{l}{t.name} {f["n"]}: {im.size} is not {w} x {h}'); continue
            im.save(t / 'site' / name, 'WEBP', quality=80, method=4); gray.append(f['n']); n += 1
        (t / 'site/gray.json').write_text(json.dumps(gray))   # build.py says under these pictures that they are gray
        (W / 'built' / f'{l}{t.name}').unlink(missing_ok=True); print(f'{l}{t.name}: {len(gray)} pictures drawn again')   # so that its folder is built again
print(n, 'pictures drawn again;', seen, 'other tasks with map data or scans looked at')
