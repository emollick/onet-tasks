"""Show a Markdown page roughly as GitHub does, as a picture. usage: render.py <page.md> <out.png> [width] [max height]"""
import pathlib, re, subprocess, sys, html
CSS = pathlib.Path('/tmp/scratch/ghcss/package/github-markdown-light.css').read_text()
def to_html(p):
    t = pathlib.Path(p).read_text(); t = re.sub(r'^> \[!(\w+)\]\n((?:>.*\n?)*)', lambda m: f'<div class="markdown-alert markdown-alert-{m.group(1).lower()}">\n<p class="markdown-alert-title">{m.group(1).capitalize()}</p>\n\n' + re.sub(r'^> ?', '', m.group(2), flags=re.M) + '\n\n</div>\n\n', t, flags=re.M)
    b = subprocess.run(['cmark-gfm', '--unsafe', '-e', 'table', '-e', 'strikethrough', '-e', 'autolink', '-e', 'tasklist', '-e', 'tagfilter'], input=t.encode(), stdout=subprocess.PIPE).stdout.decode()
    return f'<!doctype html><meta charset=utf-8><base href="file://{pathlib.Path(p).resolve().parent}/"><style>{CSS} body{{margin:0;background:#fff}} .markdown-body{{box-sizing:border-box;max-width:1012px;margin:0 auto;padding:32px}} .markdown-body table{{display:block;width:max-content;max-width:100%;overflow:auto}}</style><article class="markdown-body">{b}</article>'
if __name__ == '__main__':
    src, out = sys.argv[1:3]; w = int(sys.argv[3]) if len(sys.argv) > 3 else 1080; mh = int(sys.argv[4]) if len(sys.argv) > 4 else 100000
    f = pathlib.Path(out).with_suffix('.html').resolve(); f.write_text(to_html(src)); subprocess.run(['node', str(pathlib.Path(__file__).with_name('shot.js')), str(f), out, str(w), str(mh), sys.argv[5] if len(sys.argv) > 5 else '0'])
