"""The locked box in which an outside judge works.
The judge's shell commands run here: no network, none of the project's other files, no session details, an ordinary user, limited time.
It sees /work (its own copy of the piece of work), /tmp (its own), and the machine's installed programs, read only."""
import base64, json, os, pathlib, shutil, signal, subprocess, tempfile
HERE = pathlib.Path(__file__).resolve().parent
MAX_OUT = 30_000          # characters of output shown to the judge, as in the tool the present judges use
KEEP = ['/usr', '/etc/alternatives', '/etc/fonts', '/etc/ssl', '/etc/ld.so.cache', '/etc/ld.so.conf', '/etc/ld.so.conf.d', '/etc/magic', '/etc/magic.mime', '/etc/mime.types', '/etc/ImageMagick-6', '/etc/libreoffice',
        '/etc/ghostscript', '/etc/java-21-openjdk', '/etc/localtime', '/etc/timezone', '/etc/papersize', '/etc/libpaper.d', '/etc/matplotlib', '/etc/timidity', '/etc/openal', '/etc/xml', '/etc/sgml', '/etc/perl', '/etc/python3',
        '/etc/python3.12', '/etc/python3.13', '/etc/xdg', '/etc/gtk-3.0', '/etc/dictionaries-common', '/etc/locale.alias', '/etc/locale.conf', '/opt/node22', '/opt/node-tools', '/opt/pw-browsers', '/opt/swiftshader-llvm-fast', '/opt/lavapipe', '/nix/store', '/nix/var/nix/profiles', '/var/lib/ghostscript',
        '/var/cache/fontconfig', '/var/lib/texmf', '/var/lib/dictionaries-common']
PATHS = '/usr/local/bin:/usr/bin:/bin:/usr/local/sbin:/usr/sbin:/sbin:/opt/node22/bin:/nix/var/nix/profiles/default/bin'
SITE = pathlib.Path.home() / '.local/lib'


def _args(work, tmp, secs):
    a = ['bwrap', '--unshare-all', '--die-with-parent', '--new-session', '--clearenv', '--hostname', 'desk', '--uid', '1000', '--gid', '1000', '--cap-drop', 'ALL']
    for p in KEEP:
        if os.path.exists(p): a += ['--ro-bind', p, p]
    for n in ('bin', 'lib', 'lib64', 'sbin'): a += ['--symlink', f'usr/{n}', f'/{n}']
    env = dict(PATH=PATHS, HOME='/tmp/home', TMPDIR='/tmp', LANG='C.UTF-8', LC_ALL='C.UTF-8', USER='judge', LOGNAME='judge', SHELL='/bin/bash', TERM='dumb', PYTHONDONTWRITEBYTECODE='1', MPLCONFIGDIR='/tmp/home/.mpl', PLAYWRIGHT_BROWSERS_PATH='/opt/pw-browsers', NODE_PATH='/usr/local/lib/node_modules_global',
               **{k: '1' for k in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS', 'MAGICK_THREAD_LIMIT')})
    site = sorted(SITE.glob('python3*/site-packages')) if SITE.exists() else []
    if site: a += ['--ro-bind', str(site[-1]), '/opt/py']; env['PYTHONPATH'] = '/opt/py'
    for name, text in (('passwd', 'root:x:0:0:root:/root:/usr/sbin/nologin\njudge:x:1000:1000:judge:/tmp/home:/bin/bash\n'), ('group', 'root:x:0:\njudge:x:1000:\n'), ('hosts', '127.0.0.1 localhost desk\n'), ('nsswitch.conf', 'passwd: files\ngroup: files\nhosts: files\n')):
        f = HERE / '.etc' / name
        if not f.exists(): f.parent.mkdir(exist_ok=True); f.write_text(text)
        a += ['--ro-bind', str(f), f'/etc/{name}']
    a += ['--ro-bind', str(HERE / 'show.py'), '/opt/show.py', '--proc', '/proc', '--dev', '/dev', '--tmpfs', '/run', '--tmpfs', '/dev/shm', '--bind', str(tmp), '/tmp', '--bind', str(work), '/work', '--chdir', '/work']
    for k, v in env.items(): a += ['--setenv', k, v]
    return ['choom', '-n', '900', '--', 'prlimit', '--core=0', f'--fsize={3 * 2 ** 30}', f'--cpu={secs * 4}', *a]


class Box:
    """One piece of work laid out for one judge. `build(dir)` fills the folder. Used as: with Box(build) as b: b.sh('ls')"""
    def __init__(s, build, root=None):
        s.dir = pathlib.Path(tempfile.mkdtemp(prefix='box_', dir=root)); s.work = s.dir / 'work'; s.tmp = s.dir / 'tmp'; s.work.mkdir(); (s.tmp / 'home').mkdir(parents=True); build(s.work)
    def __enter__(s): return s
    def __exit__(s, *a): shutil.rmtree(s.dir, ignore_errors=True)

    def raw(s, argv, secs, limit=2 ** 26):
        """-> (exit code or 'timeout', bytes). Output goes to a file so that nothing can block."""
        with tempfile.TemporaryFile(dir=s.dir) as o:
            p = subprocess.Popen([*_args(s.work, s.tmp, secs), *argv], stdin=subprocess.DEVNULL, stdout=o, stderr=subprocess.STDOUT, start_new_session=True, env={'PATH': '/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin'})
            try: rc = p.wait(secs)
            except subprocess.TimeoutExpired:
                rc = 'timeout'
                try: os.killpg(p.pid, signal.SIGKILL)
                except ProcessLookupError: pass
                p.wait()
            o.seek(0); return rc, o.read(limit)

    def sh(s, command, secs=120):
        rc, b = s.raw(['bash', '-c', command], secs); t = b.decode('utf-8', 'replace').replace('\x00', '')
        if len(t) > MAX_OUT: t = t[:MAX_OUT * 2 // 3] + f'\n\n... [{len(t) - MAX_OUT} characters left out here; print a smaller part to see them] ...\n\n' + t[-MAX_OUT // 3:]
        if rc == 'timeout': t += f'\n[stopped after {secs} seconds]'
        elif rc: t += f'\n[exit code {rc}]'
        return t or '[no output]'

    def show(s, path, page=None, sound=None):
        """A picture (or one page of a PDF) as (mime, base64), or sound as (format, base64); raises ValueError with a message for the judge. The file is opened inside the box, so a link cannot lead out of it."""
        rc, b = s.raw(['python3', '-I', '/opt/show.py', json.dumps(dict(path=path, page=page, sound=sound))], 90)
        try: r = json.loads(b.decode('utf-8', 'replace').strip().splitlines()[-1])
        except Exception: raise ValueError(f'could not open {path}: ' + b.decode('utf-8', 'replace')[-300:])
        if 'error' in r: raise ValueError(r['error'])
        return r
