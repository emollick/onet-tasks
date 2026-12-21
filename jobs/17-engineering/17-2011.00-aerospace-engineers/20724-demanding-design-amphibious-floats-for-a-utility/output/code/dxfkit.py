"""Drawing helpers: full size inch model space, sheet frame scaled around it, PDF plotted from the same DXF."""
import ezdxf, numpy as np
from ezdxf.enums import TextEntityAlignment as TA
from ezdxf.addons.drawing import RenderContext, Frontend, layout, pymupdf, config
LAYERS = {  # name: (aci, lineweight 1/100 mm, linetype)
 'AIRPLANE': (8, 25, 'CONTINUOUS'), 'FLOAT': (7, 50, 'CONTINUOUS'), 'FLOAT_FINE': (7, 25, 'CONTINUOUS'), 'BULKHEAD': (1, 35, 'CONTINUOUS'),
 'WHEELBOX': (30, 35, 'DASHED'), 'GEAR_DOWN': (7, 35, 'CONTINUOUS'), 'GEAR_UP': (8, 25, 'DASHED'), 'RIGGING': (7, 35, 'CONTINUOUS'),
 'NEW_ON_AIRPLANE': (1, 50, 'CONTINUOUS'), 'WATERLINE': (5, 35, 'CONTINUOUS'), 'GROUND': (34, 35, 'CONTINUOUS'), 'CENTER': (8, 18, 'CENTER'),
 'DIM': (7, 18, 'CONTINUOUS'), 'TEXT': (7, 18, 'CONTINUOUS'), 'SHEET': (7, 50, 'CONTINUOUS'), 'TABLE': (7, 18, 'CONTINUOUS'), 'HANGAR': (34, 50, 'CONTINUOUS')}
class Sheet:
    def __init__(s, scale, size=(44, 34), origin=(0, 0), th=.15):
        s.k = scale; s.size = size; s.o = origin; s.doc = ezdxf.new('R2018', setup=True); s.doc.header['$INSUNITS'] = 1; s.doc.header['$MEASUREMENT'] = 0
        s.doc.header['$LTSCALE'] = scale*.35
        s.m = s.doc.modelspace(); s.th = th*scale
        for n, (c, lw, lt) in LAYERS.items(): s.doc.layers.add(n, color=c, lineweight=lw, linetype=lt if lt == 'CONTINUOUS' else lt)
        s.doc.styles.add('SB', font='arial.ttf'); s.doc.styles.add('SBB', font='arialbd.ttf')
        d = s.doc.dimstyles.add('SB'); d.dxf.dimtxt = s.th*.95; d.dxf.dimasz = s.th*.9; d.dxf.dimexo = s.th*.5; d.dxf.dimexe = s.th*.5
        d.dxf.dimgap = s.th*.35; d.dxf.dimdec = 1; d.dxf.dimtad = 0; d.dxf.dimtih = 0; d.dxf.dimtoh = 0; d.dxf.dimlfac = 1; d.dxf.dimscale = 1; d.dxf.dimtxsty = 'SB'
        d.dxf.dimzin = 0; d.dxf.dimdsep = 46; d.dxf.dimlunit = 2; d.dxf.dimclrd = 8; d.dxf.dimclre = 8; d.dxf.dimclrt = 7; d.dxf.dimtix = 1
    def pl(s, pts, layer, close=False, **k): return s.m.add_lwpolyline([(float(a), float(b)) for a, b in pts], close=close, dxfattribs=dict(layer=layer, **k))
    def line(s, a, b, layer, **k): return s.m.add_line((float(a[0]), float(a[1])), (float(b[0]), float(b[1])), dxfattribs=dict(layer=layer, **k))
    def circ(s, c, r, layer, **k): return s.m.add_circle((float(c[0]), float(c[1])), r, dxfattribs=dict(layer=layer, **k))
    def text(s, p, t, h=1.0, al='L', rot=0, bold=False, layer='TEXT', **k):
        e = s.m.add_text(t, height=s.th*h, rotation=rot, dxfattribs=dict(layer=layer, style='SBB' if bold else 'SB', **k))
        e.set_placement((float(p[0]), float(p[1])), align={'L': TA.LEFT, 'C': TA.MIDDLE_CENTER, 'R': TA.RIGHT, 'ML': TA.MIDDLE_LEFT}[al]); return e
    def h(s, x1, x2, y, y1=None, y2=None, t='<>', **o):
        d = s.m.add_linear_dim(base=(0, float(y)), p1=(float(x1), float(y if y1 is None else y1)), p2=(float(x2), float(y if y2 is None else y2)), dimstyle='SB', text=t, override=o, dxfattribs=dict(layer='DIM')); d.render(); return d
    def v(s, y1, y2, x, x1=None, x2=None, t='<>', **o):
        d = s.m.add_linear_dim(base=(float(x), 0), p1=(float(x if x1 is None else x1), float(y1)), p2=(float(x if x2 is None else x2), float(y2)), angle=90, dimstyle='SB', text=t, override=o, dxfattribs=dict(layer='DIM')); d.render(); return d
    def al(s, p1, p2, dist=0, t='<>', **o):
        d = s.m.add_aligned_dim(p1=(float(p1[0]), float(p1[1])), p2=(float(p2[0]), float(p2[1])), distance=dist, dimstyle='SB', text=t, override=o, dxfattribs=dict(layer='DIM')); d.render(); return d
    def note(s, p, q, lines, h=.9, side='L'):
        """leader from p (arrow end) to q, text at q"""
        p = np.array(p, float); q = np.array(q, float); u = (p-q)/np.hypot(*(p-q)); n = np.array([-u[1], u[0]]); a = s.th*.8
        s.line(p, q, 'DIM', color=8); s.m.add_solid([p, p-u*a+n*a*.22, p-u*a-n*a*.22], dxfattribs=dict(layer='DIM', color=8))
        lines = [lines] if isinstance(lines, str) else lines; g = s.th*.45*(1 if side == 'L' else -1)
        for i, t in enumerate(lines): s.text((q[0]+g, q[1]-s.th*.4-i*s.th*1.45*h), t, h, 'L' if side == 'L' else 'R')
    def table(s, p, cols, rows, title=None, h=.85, rh=1.75, head=1):
        """cols: widths in text heights"""
        x0, y = p; H = s.th*rh*h; W = [c*s.th*h for c in cols]; tw = sum(W)
        if title: s.text((x0, y+H*.35), title, 1.1, bold=True)
        n = len(rows)
        for i in range(n+1):
            s.line((x0, y-i*H), (x0+tw, y-i*H), 'TABLE')
        x = x0
        for w in [0]+W:
            x += w; s.line((x, y), (x, y-n*H), 'TABLE')
        for i, r in enumerate(rows):
            x = x0
            for j, (c, w) in enumerate(zip(r, W)):
                num = not (i < head or j == 0) or (isinstance(c, (int, float)))
                t = c if isinstance(c, str) else f'{c:.2f}' if isinstance(c, float) else str(c)
                left = j == 0 or (isinstance(c, str) and len(c) > 12)
                yy = y-(i+.5)*H
                if left and i >= head: s.text((x+s.th*h*.4, yy), t, h, 'ML', bold=i < head)
                else: s.text((x+w/2, yy), t, h, 'C', bold=i < head)
                x += w
        return y-n*H
    def frame(s, title, sub, num, rows=(), notes=(), notes_at=None, note_w=None):
        k = s.k; ox, oy = s.o; w, hh = s.size; m = .5
        P = lambda x, y: (ox+x*k, oy+y*k)
        s.pl([P(0, 0), P(w, 0), P(w, hh), P(0, hh)], 'SHEET', True, color=9, lineweight=5); s.pl([P(m, m), P(w-m, m), P(w-m, hh-m), P(m, hh-m)], 'SHEET', True)
        tw, tt = 11.0, 3.3; x0 = w-m-tw
        s.pl([P(x0, m), P(x0, m+tt), P(w-m, m+tt)], 'SHEET')
        for y in (.65, 1.3, 2.35): s.line(P(x0, m+y), P(w-m, m+y), 'SHEET', lineweight=25)
        tx = lambda x, y, t, h, b=False: s.m.add_text(t, height=h*k, dxfattribs=dict(layer='TEXT', style='SBB' if b else 'SB')).set_placement(P(x0+x, m+y), align=TA.LEFT)
        tx(.15, 2.95, 'SOUTH BRANCH FLOAT ENGINEERING', .19, True); tx(.15, 2.52, 'E-41 AMPHIBIOUS FLOATS, CONCEPT FOR ESCANABA AIRCRAFT COMPANY, RFC-41-F-002', .12)
        tx(.15, 1.87, title, .25, True); tx(.15, 1.45, sub, .13)
        tx(.15, .97, f'SCALE 1:{k:g} ON {w} x {hh} IN SHEET', .13); tx(5.2, .97, 'INCHES, MODEL SPACE FULL SIZE', .13); tx(.15, .74, 'CONCEPT, NOT FOR MANUFACTURE', .12)
        tx(5.2, .74, '20 MARCH 2026, ISSUE A', .12)
        s.line(P(x0+5.05, m), P(x0+5.05, m+1.3), 'SHEET', lineweight=25); s.line(P(x0+8.2, m), P(x0+8.2, m+.65), 'SHEET', lineweight=25)
        tx(.15, .25, 'PREPARED:', .12); tx(5.2, .25, 'CHECKED:', .12); tx(8.35, .22, num, .22, True)
    def save(s, stem):
        s.doc.header['$EXTMIN'] = (s.o[0], s.o[1], 0); s.doc.header['$EXTMAX'] = (s.o[0]+s.size[0]*s.k, s.o[1]+s.size[1]*s.k, 0)
        s.doc.set_modelspace_vport(height=s.size[1]*s.k*1.02, center=(s.o[0]+s.size[0]*s.k/2, s.o[1]+s.size[1]*s.k/2))
        a = s.doc.audit(); assert not a.errors, a.errors[:3]
        s.doc.saveas(stem+'.dxf')
def plot(docs, out, page=None):
    """plot DXF files (path, size) to a multi page PDF"""
    import pymupdf as mu
    res = mu.open()
    for path, size in docs:
        doc = ezdxf.readfile(path)
        for n, f_ in (('SB', 'LiberationSans-Regular.ttf'), ('SBB', 'LiberationSans-Bold.ttf')): doc.styles.get(n).dxf.font = f_      # same widths as Arial
        be = pymupdf.PyMuPdfBackend(); ctx = RenderContext(doc)
        cfg = config.Configuration(background_policy=config.BackgroundPolicy.WHITE, color_policy=config.ColorPolicy.COLOR, lineweight_scaling=1.0, min_lineweight=.15)
        Frontend(ctx, be, config=cfg).draw_layout(doc.modelspace())
        pg = layout.Page(size[0], size[1], layout.Units.inch, margins=layout.Margins.all(0))
        res.insert_pdf(mu.open('pdf', be.get_pdf_bytes(pg, settings=layout.Settings(fit_page=True, scale=1))))
    res.set_metadata(dict(title='E-41 amphibious floats, concept drawings', author='', creator='', producer='')); res.save(out, deflate=True, garbage=3)
