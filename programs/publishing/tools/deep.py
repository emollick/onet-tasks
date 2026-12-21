"""Open a file as far down as it goes and yield (where, bytes or text) pieces: the raw bytes, the members of zip containers (Office files included, nested ones too), PDF text, metadata, attachments and decompressed streams, SQLite text, image metadata."""
import io, re, sqlite3, subprocess, sys, zipfile, pathlib, gzip, tarfile, warnings
warnings.filterwarnings('ignore')
try:
    import pymupdf; pymupdf.TOOLS.mupdf_display_errors(False); pymupdf.TOOLS.mupdf_display_warnings(False)
except ImportError: pymupdf = None


def pieces(name, data, depth=0):
    yield name, data
    if depth > 4: return
    low = name.lower()
    if data[:4] == b'PK\x03\x04':
        try:
            z = zipfile.ZipFile(io.BytesIO(data))
            if z.comment: yield name + '!comment', z.comment
            for i in z.infolist():
                if i.is_dir(): continue
                yield name + '!name', i.filename.encode()
                try: b = z.read(i)
                except Exception as x: yield name + '!unreadable', repr(x).encode(); continue
                yield from pieces(f'{name}!{i.filename}', b, depth + 1)
        except zipfile.BadZipFile: yield name + '!badzip', b''
    elif data[:2] == b'\x1f\x8b':
        try: yield from pieces(name + '!gz', gzip.decompress(data), depth + 1)
        except Exception: pass
    elif data[:5] == b'%PDF-' and pymupdf:
        try:
            d = pymupdf.open(stream=data, filetype='pdf')
            yield name + '!meta', '\n'.join(f'{k}: {v}' for k, v in (d.metadata or {}).items() if v).encode()
            try: yield name + '!xmp', (d.get_xml_metadata() or '').encode()
            except Exception: pass
            yield name + '!text', '\n\f\n'.join(p.get_text() for p in d).encode()
            an = [str(a.info) for p in d for a in (p.annots() or [])]
            if an: yield name + '!annots', '\n'.join(an).encode()
            for k in range(d.embfile_count()):
                yield from pieces(f'{name}!{d.embfile_info(k).get("filename", k)}', d.embfile_get(k), depth + 1)
            S = []
            for x in range(1, d.xref_length()):
                try:
                    o = d.xref_object(x, compressed=True)
                    if '/Font' not in o[:40] and '/FontFile' not in o: S.append(o[:4000])
                except Exception: pass
            yield name + '!objects', '\n'.join(S).encode()
        except Exception as x: yield name + '!badpdf', repr(x).encode()
    elif data[:15] == b'SQLite format 3':
        import tempfile
        with tempfile.NamedTemporaryFile(suffix='.db') as f:
            f.write(data); f.flush()
            try:
                c = sqlite3.connect(f'file:{f.name}?mode=ro', uri=True); out = []
                for (n, s) in c.execute('select name, sql from sqlite_master'): out.append(f'{n} {s}')
                for (n,) in c.execute("select name from sqlite_master where type='table'").fetchall():
                    try:
                        for row in c.execute(f'select * from "{n}" limit 200000'): out.append(' | '.join(str(v) for v in row if isinstance(v, (str, int, float))))
                    except sqlite3.Error: pass
                yield name + '!sql', '\n'.join(out).encode()
            except sqlite3.Error as x: yield name + '!badsql', repr(x).encode()


def meta(path):
    """what exiftool reads from pictures, sound and film"""
    r = subprocess.run(['exiftool', '-s', '-a', '-u', '-ee', str(path)], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=60)
    return r.stdout
