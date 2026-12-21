"""The film that explains the study: copies it into the repository and writes its page.
usage: film.py <repository> [<folder that holds film.mp4, film.webp and film.vtt>]     run by hand, not part of round.sh
The film is not data of the run: it is in the repository because the repository holds everything this project made. It says nothing that the pages do not say, and its figures are checked against the tables here before it goes in."""
import pathlib, shutil, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import names as N

R = pathlib.Path(sys.argv[1]).resolve()
SRC = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else '/mnt/shared/site2/video')
FILES = ('film.mp4', 'film.webp', 'film.vtt')


def minutes(p):
    """how long the film runs, from the file itself"""
    try:
        s = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(p)], capture_output=True, text=True, timeout=60).stdout.strip()
        n = round(float(s))
        return f'{n // 60} minutes and {n % 60} seconds'
    except Exception:
        return ''


def page(out, how_long, size):
    return '\n\n'.join([
        '# The film',
        '[Front page](../README.md)',
        f'A film of {how_long} explains what this study did and what it found: one task of one job, how an assignment was invented for it, what the AI handed in, how the inspectors, the checker and the judges went over the work, '
        'what the map shows, and what a team of AI reviewers made of the same work afterwards.',
        f'- [film.mp4](film.mp4) — the film itself, {size:.0f} MB\n- [film.vtt](film.vtt) — its captions, which are also the whole script\n- [film.webp](film.webp) — the still that stands in front of it',
        'The voice is synthetic and the pictures are the map itself. Every figure the film gives is in this repository: the share of everyday work that needed no human effort and the hours it saved are on the '
        '[front page](../README.md#results), the harder assignments and the team of AI reviewers in [factory/README.md](../factory/README.md), and the ten rounds and the second look by the AI alone in '
        '[fixing-mistakes/README.md](../fixing-mistakes/README.md). It says that the graders are AI as well and that nobody has checked their work by hand, which is said on the front page too.'
        + (f' The film calls the model Claude, without a version. It is {N.NAME}.' if N.NAME != 'Claude' else '')])


if __name__ == '__main__':
    missing = [f for f in FILES if not (SRC / f).exists()]
    if missing: raise SystemExit(f'film: not in {SRC}: {missing}')
    out = R / 'video'; out.mkdir(exist_ok=True)
    for f in FILES: shutil.copy2(SRC / f, out / f)
    (out / 'README.md').write_text(page(out, minutes(out / 'film.mp4'), (out / 'film.mp4').stat().st_size / 1e6) + '\n')
    print('film:', {f: f'{(out / f).stat().st_size / 1e6:.1f} MB' for f in FILES}, minutes(out / 'film.mp4'))
