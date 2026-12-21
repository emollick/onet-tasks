"""An outside judge at work. Talks to OpenRouter, runs the judge's tool calls in the locked box (box.py), and keeps the spending under a cap.
The questions are the same ones the present judges answer; only the machinery around them is different."""
import gzip, json, os, pathlib, random, re, threading, time, uuid
import jsonschema, requests
BASE = os.environ.get('OPENROUTER_BASE', 'https://openrouter.ai/api/v1').rstrip('/')
KEY = os.environ.get('OPENROUTER_API_KEY') or 'added-on-the-way-by-the-environment'  # with the key kept in the environment's network secrets this text is replaced outside this machine
MAX_OUT, MAX_TURNS, LONG, TOO_LONG = 24_000, 70, 170_000, 240_000     # tokens per answer, turns per step, tokens of conversation at which the judge is told to finish, and at which the step is given up
IMG, SND = 2_500, 35     # tokens held back for a picture, and for a second of sound
LONGEST = 900     # seconds for one answer. The longest of 95,000 took 387; once a company never answered while the line was kept open, and a judge waited for good


class Stop(Exception): """The run has to end: the cap, the credits or the key."""
class Failed(Exception): """This step did not work out; others can go on."""
class Leak(Failed): """Something private was about to be sent."""


class Money:
    """Every request first holds its highest possible cost, so the cap holds even with many judges at work. One line per request goes to the ledger."""
    def __init__(s, cap, ledger, spent=0.0): s.cap, s.path, s.spent, s.held, s.c = cap, pathlib.Path(ledger), spent, 0.0, threading.Condition(); s.extra = {}; s.by = {}; s.path.parent.mkdir(parents=True, exist_ok=True)
    def hold(s, x):
        with s.c:
            while s.spent + s.held + x > s.cap:
                if s.held < 1e-9: raise Stop(f'the cap of ${s.cap:.2f} is reached (${s.spent:.2f} spent; the next request could cost up to ${x:.2f})')
                s.c.wait(5)
            s.held += x
    def settle(s, x, cost, rec):
        with s.c:
            s.held = max(0.0, s.held - x); s.spent += cost; k = str(rec.get('tag')).rpartition(':')[0]; s.by[k] = s.by.get(k, 0.0) + cost     # by judgment
            with s.path.open('a') as f: f.write(json.dumps(dict(t=round(time.time(), 1), cost=round(cost, 6), **s.extra, **rec)) + '\n')
            s.c.notify_all()


class Router:
    """The connection to OpenRouter."""
    def __init__(s, money, never=None, tries=8, pause=3.0): s.money = money; s.never = re.compile('|'.join(never), re.I) if never else None; s.tries = tries; s.pause = pause; s.local = threading.local(); s.halt = None; s.sem = None
    def http(s):
        if not hasattr(s.local, 'h'): s.local.h = requests.Session(); s.local.h.headers.update({'Authorization': f'Bearer {KEY}', 'User-Agent': 'judge/1'})
        return s.local.h
    def get(s, path): r = s.http().get(BASE + path, timeout=60); return r.status_code, (r.json() if 'json' in r.headers.get('content-type', '') else {'error': {'message': r.text[:300]}})

    def key(s):
        """What the key may spend. Only numbers are kept; the key's owner and workspace are dropped here."""
        code, j = s.get('/key'); d = (j or {}).get('data') or {}
        try: c2, j2 = s.get('/credits') if code == 200 else (0, {}); e = (j2 or {}).get('data') or {}; credits = e['total_credits'] - e['total_usage'] if c2 == 200 else None      # what is left on the account itself, which can be less than the key's limit
        except (KeyError, TypeError, AttributeError, requests.RequestException): credits = None
        return dict(ok=code == 200, code=code, limit=d.get('limit'), left=d.get('limit_remaining'), reset=d.get('limit_reset'), used=d.get('usage'), expires=d.get('expires_at'), management=bool(d.get('is_management_key') or d.get('is_provisioning_key')), credits=credits)

    def chat(s, body, price, size, tag):
        """One answer. price = (in, out, cache read, cache write) in dollars per token; size = estimated prompt tokens."""
        raw = json.dumps(body)
        if s.never:
            m = s.never.search(re.sub(r'"(data:[a-z]+/[a-z0-9.+-]+;base64,|data": ")[A-Za-z0-9+/=]{200,}', '"', raw))
            if m: raise Leak(f'"{m.group(0)}" was about to be sent')
        top = size * max(price[0], price[3]) + body['max_tokens'] * price[1]; last = ''; tier = body.get('service_tier')
        for k in range(s.tries):
            if s.halt: raise Stop(s.halt)
            if tier and k >= 4: body = {a: b for a, b in body.items() if a != 'service_tier'}  # the cheaper tier is full: go on at the normal price
            s.money.hold(top); t0 = time.time(); cost = 0.0; rec = dict(tag=tag, model=body['model'], try_=k); wait = None
            try:
                try: r = s.http().post(BASE + '/chat/completions', data=json.dumps(body), headers={'Content-Type': 'application/json'}, timeout=(30, LONGEST), stream=True); text = all_of(r, t0 + LONGEST).decode('utf-8', 'replace').strip()
                except requests.RequestException as x:
                    # nobody knows whether this one was billed: count the prompt and a short answer, so that the cap errs on the safe side
                    if not isinstance(x, requests.ConnectTimeout): cost = size * price[0] + 2000 * price[1]
                    rec.update(ok=False, err=f'connection: {type(x).__name__}', guess=True); last = rec['err']; r = None
                if r is not None:
                    try: j = json.loads(text or '{}')
                    except ValueError: j = {'error': {'code': r.status_code if r.status_code != 200 else 502, 'message': text[:200]}}
                    if not isinstance(j, dict): j = {'error': {'code': 502, 'message': 'unexpected answer'}}
                    ch = (j.get('choices') or [{}])[0]; err = j.get('error') or ch.get('error'); u = j.get('usage') or {}; d = u.get('prompt_tokens_details') or {}; o = u.get('completion_tokens_details') or {}
                    if u:
                        cost = u.get('cost'); n, c, w = u.get('prompt_tokens') or 0, d.get('cached_tokens') or 0, d.get('cache_write_tokens') or 0
                        if cost is None: cost = max(0, n - c - w) * price[0] + c * price[2] + w * price[3] + (u.get('completion_tokens') or 0) * price[1]
                        rec.update(p=n, c=c, w=w, o=u.get('completion_tokens') or 0, r=o.get('reasoning_tokens') or 0)
                    rec.update(ok=not err and bool(ch.get('message')), secs=round(time.time() - t0, 1), by=j.get('provider'), tier=j.get('service_tier'), gen=j.get('id'), served=j.get('model'))
                    if rec['ok']: return j, cost, rec
                    err = err if isinstance(err, dict) else {'message': str(err or 'empty answer')}; code = str(err.get('code') or ''); code = int(code) if code.isdigit() else r.status_code if r.status_code != 200 else 502
                    msg = str(err.get('message') or '')[:300]; meta = err.get('metadata') or {}; rec.update(err=f'{code} {msg}'); last = rec['err']; ra = str(r.headers.get('Retry-After') or meta.get('retry_after_seconds') or '')
                    wait = float(ra) if ra.replace('.', '', 1).isdigit() else None
                    if code == 401: s.halt = 'OpenRouter does not accept the key, or there is none'
                    elif code == 402 and wait is None: s.halt = f'OpenRouter has no credits left for this key ({msg})'
                    elif code == 403 and re.search('limit|budget|credit', msg, re.I) and not re.search('moderation|flagged', msg, re.I): s.halt = f'the key has reached its limit at OpenRouter ({msg})'
                    if s.halt: raise Stop(s.halt)
                    if code in (400, 403, 404, 413, 422): raise Failed(f'OpenRouter refused the request: {last}')
            finally: s.money.settle(top, cost or 0.0, rec)
            time.sleep(min(120, wait if wait is not None else s.pause * 2 ** min(k, 5) * (0.7 + 0.6 * random.random())))
        raise Failed(f'no answer after {s.tries} tries: {last}')


def all_of(r, until):
    """The whole answer, or a timeout: while a company works, OpenRouter may send blanks to keep the line open, so waiting for silence is not enough"""
    b = bytearray()
    try:
        for x in r.iter_content(65536):
            b += x
            if time.time() > until: raise requests.Timeout('no whole answer in time')
    except BaseException: r.close(); raise
    return bytes(b)


def tools(schema, listen=False):
    f = lambda n, d, p, r: {'type': 'function', 'function': {'name': n, 'description': d, 'parameters': {'type': 'object', 'properties': p, 'required': r, 'additionalProperties': False}}}
    L = [f('bash', 'Run a shell command in /work and get its output. Every command starts in /work; files stay, variables and "cd" do not. Output over 30,000 characters is cut in the middle.', {'command': {'type': 'string'}, 'seconds': {'type': 'integer', 'description': 'Time allowed; 120 if left out, at most 600'}}, ['command']),
         f('view_image', 'Look at a picture file, or at one page of a PDF. This is the only way to see what something looks like.', {'path': {'type': 'string', 'description': 'For example /work/views/report.docx.p1.png'}, 'page': {'type': 'integer', 'description': 'For a PDF: which page, starting at 1'}}, ['path'])]
    if listen: L.append(f('listen', 'Hear part of a sound or video file.', {'path': {'type': 'string'}, 'start': {'type': 'number', 'description': 'Second to start at'}, 'seconds': {'type': 'number', 'description': 'How long; at most 120'}}, ['path', 'start', 'seconds']))
    return L + [{'type': 'function', 'function': {'name': 'submit', 'description': 'Hand in your result. Call this once, at the end, when you have done everything you were asked to do.', 'parameters': schema}}]


def how(listen=False):
    return f"""

You work alone in the folder /work, on a machine with no internet. Open the files with your tools: "bash" runs shell commands (Python 3 with openpyxl, python-docx, python-pptx, pandas, PyMuPDF and Pillow, and LibreOffice, pandoc, ffmpeg and other programs are there), and "view_image" shows you a picture or a page of a PDF.{' "listen" lets you hear a sound file.' if listen else ''} You can make several calls at once. The folder is your own copy, so you may write files in it. When you have finished, hand in your result with "submit". Only what you put in "submit" is read."""


def whole(x):
    """72.0 -> 72, so that votes look the same whoever wrote them"""
    return {k: whole(v) for k, v in x.items()} if isinstance(x, dict) else [whole(v) for v in x] if isinstance(x, list) else int(x) if isinstance(x, float) and x.is_integer() else x


def run(router, judge, system, prompt, schema, box, tag, fits=None, log=None):
    """One step by one judge: -> (result, facts about how it was made). judge = dict(id, price, effort, ...)."""
    listen = bool(judge.get('listen')); T = tools(schema, listen); M = [{'role': 'system', 'content': system.strip() + how(listen)}, {'role': 'user', 'content': prompt}]; sid = uuid.uuid4().hex; t0 = time.time(); maxout = judge.get('max_tokens', MAX_OUT)
    F = dict(model=judge['id'], effort=judge.get('effort', 'high'), turns=0, calls=0, images=0, sounds=0, cost=0.0, p=0, c=0, w=0, o=0, r=0, peak=0, by=[], tier=[], served=[], gens=[]); L = []; idle = bad = 0; size = len(json.dumps(M)) / 3 + 1500; warned = unread = False; end = None; what = 'nothing was handed in'
    try:
        for n in range(judge.get('max_turns', MAX_TURNS) + 4):
            if judge.get('most_bytes'): lighter(M, judge['most_bytes'])
            body = dict(model=judge['id'], messages=M, tools=T, max_tokens=maxout, session_id=sid, reasoning=dict(effort=F['effort']), provider=judge.get('provider') or {})
            if judge.get('tier'): body['service_tier'] = judge['tier']
            if judge.get('mark_cache'): body['messages'] = marked(M)
            j, cost, rec = router.chat(body, judge['price'], size, tag); m = j['choices'][0]['message']; fin = j['choices'][0].get('finish_reason'); F['turns'] += 1; F['cost'] += cost
            for k in 'pcwor': F[k] += rec.get(k) or 0
            for k, v in (('by', rec.get('by')), ('tier', rec.get('tier')), ('served', rec.get('served'))):
                if v and v not in F[k]: F[k].append(v)
            if n == 0 and rec.get('gen'): F['gens'].append(rec['gen'])
            F['peak'] = max(F['peak'], rec.get('p') or 0); size = (rec.get('p') or size) + (rec.get('o') or 500)
            back = {'role': 'assistant', 'content': m.get('content') or ''}; calls = m.get('tool_calls') or []
            if calls: back['tool_calls'] = calls
            if m.get('reasoning_details'): back['reasoning_details'] = m['reasoning_details']
            elif m.get('reasoning'): back['reasoning'] = m['reasoning']
            M.append(back); e = dict(turn=F['turns'], say=(m.get('content') or '')[:4000], think=(m.get('reasoning') or '')[:4000], calls=[], p=rec.get('p'), c=rec.get('c'), o=rec.get('o'), cost=round(cost, 5)); L.append(e); extra = []; seen = 0; done = None; notes = []
            if n >= judge.get('max_turns', MAX_TURNS): end = 'You have used all your turns.'
            elif F['peak'] > LONG: end = 'The conversation is now as long as it may get.'
            for c in calls:
                name = (c.get('function') or {}).get('name'); F['calls'] += 1
                try: a = json.loads(c['function'].get('arguments') or '{}'); a = a if isinstance(a, dict) else {}
                except (ValueError, KeyError, TypeError): a = None
                if a is None: out = 'The arguments were not valid JSON. Call the tool again.'; bad += 1
                elif name == 'submit':
                    err = [f"{'/'.join(map(str, x.absolute_path)) or 'result'}: {x.message[:200]}" for x in jsonschema.Draft202012Validator(schema).iter_errors(a)][:6]; res = whole(a)
                    if not err and fits: err = [fits(res)] if fits(res) else []
                    if err: out = 'Not accepted. Put this right and call submit again: ' + '; '.join(err); bad += 1; what = out
                    elif not (unread or end) and any((q.get('function') or {}).get('name') != 'submit' for q in calls): unread = True; what = out = 'Not accepted yet: you called other tools in the same message, so you had not seen their results. Read them now, then call submit again.'
                    else: out = 'Received.'; done = res
                elif end: out = f'Not run. {end} Call submit now with what you have found.'
                elif name == 'bash': out = box.sh(str(a.get('command') or ''), max(1, min(600, int(a.get('seconds') or 120) if str(a.get('seconds') or 120).lstrip('-').isdigit() else 120)))
                elif name == 'view_image':
                    try: im = box.show(str(a.get('path') or ''), a.get('page')); extra.append(({'type': 'image_url', 'image_url': {'url': f"data:{im['mime']};base64,{im['data']}"}}, str(a.get('path')) + (f" ({im['note']})" if im.get('note') else ''))); F['images'] += 1; out = f"The picture ({im['size'][0]} x {im['size'][1]} pixels" + (f", reduced from {im['full'][0]} x {im['full'][1]}" if im['full'] != im['size'] and not im.get('note') else '') + ') is in the next message.'; size += IMG
                    except ValueError as x: out = str(x)
                elif name == 'listen' and listen:
                    try: n_ = max(1, min(120, float(a.get('seconds') or 60))); q = box.show(str(a.get('path') or ''), sound=[max(0, float(a.get('start') or 0)), n_]); extra.append(({'type': 'input_audio', 'input_audio': {'data': q['data'], 'format': q['format']}}, f"{a.get('path')}, {q['secs']:.0f} seconds from {float(a.get('start') or 0):.0f}")); F['sounds'] += 1; out = 'The sound is in the next message.'; size += SND * n_
                    except (ValueError, TypeError) as x: out = str(x)
                else: out = f'There is no tool called {name}.'; bad += 1
                M.append({'role': 'tool', 'tool_call_id': c.get('id') or '', 'content': out if not (judge.get('pictures') == 'tool' and len(extra) > seen) else [{'type': 'text', 'text': extra[-1][1]}, extra.pop()[0]]}); seen = len(extra); size += len(out) / 3; e['calls'].append(dict(name=name, args=a if name != 'submit' or done is None else '(result)', out=out[:3000]))
            if done is not None: what = None; F.update(secs=round(time.time() - t0)); return done, F
            if bad > 8: what = 'too many wrong calls; last: ' + what; break
            if not calls:
                idle += 1
                if idle > 4: what = 'stopped without handing in a result'; break
                if fin == 'length': maxout = min(int(maxout * 1.6), 60_000); notes.append('Your last message was cut off because it was too long.')
                notes += [end, 'Call submit now with what you have found.'] if end else ['Nothing has been handed in yet. Go on with the work, and call submit when you have finished.']
            elif not end and not warned and (n >= judge.get('max_turns', MAX_TURNS) - 10 or F['peak'] > LONG * .85): warned = True; notes.append('You have a few turns left. Finish what matters most and then call submit.')
            if extra or notes: M.append({'role': 'user', 'content': [p for part, label in extra for p in ({'type': 'text', 'text': label + ':'}, part)] + ([{'type': 'text', 'text': ' '.join(notes)}] if notes else [])})
            if F['peak'] > TOO_LONG: what = 'the conversation became too long'; break
            if end and n >= judge.get('max_turns', MAX_TURNS) + 3: break
        raise Failed(what)
    finally:
        F.update(secs=round(time.time() - t0), cost=round(F['cost'], 5))
        if log:
            p = pathlib.Path(log); p.parent.mkdir(parents=True, exist_ok=True)
            with gzip.open(p, 'wt') as f: json.dump(dict(tag=tag, facts=F, failed=what, system=M[0]['content'], prompt=prompt, turns=L), f, ensure_ascii=False)


def lighter(M, most):
    """Some makers refuse a request that is too large (Google: 20 million bytes). Then the oldest pictures are packed again as smaller JPEG files, with the same number of pixels, until the request is well below that. It happens only where a judge has looked at very many pages"""
    n = len(json.dumps(M)); k = 0
    if n <= most: return 0
    import base64, io; from PIL import Image
    for q in (75, 50):
        for m in M:
            for p in m['content'] if isinstance(m.get('content'), list) else []:
                u = p['image_url']['url'] if p.get('type') == 'image_url' else ''
                if not u.startswith('data:image/'): continue
                b = io.BytesIO(); Image.open(io.BytesIO(base64.b64decode(u.split(',', 1)[1]))).convert('RGB').save(b, 'JPEG', quality=q); v = 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
                if len(v) < .9 * len(u): p['image_url']['url'] = v; n -= len(u) - len(v); k += 1
                if n <= .75 * most: return k
    return k


def marked(M):
    """A copy of the messages with cache marks on the first user message and the last two messages, for makers that only cache what is marked."""
    out = [dict(m) for m in M]; idx = {1, len(M) - 1, max(1, len(M) - 3)}
    for i in idx:
        c = out[i].get('content')
        if isinstance(c, str) and c: out[i]['content'] = [{'type': 'text', 'text': c, 'cache_control': {'type': 'ephemeral'}}]
        elif isinstance(c, list) and c: out[i]['content'] = [*c[:-1], dict(c[-1], cache_control={'type': 'ephemeral'})]
    return out
