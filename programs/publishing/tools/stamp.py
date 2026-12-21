"""Put the word "simulated" on files that imitate papers of real authorities, so that nobody takes a page for a real one when it is passed on alone. Nothing else in the file changes."""
import pathlib, shutil, tempfile
LINE = 'SIMULATED for a research study - not a real record'; BIG = 'SIMULATED'
PICTURES = {'.png', '.jpg', '.jpeg', '.webp', '.gif', '.tif', '.tiff', '.bmp'}; TEXT = {'.txt', '.md', '.eml'}


def can(p): return pathlib.Path(p).suffix.lower() in PICTURES | TEXT | {'.pdf', '.docx'}


def file(p):
    p = pathlib.Path(p); e = p.suffix.lower()
    if e == '.pdf': pdf(p)
    elif e in PICTURES: picture(p)
    elif e == '.docx': docx(p)
    elif e in TEXT: t = p.read_bytes(); p.write_bytes(f'[{LINE}]\n\n'.encode() + t)


def pdf(p):
    import pymupdf
    pymupdf.TOOLS.mupdf_display_errors(False); d = pymupdf.open(p); red = (.75, .1, .1); font = pymupdf.Font('hebo')
    for g in d:
        g.clean_contents() if not g.is_wrapped else None
        r = g.rect; m = g.derotation_matrix; rot = g.rotation; size = min(r.width, r.height) / 6.2; w = font.text_length(BIG, size); c = pymupdf.Point(r.width / 2, r.height / 2)
        a = pymupdf.Point(c.x - w / 2, c.y + size * .35); g.insert_text(a * m, BIG, fontsize=size, fontname='hebo', color=red, fill_opacity=.13, stroke_opacity=.13, overlay=True, rotate=rot, morph=(c * m, pymupdf.Matrix(40 if rot in (0, 180) else 40)))
        s = max(6, min(r.width, r.height) / 75); w = font.text_length(LINE, s); g.insert_text(pymupdf.Point(r.width / 2 - w / 2, s * 1.35) * m, LINE, fontsize=s, fontname='hebo', color=red, overlay=True, rotate=rot)
    q = p.with_name('.' + p.name + '.part'); d.save(q, garbage=1, deflate=True, no_new_id=True); d.close(); q.replace(p)


def picture(p):
    from PIL import Image, ImageDraw, ImageFont
    im = Image.open(p); kw = {k: v for k, v in im.info.items() if k == 'dpi'}; mode = im.mode; im = im.convert('RGBA'); f = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', max(8, int(s))); W, H = im.size
    o = Image.new('RGBA', im.size, (0, 0, 0, 0)); t = Image.new('RGBA', im.size, (0, 0, 0, 0)); s = min(W, H) / 6.5; ImageDraw.Draw(t).text((W / 2, H / 2), BIG, font=f(s), fill=(190, 25, 25, 46), anchor='mm'); o.alpha_composite(t.rotate(40, center=(W / 2, H / 2)))
    ImageDraw.Draw(o).text((W / 2, 3), LINE, font=f(min(W, H) / 48), fill=(190, 25, 25, 255), anchor='mt'); out = Image.alpha_composite(im, o); e = p.suffix.lower()
    if e in ('.jpg', '.jpeg', '.bmp') or mode in ('RGB', 'L', '1', 'P', 'CMYK') and e != '.gif': out = out.convert('RGB')
    out.save(p, **kw, **(dict(quality=88) if e in ('.jpg', '.jpeg', '.webp') else {}))


def docx(p):
    import docx
    from docx.shared import Pt, RGBColor
    d = docx.Document(str(p)); b = d.element.body; q = d.add_paragraph(); r = q.add_run(LINE); r.bold = True; r.font.size = Pt(9); r.font.color.rgb = RGBColor(190, 25, 25); b.remove(q._p); b.insert(0, q._p); d.save(str(p)); still(p)


def still(p):
    """the parts of a Word file get the time of writing when it is saved; a fixed one makes the same file every time"""
    import zipfile
    q = p.with_name('.' + p.name + '.part')
    with zipfile.ZipFile(p) as a, zipfile.ZipFile(q, 'w', zipfile.ZIP_DEFLATED) as b:
        for i in a.infolist(): z = zipfile.ZipInfo(i.filename, (2026, 12, 11, 0, 0, 0)); z.compress_type = i.compress_type; z.external_attr = i.external_attr; b.writestr(z, a.read(i))
    q.replace(p)
