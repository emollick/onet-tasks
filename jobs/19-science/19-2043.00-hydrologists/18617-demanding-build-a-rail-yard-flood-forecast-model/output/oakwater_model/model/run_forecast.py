"""Start here.  Reads the inputs folder, makes the forecast and writes the workbook."""
import sys, os, csv, traceback, subprocess
try:
    import numpy, openpyxl  # noqa
except ImportError:
    print('\nOne-time set-up has not been done on this computer.\nRun SETUP_ONCE first, then try again.\n'); sys.exit(2)
from report import *

ROOT = os.path.dirname(HERE); OUT = os.path.join(ROOT, 'forecasts'); LOG = os.path.join(OUT, 'run_history.csv')
COLS = ['run', 'made_from', 'q50', 'q90', 'y10', 'y50', 'y90', 'p_low', 'p_mid', 'p_up']


def main(folder=None, out=None):
    folder = folder or os.path.join(ROOT, 'inputs'); os.makedirs(OUT, exist_ok=True)
    print('Reading the inputs folder and running the model. This takes about 20 seconds ...')
    f = make_forecast(folder); hist = []
    if os.path.exists(LOG):
        with open(LOG, newline='') as h: hist = list(csv.DictReader(h))
    run = np.datetime64(f['q_run'], 's').astype(dt.datetime).strftime('%Y%m%d_%HZ'); tag = utc_to_local(f['now']).strftime('%b%d_%H%M')
    path = out or os.path.join(OUT, f'Oakwater_forecast_{run}_readings_{tag}.xlsx')
    cur = [h for h in hist if not (h['run'] == lab(f['q_run']) and h['made_from'] == lab(f['now']))]
    try:
        s = build(f, path, cur)
    except PermissionError:
        raise InputProblem(f'{os.path.basename(path)} is open in Excel. Close it and run again.')
    s['run'] = lab(f['q_run']); cur.append({k: (f'{s[k]:.4f}' if isinstance(s[k], float) else s[k]) for k in COLS})
    with open(LOG, 'w', newline='') as h:
        w = csv.DictWriter(h, COLS); w.writeheader(); w.writerows(cur)
    print('\n' + '=' * 66); print(f"  Forecast issued {s['run']}, readings to {s['made_from']}")
    print(f"  Yard peak: most likely {s['y50']:.1f} ft (yard plan). Plan for {s['y10']:.1f} to {s['y90']:.1f} ft.")
    print(f"  River peak at Purdy Avenue: most likely {s['q50']:,.0f} cfs.")
    for g in s['groups']: print(f"  {g['name']:<7}tracks {g['tracks']}: chance of damage {pct(g['p'])}")
    print('=' * 66)
    for w in f['warn']: print('  CHECK: ' + w)
    print(f'\nWorkbook saved:\n  {path}\n')
    return f, s, path


if __name__ == '__main__':
    try:
        _, _, p = main()
        if '--open' in sys.argv:
            try:
                os.startfile(p) if os.name == 'nt' else subprocess.call(['open', p])
            except Exception:
                pass
    except InputProblem as e:
        print('\nTHE FORECAST DID NOT RUN.\n  ' + str(e) + '\n'); sys.exit(1)
    except Exception:
        print('\nTHE FORECAST DID NOT RUN. Something unexpected is wrong. Send this whole message to the modeler:\n'); traceback.print_exc(); sys.exit(1)
