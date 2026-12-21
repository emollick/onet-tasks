"""Runs inside the box: opens one picture, PDF page or sound file and prints it as base64 in JSON."""
import base64, io, json, os, subprocess, sys
q = json.loads(sys.argv[1]); p = q['path']; SIDE = 1568


def out(**k): print(json.dumps(k)); sys.exit(0)


def main():
    if not os.path.isfile(p):
        out(error=f'there is no file {p}')
    ext = p.lower().rsplit('.', 1)[-1]
    if q.get('sound'):
        a, n = q['sound']; r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(a), '-t', str(n), '-i', p, '-ac', '1', '-ar', '24000', '-b:a', '64k', '-f', 'mp3', '-'], capture_output=True)
        if r.returncode or not r.stdout: out(error='could not read the sound: ' + r.stderr.decode()[-200:])
        out(format='mp3', data=base64.b64encode(r.stdout).decode(), secs=len(r.stdout) * 8 / 64000)
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = 300_000_000; note = ''
    if ext == 'pdf':
        import pymupdf
        d = pymupdf.open(p); n = int(q.get('page') or 1)
        if not 1 <= n <= len(d): out(error=f'{p} has {len(d)} pages')
        z = min(150 / 72, SIDE / max(d[n - 1].rect.width, d[n - 1].rect.height, 1)); pm = d[n - 1].get_pixmap(matrix=pymupdf.Matrix(z, z)); im = Image.frombytes('RGB', (pm.width, pm.height), pm.samples); note = f'page {n} of {len(d)}'
    else:
        try: im = Image.open(p); im.load()
        except Exception as e: out(error=f'{p} is not a picture that can be shown ({type(e).__name__}). Convert it to PNG first, or read it with bash.')
    full = im.size
    if im.mode not in ('RGB', 'L'):
        im = im.convert('RGBA'); bg = Image.new('RGB', im.size, 'white'); bg.paste(im, mask=im.split()[-1]); im = bg
    if max(im.size) > SIDE: im.thumbnail((SIDE, SIDE), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'PNG', optimize=False); mime = 'image/png'
    if b.tell() > 1_200_000: b = io.BytesIO(); im.convert('RGB').save(b, 'JPEG', quality=88); mime = 'image/jpeg'
    out(mime=mime, data=base64.b64encode(b.getvalue()).decode(), size=list(im.size), full=list(full), note=note)


try: main()
except SystemExit: raise
except Exception as e: out(error=f'could not open {p}: {type(e).__name__} {str(e)[:200]}')
