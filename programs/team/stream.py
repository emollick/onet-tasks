"""The run's own way to ask an agent (run/common.py, run_agent), with one change. For the agent that revises the work, and for nobody else.

Why: if an agent has left a command running in the background and ends its turn, claude -p gives it a notice when that command ends. The agent answers the notice ("That was a leftover check, nothing has changed"), and --output-format json returns only this last answer. The message to the client is lost, and the graders count that against the work. It happened in 3 of about 770 revisions of the test (found by the map's thread on 2026-12-12).
The change: --output-format stream-json. There every turn ends with a line of type "result" of its own. All other lines are dropped. The message is the last text, unless it is shorter than half of the longest one before it: then that one is taken.
Costs are those of the last line, because they add up from turn to turn. Tokens and turns are counted anew in every line, so they are added here.
The record says what happened where there was more than one line: "ends" is the number of turns, "ends_words" how long each text was, "took" which one was taken if it was not the last.
Prompt, model, limits, the box and the way to try again are the same as in common.py."""
import asyncio, json, os, random, re, shutil, signal, tempfile, time
import common as C
OTHER = re.compile(rb'\s*\{\s*"type"\s*:\s*"(?!result")'); RESULT = re.compile(rb'"type"\s*:\s*"result"')


async def results(stream):
    """the lines of type result, and the end of what was said. A line that begins with another type is dropped while it is read, because it can be very long.
    The type need not stand first: in version 2.1.346 the result line begins with the costs. Such a line is read to its end and then looked at"""
    R = []; buf = bytearray(); skip = False; tail = b''
    while chunk := await stream.read(1 << 18):
        tail = (tail + chunk)[-2000:]; at = 0
        while at < len(chunk):
            end = chunk.find(b'\n', at); stop = len(chunk) if end < 0 else end
            if not skip:
                buf += chunk[at:stop]
                if len(buf) >= 60 and OTHER.match(buf): buf.clear(); skip = True
            if end >= 0: add(R, buf); buf.clear(); skip = False
            at = stop + 1
    add(R, buf); return R, tail


def add(R, line):
    if RESULT.search(line):
        try: x = json.loads(line)
        except ValueError: return
        if isinstance(x, dict) and x.get('type') == 'result': R.append(x)


def message(R):
    """(which of the turns, its text): the last one, unless it is shorter than half of the longest before it"""
    T = [str(x.get('result') or '') for x in R]; k = len(T) - 1
    if k > 0:
        m = max(range(k), key=lambda j: len(T[j]))
        if len(T[k]) < .5 * len(T[m]): k = m
    return k, T[k]


async def run_agent(prompt, *, system, model='claude-opus-5-6', effort=None, tools='', cwd=None, timeout=900, box=None, tag='', meta=None, gate=None, retries=4, max_turns=None, add_args=(), net=True):
    """as common.run_agent, but for answers in words only (no schema). Returns dict(ok, result, usage, secs, error, raw, rec)"""
    args = ['claude', '-p', '--model', model, '--safe-mode', '--strict-mcp-config', '--no-session-persistence', '--settings', C.ONE_MODEL, '--output-format', 'stream-json', '--verbose', '--tools', tools, '--system-prompt', system]
    if tools: args += ['--permission-mode', 'bypassPermissions'] if os.geteuid() != 0 else ['--allowedTools', tools, '--permission-mode', 'dontAsk']
    if effort: args += ['--effort', effort]
    if max_turns: args += ['--max-turns', str(max_turns)]
    args += list(add_args); last = None; attempt = -1
    while attempt < retries:
        attempt += 1; t0 = time.time(); R = []; tail = err = b''; rc = None; asked = []; inst = []; srv = None; env = C.child_env()
        async with (gate or C._nogate):
            home = C.own_home() if box else None
            now = C.boxed(await asyncio.to_thread(box) if callable(box) else box, home, args) if box else args
            if not net:
                try: srv = await asyncio.start_server(lambda r, w, a=asked: C._refuse(r, w, a), '127.0.0.1', 0); port = srv.sockets[0].getsockname()[1]
                except OSError: port = 9
                env = C.child_env(C.offline(port))
                for k in ('CCR_AGENT_PROXY_ENABLED', 'CCR_UPSTREAM_PROXY_ENABLED'): env.pop(k, None)
            t1 = time.time(); fin = tempfile.TemporaryFile(); fin.write(prompt.encode()); fin.seek(0)
            p = await asyncio.create_subprocess_exec(*now, stdin=fin, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE, cwd=str(cwd or C.ROOT), env=env, start_new_session=True, limit=2**20)
            fin.close()
            async def said():
                (a, b), e = await asyncio.gather(results(p.stdout), p.stderr.read()); await p.wait(); return a, b, e
            try: R, tail, err = await asyncio.wait_for(said(), timeout=timeout); rc = p.returncode
            except asyncio.TimeoutError:
                try: os.killpg(p.pid, signal.SIGKILL)
                except ProcessLookupError: pass
                await p.wait(); rc = 'timeout'
            finally:
                if srv: srv.close()
                if home: inst = await asyncio.to_thread(C.installed, home); await asyncio.to_thread(shutil.rmtree, home, True)
        secs = time.time() - t1; d = R[-1] if R else {} if rc != 0 else {'is_error': True, 'result': 'no line of type result in the answer'}; text = d.get('result'); took = None
        if len(R) > 1 and not d.get('is_error'): took, text = message(R)
        U = [x.get('usage') or {} for x in R]; add_ = lambda L: sum(x or 0 for x in L) if L else None; u = {k: add_([x.get(k) for x in U]) for k in ('input_tokens', 'cache_creation_input_tokens', 'cache_read_input_tokens', 'output_tokens')}
        bad = rc != 0 or bool(d.get('is_error')); txt = str(d.get('result') or '') + ' ' + err.decode(errors='replace')[-800:]
        rec = dict(t=round(time.time(), 1), tag=tag, model=model, effort=effort, try_=attempt, ok=not bad, rc=rc, secs=round(secs, 1), wait=round(t1 - t0, 1), turns=add_([x.get('num_turns') for x in R]), inp=u['input_tokens'], cw=u['cache_creation_input_tokens'], cr=u['cache_read_input_tokens'], out=u['output_tokens'], cost=d.get('total_cost_usd'), api_ms=d.get('duration_api_ms'), rss=d.get('process_peak_rss_mib'), cpu=add_([x.get('process_cpu_ms_turn') for x in R]), models=sorted({m for x in R for m in x.get('modelUsage') or {}}), status=d.get('api_error_status'), sub=d.get('subtype'), **(meta or {}))
        if len(R) > 1: rec.update(ends=len(R), ends_words=[len(str(x.get('result') or '').split()) for x in R])
        if took is not None and took != len(R) - 1: rec['took'] = took + 1
        if bad: rec['err'] = txt[:500]
        if not R and rc != 'timeout': rec['tail'] = tail.decode(errors='replace')[-300:]
        if asked: rec['asked'] = sorted(set(asked))[:20]
        if inst: rec['installed'] = inst
        with open(C.LEDGER, 'a') as f: f.write(json.dumps(rec) + '\n')
        last = dict(ok=not bad, result=text, structured=None, usage=u, secs=secs, error=txt[:800] if bad else None, raw=d, rec=rec)
        if not bad:
            if gate: await gate.ok()
            return last
        low = txt.lower()   # from here on word for word as in common.py, where the reasons stand
        if C.flagged(d, rc, low): return last
        if 'usage limit' in low and not re.search(r'(spend|weekly|monthly) limit', low) and rc != 'timeout':
            attempt -= 1
            if gate: await gate.limited(45)
            await asyncio.sleep(20 + 40 * random.random())
        elif re.search(r'(spend|weekly|usage|monthly) limit', low) and rc != 'timeout':
            attempt -= 1
            if gate and hasattr(gate, 'blocked'): await gate.blocked(); await asyncio.sleep(1)
            else: await asyncio.sleep(600)
        elif rc != 'timeout' and (d.get('api_error_status') in (429, 529, 503, 500) or 'rate limit' in low or 'overloaded' in low or 'too many requests' in low or re.search(r'\b(429|529)\b', low)):
            if gate: await gate.limited(15 + 10 * attempt)
            await asyncio.sleep(5 * (2 ** attempt) * (0.6 + random.random() * 0.8))
        else: await asyncio.sleep(2 + 3 * attempt)
    return last
