#!/usr/bin/env python3
"""
respirometer.py - raw respirometer logs to oxygen use, resting rate, peak and SDA.

    python respirometer.py RUN_SHEET.json [--out FOLDER] [--plot]

Everything about a run (which logs, which settings file, fish weights, meals,
clock checks, probe checks) is in the run sheet; nothing about a run is coded
here, so every fish is worked up the same way. pilot3_run_sheet.json is a
filled-in example, june_run_sheet_template.json is the blank for June.

Writes  <run>_results.csv    one row per fish
        <run>_readings.csv   one row per chamber per closed period
        <run>_checks.txt     what was corrected, what was thrown out, warnings
        <run>_traces.png     with --plot

Method, in order
 1  Meter time is the master clock. Controller times are moved onto it from the
    aux-input flush marks if the meter recorded them, otherwise from the clock
    checks on the run sheet.
 2  Probe span is corrected from 100 % at calibration to the reading in
    air-bubbled water after the run, in a straight line through time.
 3  % air saturation -> mg/L, record by record, with that record's temperature
    and the run's salinity (Benson & Krause, as in APHA 4500-O).
 4  One straight line per closed period, from `settle` seconds after FLUSH_OFF
    to 5 s before the next FLUSH_ON.
    Rate = -slope x (chamber + loop water - fish).
 5  Background = the same thing measured in the same chamber with no fish, before
    and after the run, joined by a straight line through time.
 6  Resting rate = 20th percentile of the readings between settling in and feeding.
 7  Handling: if a sham fish was run, an exponential is fitted to its excess after
    handling and taken off the other fish in proportion to resting rate.
 8  Peak = highest mean of 3 readings in a row. SDA = area above resting from
    feeding until the 5-reading mean is back within 5 % of resting, or fish out.
 9  Readings are dropped for missing records or scatter about the line.
    R2 is reported and never used: it falls with the slope, so an R2 limit
    throws away calm, small fish first.
"""
import argparse, json, re, sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import curve_fit

GUARD_S = 5             # stop this long before the next flush
MIN_FRACTION = 0.75     # of the records a reading should have
MAX_RESID_PCT = 0.50    # % air sat scatter about the line; the probe's own noise is 0.2
REST_QUANTILE = 0.20
PEAK_N, END_N, END_TOL = 3, 5, 0.05


def do_saturation(temp_c, sal, kpa=101.325):
    """mg/L at 100 % air saturation."""
    t = np.asarray(temp_c, float) + 273.15
    ln_c = (-139.34411 + 1.575701e5/t - 6.642308e7/t**2 + 1.243800e10/t**3 - 8.621949e11/t**4
            - sal*(1.7674e-2 - 10.754/t + 2140.7/t**2))
    p = kpa/101.325
    pwv = np.exp(11.8571 - 3840.70/t - 216961/t**2)
    return np.exp(ln_c)*p*(1 - pwv/p)/(1 - pwv)


def expand(ch):
    """'1-4' -> [1,2,3,4];  '5' -> [5];  '1,3' -> [1,3]"""
    out = []
    for part in re.split(r'[;, ]+', str(ch).strip()):
        m = re.fullmatch(r'(\d+)-(\d+)', part)
        if m:
            out += range(int(m[1]), int(m[2]) + 1)
        elif re.fullmatch(r'\d+(\.0)?', part):
            out.append(int(float(part)))
    return out


def read_optode(path):
    serial = None
    with open(path) as f:
        for line in f:
            if not line.startswith('#'):
                break
            m = re.search(r's/n\s+(\S+)', line)
            serial = m[1] if m else serial
    d = pd.read_csv(path, comment='#', na_values=['---', ''])
    d['t'] = pd.to_datetime(d['date'] + ' ' + d['time'])
    return serial, d.sort_values('t').drop_duplicates('t').reset_index(drop=True)


def read_controller(path):
    c = pd.read_csv(path, dtype=str, keep_default_na=False)
    c['t'] = pd.to_datetime(c['date'] + ' ' + c['time'])
    return c


def sec(t, t0):
    return (pd.Timestamp(t) - t0).total_seconds()


class Run:
    def __init__(self, sheet_path):
        self.dir = Path(sheet_path).resolve().parent
        self.s = json.load(open(sheet_path))
        self.notes = []
        blank = [k for k in ('salinity_ppt', 'fish_in', 'fed', 'fish_out') if not self.s.get(k)]
        blank += [f'chamber {c}: {k}' for c, v in self.s['chambers'].items() for k in ('weight_g', 'feed_g_dry') if k in v and v[k] is None]
        if blank:
            sys.exit('Run sheet not filled in: ' + ', '.join(blank) + '\n(an empty chamber has weight_g 0)')
        self.settings = json.load(open(self.path(self.s['settings_file'])))
        self.ctl = read_controller(self.path(self.s['controller_log']))
        self.meters = {}
        for f in self.s['optode_logs']:
            serial, d = read_optode(self.path(f))
            if serial in self.meters:
                sys.exit(f'two logs from meter {serial}; join them first')
            self.meters[serial] = d
        self.t0 = min(d.t.iloc[0] for d in self.meters.values())
        for d in self.meters.values():
            d['s'] = (d.t - self.t0).dt.total_seconds()
        self.chan = {c['id']: c for c in self.settings['channels']}
        self.info = {int(k): v for k, v in self.s['chambers'].items()}

    def path(self, p):
        p = Path(p)
        return p if p.is_absolute() else self.dir/p

    def say(self, *a):
        self.notes.append(' '.join(str(x) for x in a))

    def when(self, what, ch=None):
        """'fish_in', 'fed' or 'fish_out' in seconds; a chamber's own entry beats the run's"""
        return sec(self.info.get(ch, {}).get(what) or self.s[what], self.t0)

    # ---- clock ------------------------------------------------------------
    def offset_fn(self, serial):
        """controller minus meter clock, seconds, as a function of controller time"""
        m = self.s.get('meters', {}).get(serial, {})
        chk = m.get('clock_checks') or self.s.get('clock_checks') or []
        pts = [(sec(c['controller'], self.t0), sec(c['controller'], self.t0) - sec(c['meter_pc'], self.t0)) for c in chk]
        if not pts:
            sys.exit(f'no clock check for meter {serial}: need at least one on the run sheet')
        source = f'{len(pts)} clock checks'
        d, aux_ch = self.meters[serial], m.get('aux_channel')
        col = self.s.get('aux_column', 'aux_in')
        if aux_ch and col in d:
            on = pd.to_numeric(d[col], errors='coerce').fillna(0).values > 0.5
            edges = d.s.values[1:][on[1:] & ~on[:-1]]
            ev = np.array([sec(t, self.t0) for t, c, e in zip(self.ctl.t, self.ctl.channel, self.ctl.event)
                           if e == 'FLUSH_ON' and aux_ch in expand(c)])
            base, got = np.array(sorted(pts)), []
            for x in ev:
                off = got[-1][1] if got else np.interp(x, base[:, 0], base[:, 1])
                if len(edges):
                    j = np.argmin(abs(edges - (x - off)))
                    if abs(edges[j] - (x - off)) < 60:
                        got.append((x, x - edges[j]))
            if len(got) >= 3:
                pts, source = got, f'{len(got)} aux flush marks (channel {aux_ch})'
            else:
                self.say(f'WARNING meter {serial}: aux column present but flush marks not matched, used clock checks')
        p = np.array(sorted(pts), float)
        if len(p) == 1:
            self.say(f'WARNING meter {serial}: one clock check only, drift cannot be removed')
            fn = lambda x: np.full_like(np.asarray(x, float), p[0, 1])
        else:
            k = np.polyfit(p[:, 0], p[:, 1], 1) if source.startswith(f'{len(p)} aux') else None
            lo = (p[1, 1]-p[0, 1])/(p[1, 0]-p[0, 0]); hi = (p[-1, 1]-p[-2, 1])/(p[-1, 0]-p[-2, 0])
            def fn(x):
                x = np.asarray(x, float)
                if k is not None:                       # 5 s record step: smooth with a line
                    return np.polyval(k, x)
                y = np.interp(x, p[:, 0], p[:, 1])
                y = np.where(x < p[0, 0], p[0, 1] + lo*(x-p[0, 0]), y)
                return np.where(x > p[-1, 0], p[-1, 1] + hi*(x-p[-1, 0]), y)
        self.say(f'Clock, meter {serial}: {source}. Controller ahead by {fn(p[0,0]):.0f} s at the start, {fn(p[-1,0]):.0f} s at the end.')
        return fn

    # ---- one chamber ------------------------------------------------------
    def series(self, ch):
        c, info = self.chan[ch], self.info[ch]
        d, port = self.meters[c['meter']], c['port']
        pct, temp = d[f'o2_ch{port}_pct'].values.astype(float), d[f'temp_ch{port}_C'].values.astype(float)
        cal = self.s['probe_checks']
        t1 = sec(cal['calibrated'], self.t0); t2 = sec(cal['rechecked'], self.t0)
        after = info.get('recheck_100_pct')
        if not after:
            self.say(f'WARNING chamber {ch}: no 100 % check after the run, span drift not corrected'); after = 100.0
        span = 1 + (after/100 - 1)*np.clip((d.s.values - t1)/(t2 - t1), 0, 1)
        if abs(after - 100) > 2:
            self.say(f'Chamber {ch}: probe read {after} % in 100 % water afterwards; span corrected. Replace the cap.')
        pct = pct/span
        return d.s.values, pct, temp, pct/100*do_saturation(temp, self.s['salinity_ppt'], self.s.get('pressure_kpa', 101.325))

    def readings(self):
        offs = {m: self.offset_fn(m) for m in self.meters}
        rows = []
        for ch, info in self.info.items():
            c = self.chan[ch]
            s, pct, temp, mgl = self.series(ch)
            ev = [(sec(t, self.t0), e) for t, q, e in zip(self.ctl.t, self.ctl.channel, self.ctl.event)
                  if e in ('FLUSH_ON', 'FLUSH_OFF') and ch in expand(q)]
            x = np.array([e[0] for e in ev]); x = x - offs[c['meter']](x)
            ev = list(zip(x, [e[1] for e in ev]))
            vol0 = info.get('water_volume_l', c['water_volume_l'])
            kg = (info.get('weight_g') or 0)/1000
            tin, tout = (self.when('fish_in', ch), self.when('fish_out', ch)) if kg else (None, None)
            settle = max(c['wait_s'], self.s.get('min_settle_s', 0))
            step = np.median(np.diff(s))
            k = 0
            for (a, ea), (b, eb) in zip(ev, ev[1:]):
                if ea != 'FLUSH_OFF' or eb != 'FLUSH_ON':
                    continue
                k += 1
                lo, hi = a + settle, b - GUARD_S
                fish = bool(kg) and lo >= tin and hi <= tout + 60
                cut = bool(kg) and not fish and (lo < tin < hi or lo < tout < hi)
                m = (s >= lo) & (s <= hi) & np.isfinite(mgl)
                n, want = int(m.sum()), (hi - lo)/step
                row = dict(chamber=ch, reading=k, mid_s=(lo+hi)/2, fish=fish, n=n)
                why = ''
                if want < 10 or n < max(10, MIN_FRACTION*want):
                    why = 'too few records'
                elif cut:
                    why = 'fish moved in or out'
                if n >= 10:
                    h = s[m]/3600
                    X = np.vstack([np.ones(n), h - h.mean()]).T
                    y = mgl[m]
                    b_, *_ = np.linalg.lstsq(X, y, rcond=None)
                    r = y - X @ b_
                    sd = np.sqrt((r @ r)/(n - 2))
                    vol = vol0 - (kg if fish else 0)           # fish taken as 1 kg/L
                    cs = do_saturation(temp[m].mean(), self.s['salinity_ppt'])
                    sd_pct = 100*sd/cs
                    if not why and sd_pct > MAX_RESID_PCT:
                        why = 'scatter about the line'
                    inwin = (s >= a) & (s <= b)
                    row.update(temp_c=temp[m].mean(), o2_low_pct=pd.Series(pct[inwin]).rolling(3, center=True).mean().min(),
                               rate=-b_[1]*vol, se=sd/np.sqrt(((h-h.mean())**2).sum())*vol, scatter_pct=sd_pct,
                               r2=1 - (r @ r)/((y-y.mean())**2).sum())
                row['dropped'] = why
                rows.append(row)
            # oxygen should turn upward where the corrected clock says the flush starts
            rel, val = [], []
            for q, e in ev:
                m = (s > q - 90) & (s < q + 90) & np.isfinite(pct)
                if e == 'FLUSH_ON' and kg and tin + 600 < q < tout - 600 and m.sum() > 25:
                    rel.append(np.round((s[m] - q)/step)*step); val.append(pct[m] - pct[m].mean())
            if rel:
                mean = pd.Series(np.concatenate(val)).groupby(np.concatenate(rel)).mean()
                turn = float(mean.idxmin())
                self.say(f'Chamber {ch}: oxygen turns up within {step:.0f} s of t = {turn:+.0f} s on the corrected flush clock ({len(rel)} flushes)')
                if abs(turn) > 15:
                    self.say(f'WARNING chamber {ch}: flush marks and oxygen trace do not line up; check the clock')
        self.r = pd.DataFrame(rows)
        self.r['mid_time'] = self.t0 + pd.to_timedelta(self.r.mid_s.round(), unit='s')
        for ch, g in self.r.groupby('chamber'):
            b = g[g.dropped != '']
            self.say(f'Chamber {ch}: {len(g)} closed periods, {len(b)} dropped'
                     + (': ' + ', '.join(f'{v} {k}' for k, v in b.dropped.value_counts().items()) if len(b) else ''))

    # ---- background -------------------------------------------------------
    def background(self, shape='linear'):
        """mg/h in each chamber with no fish, at each reading's time"""
        out = pd.Series(np.nan, index=self.r.index)
        self.bg = {}
        for ch, g in self.r.groupby('chamber'):
            if not self.info[ch].get('weight_g'):
                continue
            e = g[(~g.fish) & (g.dropped == '')]
            tin, tout = self.when('fish_in', ch), self.when('fish_out', ch)
            pre, post = e[e.mid_s < tin], e[e.mid_s > tout]
            if len(pre) < 3 or len(post) < 3:
                self.say(f'WARNING chamber {ch}: {len(pre)} empty readings before and {len(post)} after; background is weak')
            if len(pre) == 0 and len(post) == 0:
                out[g.index] = 0; self.bg[ch] = (np.nan, np.nan); continue
            b1 = pre.rate.mean() if len(pre) else np.nan
            b2 = post.rate.mean() if len(post) else np.nan
            self.bg[ch] = (b1, b2)
            b1, b2 = (b2 if np.isnan(b1) else b1), (b1 if np.isnan(b2) else b2)
            t1 = pre.mid_s.mean() if len(pre) else tin
            t2 = post.mid_s.mean() if len(post) else tout
            f = np.clip((g.mid_s - t1)/(t2 - t1), 0, 1)
            if shape == 'exponential' and b1 > 0 and b2 > 0:
                out[g.index] = b1*(b2/b1)**f
            elif shape == 'none':
                out[g.index] = 0
            else:
                out[g.index] = b1 + (b2 - b1)*f
        return out

    # ---- fish -------------------------------------------------------------
    def rest(self, ch, g, how='q20'):
        w0 = self.when('fish_in', ch) + 3600*self.s.get('settling_h', 6)
        v = g[(g.mid_s > w0) & (g.mid_s < self.when('fed', ch))].net.values
        if how == 'low10':                                   # mean of the lowest tenth
            return np.sort(v)[:max(3, int(round(0.1*len(v))))].mean()
        if how == 'median':
            return np.median(v)
        return np.quantile(v, REST_QUANTILE)

    def work_up(self, bg='linear', rest='q20', handling=True, hand_scale=1.0, to_end=False):
        r = self.r.copy()
        r['bg'] = self.background(bg)
        r['net'] = r.rate - r.bg
        good = r[r.fish & (r.dropped == '')]
        fish = {ch: g for ch, g in good.groupby('chamber')}
        rmr = {ch: self.rest(ch, g, rest) for ch, g in fish.items()}
        sham = next((ch for ch in fish if self.info[ch].get('treatment') == 'sham'), None)
        A = tau = 0.0
        if sham:
            g = fish[sham]; fed = self.when('fed', sham); g = g[g.mid_s > fed]
            x, y = (g.mid_s.values - fed)/3600, g.net.values/rmr[sham] - 1
            # soft_l1: brief bursts of activity should not steer the decay
            (A, tau), _ = curve_fit(lambda t, a, k: a*np.exp(-t/k), x, y, p0=(1.5, 2), loss='soft_l1', f_scale=0.05, method='trf')
        self.hand = (sham, A, tau)
        out = {}
        for ch, g in fish.items():
            fed, tout = self.when('fed', ch), self.when('fish_out', ch)
            g = g[g.mid_s > fed]
            h = (g.mid_s.values - fed)/3600
            take = A*np.exp(-h/tau)*rmr[ch]*hand_scale if (sham and handling and ch != sham) else np.zeros(len(h))
            net = g.net.values - take
            ser = pd.Series(net)
            pk = ser.rolling(PEAK_N, center=True).mean()
            gross = pd.Series(g.net.values).rolling(PEAK_N, center=True).mean()
            i = int(pk.idxmax())
            near = ser.rolling(END_N, center=True).mean()
            back = [j for j in range(i, len(h)) if near[j] <= rmr[ch]*(1+END_TOL)]
            done = bool(back) and not to_end
            j = back[0] if done else len(h) - 1
            hh = np.r_[0, h[:j+1]]; ex = np.r_[net[0], net[:j+1]] - rmr[ch]
            if not done:
                hh = np.r_[hh, (tout-fed)/3600]; ex = np.r_[ex, ex[-1]]
            tail = 0.0
            if not done:                       # what was still to come, if the decline carried on as it was going
                late = h > h[-1] - 12
                try:
                    (a0, k0), _ = curve_fit(lambda x, a, k: a*np.exp(-(x-hh[-1])/k), h[late], net[late]-rmr[ch],
                                            p0=(0.1*rmr[ch], 8), loss='soft_l1', f_scale=0.05*rmr[ch], method='trf', bounds=([0, 1], [np.inf, 48]))
                    tail = a0*k0
                except RuntimeError:
                    tail = np.nan
            out[ch] = dict(rest=rmr[ch], peak=pk[i], peak_h=h[i], peak_gross=gross.max(), peak_single=g.net.max(),
                           sda=float(np.trapezoid(ex, hh)), sda_h=hh[-1], done=done, tail=float(tail))
        self.work = r
        return out

    def results(self):
        base = self.work_up()
        keep = self.work.copy(); hand = self.hand; rows = []
        variants = {'background exponential': dict(bg='exponential'), 'resting = lowest tenth': dict(rest='low10'),
                    'resting = median': dict(rest='median'), 'integrated to fish out': dict(to_end=True)}
        if hand[0]:
            variants |= {'handling 25 % smaller': dict(hand_scale=.75), 'handling 25 % larger': dict(hand_scale=1.25)}
        alt = {k: self.work_up(**v) for k, v in variants.items()}
        raw = self.work_up(handling=False)
        self.work, self.hand = keep, hand
        self.alt, self.raw, self.base = alt, raw, base
        ox = self.s.get('oxycalorific_kj_per_g', 13.6)
        for ch, b in base.items():
            i = self.info[ch]; kg = i['weight_g']/1000
            kj = (i.get('feed_g_dry') or 0)*(i.get('feed_kj_per_g') or 0)
            g = keep[(keep.chamber == ch) & keep.fish]
            pre, post = self.bg[ch]; tail = b['tail']
            row = dict(run=self.s['run'], chamber=ch, fish_id=i.get('fish_id', ''), treatment=i.get('treatment', ''),
                       weight_g=i['weight_g'], feed_g_dry=i.get('feed_g_dry'), meal_kj=round(kj, 2) if kj else None,
                       resting_mg_h=round(b['rest'], 1), resting_mg_kg_h=round(b['rest']/kg, 0),
                       peak_mg_h=round(b['peak'], 1), peak_mg_kg_h=round(b['peak']/kg, 0), peak_x_resting=round(b['peak']/b['rest'], 2),
                       peak_h_after_feeding=round(b['peak_h'], 1), peak_before_handling_taken_off_mg_h=round(b['peak_gross'], 1))
            if kj:
                v = [a[ch]['sda'] for a in alt.values()] + [b['sda']]
                row.update(sda_mg_o2=round(b['sda']), sda_low_mg_o2=round(min(v)), sda_high_mg_o2=round(max(v)),
                           sda_pct_of_meal_energy=round(b['sda']*ox/1000/kj*100, 1),
                           sda_pct_low=round(min(v)*ox/1000/kj*100, 1), sda_pct_high=round(max(v)*ox/1000/kj*100, 1),
                           sda_before_handling_taken_off_mg_o2=round(raw[ch]['sda']), sda_hours=round(b['sda_h'], 1),
                           back_to_resting_before_fish_out='yes' if b['done'] else 'no', sda_still_to_come_est_mg_o2=round(tail))
                if not b['done']:
                    self.say(f'WARNING chamber {ch}: not back to resting when the fish came out; SDA is cut short')
            low = g.o2_low_pct
            row.update(background_before_mg_h=round(pre, 2), background_after_mg_h=round(post, 2),
                       readings_used=int((g.dropped == '').sum()), readings_total=len(g),
                       median_se_resting_pct=round(100*g[g.dropped == ''].se.median()/b['rest'], 1),
                       lowest_o2_pct=round(low.min(), 1), readings_below_80pct=int((low < 80).sum()))
            if low.min() < 80:
                self.say(f'WARNING chamber {ch}: oxygen fell below 80 % in {(low<80).sum()} of {len(g)} closed periods, lowest {low.min():.0f} %')
            rows.append(row)
        if hand[0]:
            self.say(f'Handling, from sham fish in chamber {hand[0]}: excess = {hand[1]:.2f} x resting at feeding, 1/e time {hand[2]:.1f} h')
        for k, a in alt.items():
            self.say(f'SDA if {k}: ' + ', '.join(f'ch{c} {a[c]["sda"]:.0f} mg' for c in a if self.info[c].get('feed_g_dry')))
        return pd.DataFrame(rows)

    def plot(self, path):
        import matplotlib; matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        import matplotlib.dates as md
        w = self.work; chs = list(self.base)
        fig, ax = plt.subplots(len(chs), 1, figsize=(9, 2.3*len(chs)), sharex=True, squeeze=False)
        for a, ch in zip(ax[:, 0], chs):
            g = w[(w.chamber == ch) & w.fish & (w.dropped == '')]; i = self.info[ch]
            a.plot(g.mid_time, g.net, '.-', ms=3, lw=.7, color='#1f5f8b', label='fish, background off')
            a.plot(g.mid_time, g.bg, lw=1, color='#b5651d', label='background')
            a.axhline(self.base[ch]['rest'], color='#444', lw=.8, ls='--', label='resting')
            a.axvline(pd.Timestamp(self.s['fed']), color='#a33', lw=.8)
            a.set_title(f"Chamber {ch}: {i['weight_g']} g, {i.get('treatment','')}", fontsize=9, loc='left')
            a.set_ylabel('mg O2/h', fontsize=8); a.set_ylim(0); a.tick_params(labelsize=8)
        ax[0, 0].legend(fontsize=7, ncol=3, loc='upper right'); ax[-1, 0].xaxis.set_major_formatter(md.DateFormatter('%a %H:%M'))
        fig.tight_layout(); fig.savefig(path, dpi=150); plt.close(fig)


def main():
    p = argparse.ArgumentParser(description='Respirometer logs to resting rate, peak and SDA')
    p.add_argument('run_sheet'); p.add_argument('--out'); p.add_argument('--plot', action='store_true')
    a = p.parse_args()
    run = Run(a.run_sheet); name = run.s['run']
    out = Path(a.out) if a.out else run.dir
    out.mkdir(parents=True, exist_ok=True)
    run.readings()
    res = run.results()
    res.to_csv(out/f'{name}_results.csv', index=False)
    r = run.work
    cols = dict(chamber='chamber', reading='reading', mid_time='mid_time', fish='fish_in_chamber', temp_c='temp_c', n='records',
                rate='total_mg_h', bg='background_mg_h', net='fish_mg_h', se='se_mg_h', scatter_pct='scatter_pct_sat', r2='r2',
                o2_low_pct='lowest_o2_pct', dropped='dropped')
    o = r[list(cols)].rename(columns=cols)
    o.loc[~o.fish_in_chamber, 'fish_mg_h'] = np.nan
    o.round({'temp_c': 2, 'total_mg_h': 3, 'background_mg_h': 3, 'fish_mg_h': 3, 'se_mg_h': 3, 'scatter_pct_sat': 3, 'r2': 4,
             'lowest_o2_pct': 1}).to_csv(out/f'{name}_readings.csv', index=False)
    (out/f'{name}_checks.txt').write_text('\n'.join(run.notes) + '\n')
    if a.plot:
        run.plot(out/f'{name}_traces.png')
    print(res.T.to_string()); print(); print('\n'.join(run.notes))


if __name__ == '__main__':
    main()
