"""What an outside judge costs: today's prices from OpenRouter's public list, times the tokens a step takes (measured with the model of the project's own judges through this same program, then corrected with each judge's own use as soon as there is some)."""
import json, pathlib, statistics as st, time
import agent as A
HERE = pathlib.Path(__file__).resolve().parent
SETS = json.loads((HERE / 'config.json').read_text()).get('sets', {})
STEPS = dict(chain=['i', 'i', 'c', 'j', 't', 'h'], time=['t', 'h'], place=['j'], side=['v'], inspect=['i', 'i'])      # i inspection, c check, j place among 100 professionals, t what is left to do, h hours from scratch (once for all the work on one request), v side by side


def look(router, model, tier=None):
    """-> dict(price=(in, out, cache read, cache write) per token to plan with, cheapest, n companies, image, audio, name). The middle price of the companies that serve the model is used, so the real bill is often lower."""
    code, j = router.get(f'/models/{model}/endpoints')
    if code != 200 or not (j.get('data') or {}).get('endpoints'): raise A.Failed(f'OpenRouter does not list {model} ({code})')
    d = j['data']; f = lambda e, k: float((e['pricing'] or {}).get(k) or 0); E = [e for e in d['endpoints'] if (e.get('uptime_last_30m') is None or e['uptime_last_30m'] > 60) and not any(str(e.get('tag') or '').endswith('/' + x) for x in ('fast', 'priority', 'ultrafast', 'turbo', 'highspeed', 'prime'))] or d['endpoints']
    flex = [e for e in E if str(e.get('tag') or '').endswith('/flex')]; std = [e for e in E if e not in flex] or E; use = flex if tier == 'flex' and flex else std
    use = sorted(use, key=lambda e: f(e, 'prompt') * 8 + f(e, 'completion')); m = use[len(use) // 2]; top = sorted(std, key=lambda e: f(e, 'prompt') * 8 + f(e, 'completion'))[len(std) // 2]
    P = lambda e: (f(e, 'prompt'), f(e, 'completion'), f(e, 'input_cache_read') or f(e, 'prompt'), max(f(e, 'input_cache_write'), f(e, 'prompt')))
    a = (d.get('architecture') or {}).get('input_modalities') or []
    return dict(name=d.get('name') or model, price=P(m), hold=P(top), cheapest=P(use[0]), companies=len({e.get('provider_name') for e in use}), image='image' in a, audio='audio' in a, tools=any('tools' in (e.get('supported_parameters') or []) for e in use), when=time.strftime('%Y-%m-%d %H:%MZ', time.gmtime()))


def measured():
    """average tokens of one step, measured twice with the model of the project's own judges: quick = through this program, thorough = through the present graders' setup, where the same step takes more turns. {quick|thorough: {set: {step: dict(new, cached, out)}}}"""
    return json.loads((HERE / 'tokens.json').read_text())


def cost(t, price): return t['new'] * price[3] + t['cached'] * price[2] + t['out'] * price[1]


def own(rows, judge, way, set_):
    """What this judge's finished judgments of this kind cost, divided by what was expected (the average, because a few large pieces cost much more than the rest): on this set of tasks, or on all of them if there are fewer than two here; None if there are fewer than two at all"""
    like = lambda s: SETS.get(s, {}).get('like', s); set_ = like(set_); f = lambda w: [(x['ratio'], like(x['piece'].split('/')[0])) for x in rows if x.get('judge') == judge and x.get('way') == w and x.get('ratio')]; r = f(way)
    if way == 'inspect' and len(r) < 2: r = f('chain')      # its first two steps
    r = [a for a, s in r if s == set_] if sum(s == set_ for _, s in r) > 1 else [a for a, _ in r]
    return sum(r) / len(r) if len(r) > 1 else None


def estimate(way, set_, price, T, ratio=None, share=1.0):
    """dollars for one piece asked in this way: (low, expected, high). ratio = the judge's own cost so far, divided by what was expected; share = this piece's part of the question about the request itself"""
    set_ = SETS.get(set_, {}).get('like', set_); q, t = (sum(cost((T[k].get(set_) or {}).get(x) or T[k]['gdp'][x], price) * (share if x == 'h' else 1) for x in STEPS[way]) for k in ('quick', 'thorough')); m = (q + t) / 2
    return (m * ratio * .8, m * ratio, m * ratio * 1.25) if ratio else (min(q, t) * .7, m, max(q, t) * 1.6)
