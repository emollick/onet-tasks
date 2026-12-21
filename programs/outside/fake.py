"""A stand-in for OpenRouter on this machine, for tests that spend nothing. Behind it sits claude-opus-5-6 (through the claude program), whatever model is asked for.
usage: fake.py [--port 8799]      then run the judges with OPENROUTER_BASE=http://127.0.0.1:8799/api/v1"""
import argparse, json, os, pathlib, re, subprocess, sys, threading, time, uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
HERE = pathlib.Path(__file__).resolve().parent
CALL = re.compile(r'<call name="([a-z_]+)">\s*(.*?)\s*</call>', re.S)
PRICES = {}


def first(txt):
    """-> (the message up to the end of its first group of calls, whether something came after it). A real model stops there, because the results only come in the next message; through this text format it can go on and make them up."""
    L = list(CALL.finditer(txt))
    if not L: return txt, False
    end = L[0].end()
    for m in L[1:]:
        if txt[end:m.start()].strip(): break
        end = m.end()
    return txt[:end], bool(txt[end:].strip())


class Talk:
    """One conversation = one claude process that keeps its own memory, as a real model behind OpenRouter would see the whole history each time."""
    def __init__(s, system, tools, model='claude-opus-5-6', effort='high'):
        sys_ = system + '\n\n# How to use your tools\nTo call tools, end your message with one or more blocks of this form, and write nothing after them. Their results come in the next message.\n<call name="bash">\n{"command": "ls"}\n</call>\nBetween the tags is one JSON object with the arguments. These are the tools:\n' + '\n'.join(f"- {t['function']['name']}: {t['function']['description']}\n  arguments: {json.dumps(t['function']['parameters'])}" for t in tools)
        env = {k: v for k, v in os.environ.items() if k not in ('CLAUDE_CODE_USER_EMAIL', 'CLAUDE_EFFORT')}; s.lock = threading.Lock(); s.seen = 0; s.t = time.time(); s.names = {}
        s.p = subprocess.Popen(['claude', '-p', '--model', model, '--safe-mode', '--strict-mcp-config', '--no-session-persistence', '--input-format', 'stream-json', '--output-format', 'stream-json', '--verbose', '--tools', '', '--effort', effort, '--system-prompt', sys_], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, env=env, text=True, bufsize=1, cwd='/tmp', start_new_session=True)

    def ask(s, msgs):
        c = []; fresh = s.seen == 0
        for m in msgs[s.seen:]:
            if m['role'] == 'system': continue
            if m['role'] == 'assistant':
                if fresh: c.append({'type': 'text', 'text': '[your message]\n' + '\n'.join([*([m['content']] if m.get('content') else []), *(f'<call name="{k["function"]["name"]}">\n{k["function"]["arguments"]}\n</call>' for k in m.get('tool_calls') or [])])})
                for k in m.get('tool_calls') or []: s.names[k['id']] = k['function']['name']
                continue
            parts = m['content'] if isinstance(m['content'], list) else [{'type': 'text', 'text': m['content']}]
            if m['role'] == 'tool': c.append({'type': 'text', 'text': f"[result of {s.names.get(m['tool_call_id'], 'the call')}]"})
            for q in parts:
                if q['type'] == 'text': c.append({'type': 'text', 'text': q['text'] or '(empty)'})
                elif q['type'] == 'image_url':
                    h, d = q['image_url']['url'].split(',', 1); c.append({'type': 'image', 'source': {'type': 'base64', 'media_type': h[5:].split(';')[0], 'data': d}})
        s.p.stdin.write(json.dumps({'type': 'user', 'message': {'role': 'user', 'content': c}}) + '\n'); s.p.stdin.flush(); s.seen = len(msgs) + 1; s.t = time.time()
        said = []
        for l in s.p.stdout:
            try: d = json.loads(l)
            except ValueError: continue
            if d.get('type') == 'assistant': said += [b['text'] for b in d['message']['content'] if b.get('type') == 'text']
            if d.get('type') == 'result': return dict(d, said='\n'.join(said))
        return {'is_error': True, 'result': 'the process ended'}

    def close(s):
        try: s.p.kill(); s.p.wait(5)
        except Exception: pass


def tidy(a):
    try: return json.dumps(json.loads(a, strict=False))
    except ValueError: return a


TALKS = {}; GUARD = threading.Lock(); LOG = []


def brain(body):
    """claude-opus-5-6's answer in OpenRouter's format"""
    sid = body.get('session_id') or 'none'
    with GUARD:
        for k in [k for k, v in TALKS.items() if time.time() - v.t > 1800]: TALKS.pop(k).close()
        t = TALKS.get(sid)
        if not t: t = TALKS[sid] = Talk(body['messages'][0]['content'], body['tools'], effort=(body.get('reasoning') or {}).get('effort', 'high'))
    with t.lock: r = t.ask(body['messages'])
    txt, more = first(str(r.get('said') or r.get('result') or ''))
    if r.get('is_error') or not txt:
        print(time.strftime('%T'), 'no answer:', json.dumps({k: r.get(k) for k in ('subtype', 'is_error', 'result', 'said', 'stop_reason', 'num_turns', 'errors', 'api_error_status')})[:600], (r.get('usage') or {}).get('output_tokens_details'), flush=True)
        with GUARD: TALKS.pop(sid, None)
        t.close(); return 429 if 'limit' in txt.lower() else 502, {'error': {'code': 429 if 'limit' in txt.lower() else 502, 'message': txt[:200]}}
    u = r['usage']; q = u.get('iterations') or [u]; i, w, c, o = (sum(x.get(k) or 0 for x in q) for k in ('input_tokens', 'cache_creation_input_tokens', 'cache_read_input_tokens', 'output_tokens')); P = PRICES.get(body['model'])
    calls = [{'id': 'call_' + uuid.uuid4().hex[:12], 'type': 'function', 'function': {'name': n, 'arguments': tidy(a)}} for n, a in CALL.findall(txt)]
    for x in calls: t.names[x['id']] = x['function']['name']
    if more:      # it went on after its calls: forget that part. The next request starts a new process that gets the conversation as it really was
        with GUARD: TALKS.pop(sid, None)
        t.close(); print(time.strftime('%T'), 'cut after the first calls', flush=True)
    elif any(x['function']['name'] == 'submit' for x in calls): t.t = time.time() - 1500  # nearly done: close it soon unless it is asked again
    return 200, {'id': 'gen-' + uuid.uuid4().hex[:16], 'model': body['model'], 'provider': 'stand-in (claude-opus-5-6)', 'service_tier': body.get('service_tier'), 'choices': [{'finish_reason': 'tool_calls' if calls else 'stop', 'message': {'role': 'assistant', 'content': CALL.sub('', txt).strip(), **({'tool_calls': calls} if calls else {})}}],
                 'usage': {'prompt_tokens': i + w + c, 'completion_tokens': o, 'total_tokens': i + w + c + o, **({'cost': round(i * P[0] + w * P[3] + c * P[2] + o * P[1], 8)} if body['model'] in PRICES else {}), 'prompt_tokens_details': {'cached_tokens': c, 'cache_write_tokens': w}, 'completion_tokens_details': {'reasoning_tokens': (u.get('output_tokens_details') or {}).get('thinking_tokens') or 0}}}


def serve(handler=brain, port=8799, key=None, models=None):
    """handler(body) -> (status, answer[, headers]). Returns the running server."""
    class H(BaseHTTPRequestHandler):
        protocol_version = 'HTTP/1.1'
        def log_message(s, *a): pass
        def out(s, code, j, head={}):
            b = json.dumps(j).encode(); s.send_response(code); s.send_header('Content-Type', 'application/json'); s.send_header('Content-Length', str(len(b)))
            for k, v in head.items(): s.send_header(k, v)
            s.end_headers(); s.wfile.write(b)
        def do_GET(s):
            if s.path.endswith('/key'): s.out(*(key() if callable(key) else (200, {'data': {'limit': 25, 'limit_remaining': 25, 'limit_reset': None, 'usage': 0, 'label': 'sk-or-v1-abc...123', 'creator_user_id': 'user_secret'}})))
            elif '/models' in s.path and models: s.out(200, models(s.path))
            else: s.out(404, {'error': {'code': 404, 'message': 'not here'}})
        def do_POST(s):
            b = json.loads(s.rfile.read(int(s.headers['Content-Length']))); LOG.append((dict(s.headers), b))
            if len(LOG) > 400: del LOG[:200]
            try: r = handler(b)
            except Exception as x: r = (500, {'error': {'code': 500, 'message': repr(x)[:200]}})
            if r is None: s.close_connection = True; s.connection.close(); return
            if r[0] == 'blanks':      # as OpenRouter does while a company works: the line is kept open with blanks, and the answer comes late or never
                s.send_response(200); s.send_header('Content-Type', 'application/json'); s.send_header('Transfer-Encoding', 'chunked'); s.end_headers()
                try:
                    for _ in range(r[1]): s.wfile.write(b'1\r\n \r\n'); s.wfile.flush(); time.sleep(.05)
                    b = json.dumps(r[2]).encode() if len(r) > 2 else b''; s.wfile.write((b'%x\r\n%s\r\n' % (len(b), b) if b else b'') + b'0\r\n\r\n')
                except OSError: pass
                s.close_connection = True; return
            s.out(*r)
    srv = ThreadingHTTPServer(('127.0.0.1', port), H); srv.daemon_threads = True; threading.Thread(target=srv.serve_forever, daemon=True).start(); return srv


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--port', type=int, default=8799); A = ap.parse_args(); serve(port=A.port); print('ready on', A.port, flush=True)
    while True: time.sleep(3600)
