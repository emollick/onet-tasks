"""Does the message that came back with the files matter for the grading? (second pass over finished tasks, since 2026-12-11 13:00Z)
The workers are told that their last message is read as the covering note. The graders do not see it (since 02:15Z, because the professionals' work has none). So where a request wants something said in the reply, the graders called it missing although it was said there.
ask:  one reader sees requests only, no work and no grade, and says whether something is to be said in the message (yes), or may be said there (maybe), or not (no).
told: for the rest. One reader sees the message and the mistakes and jobs that the graders listed, and says whether one of them is that something was not said, although the message says it.
falls: what told found is looked at once more, strictly. Only a complaint that falls altogether counts, because the person who asked was told exactly what the graders missed.
Tasks with yes or maybe are graded again from the start with the message in the folder (regrade.py). That rule looks at requests only. Tasks where a complaint falls keep their grades, because nobody looks for the opposite, a mistake in a message; the task's page says beside the complaint that the message answers it.
usage: ONET_ROOT=/home/study/msg python3 message.py ask|told|falls <records.pkl> <out.jsonl> [ids ...]"""
import asyncio, json, pathlib, pickle, sys, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common
from prompts import PRIVATE
N = 8  # requests in one call

ASK_SYSTEM = "You read requests that people send to someone who does work for them, and say exactly what they ask for. You go by the words of each request and by nothing else. " + PRIVATE
ASK_SCHEMA = {"type": "object", "properties": {"requests": {"type": "array", "description": "One for each request, in the order given", "items": {"type": "object", "properties": {
    "n": {"type": "integer"}, "quote": {"type": "string", "description": "The words of the request that decide it, at most 25 words; empty for no"}, "message": {"type": "string", "enum": ["yes", "maybe", "no"]}}, "required": ["n", "quote", "message"], "additionalProperties": False}}}, "required": ["requests"], "additionalProperties": False}


def ask_prompt(L):
    body = '\n\n'.join(f'<request n="{k + 1}">\n{b.strip()}\n</request>' for k, b in enumerate(L))
    return f"""Each request below was answered with one or more files. With the files, the person who did the work could also send back a message: a reply, an email or a covering note. For each request, say whether it wants something said in that message.

- yes: it wants something told, answered, explained, listed or flagged in the reply, in an email or in a note that comes with the files, and not in the files themselves. For example "in your reply, tell me which ones need a signature", "email me a few lines on what changed", "let me know if anything is missing when you send it back".
- maybe: it wants something told or flagged to the person who asked and leaves open whether that goes into a file or into the message. For example "tell me which of the two you would pick" where no report or memo is asked for that would hold it, or "flag anything that looks off".
- no: everything it asks for belongs in the files. This also holds where "tell me" or "explain" is about what a report, memo, letter or sheet should say, and where the request only thanks, sets a date or says where to send the files.

{body}"""


TOLD_SYSTEM = "You compare a list of complaints about a piece of work with the message that came with it. You go by what the message says, word for word, and by nothing else. " + PRIVATE
TOLD_SCHEMA = {"type": "object", "properties": {"complaints": {"type": "array", "description": "One for each complaint, in the order given", "items": {"type": "object", "properties": {
    "n": {"type": "integer"}, "unsaid": {"type": "boolean", "description": "true if the complaint is, wholly or in part, that somebody was not told, warned, asked or given something in words, or that something is not mentioned, explained or flagged"},
    "quote": {"type": "string", "description": "If unsaid: the words of the message that do say it, at most 25 words; empty if the message does not say it"}, "said": {"type": "string", "enum": ["yes", "partly", "no"], "description": "Does the message say what the complaint says was not said? no where unsaid is false"}}, "required": ["n", "unsaid", "quote", "said"], "additionalProperties": False}}}, "required": ["complaints"], "additionalProperties": False}


def told_prompt(brief, note, L):
    return f"""Someone did the work that this request asks for and handed in files together with a message. People who saw only the files, and not the message, then listed what is wrong with the work and what still has to be done. Some of their complaints may be that something was not said, although the message says it.

<request>
{brief.strip()}
</request>

<message>
{note.strip()}
</message>

Complaints:
{chr(10).join(f'{k + 1}. {x}' for k, x in enumerate(L))}

For each complaint, say whether it is about something not being said, and if so whether the message says it."""


FALLS_SYSTEM = "You decide whether complaints about a piece of work still hold once the message that came with it has been read. You are strict in both directions. " + PRIVATE
FALLS_SCHEMA = {"type": "object", "properties": {"complaints": {"type": "array", "description": "One for each complaint, in the order given", "items": {"type": "object", "properties": {
    "n": {"type": "integer"}, "why": {"type": "string", "description": "Under 30 words"}, "now": {"type": "string", "enum": ["falls", "smaller", "stands"]}}, "required": ["n", "why", "now"], "additionalProperties": False}}}, "required": ["complaints"], "additionalProperties": False}


def falls_prompt(brief, note, L):
    return f"""Someone did the work that this request asks for and handed in files together with a message. The person who asked got both. People who saw only the files made the complaints below.

<request>
{brief.strip()}
</request>

<message>
{note.strip()}
</message>

Complaints:
{chr(10).join(f'{k + 1}. {x}' for k, x in enumerate(L))}

For each complaint, say what becomes of it once the message has been read:
- falls: the complaint was that the person who asked was not told, asked, warned or given something in words, or that a gap was not pointed out, and the message does exactly that. Nothing in the files has to change because of this complaint.
- smaller: the message takes care of a part of it, but something in the files is still wrong or missing, or somebody who gets only the files would still be misled.
- stands: the message does not change it."""


def complaints(r):
    """the confirmed mistakes, and what the judges say is still to do"""
    L = [m[0] if isinstance(m, list) else m['what'] for m in r['mistakes']]
    for v in r.get('time') or []: L += [x['what'] if isinstance(x, dict) else x[0] for x in v.get('todo') or []]
    return L


async def call(prompt, system, schema, fits, tag, gate, effort='medium'):
    for k in range(4):
        r = await common.run_agent(prompt, system=system, effort=effort, tools='', schema=schema, timeout=240, tag=tag, gate=gate, meta={'stage': tag.split(':')[0]}, retries=4)
        if r and r['ok'] and fits(r['structured']): return r['structured']
    return None


async def ask(R, out, gate):
    have = {json.loads(l)['id'] for l in open(out)} if pathlib.Path(out).exists() else set(); R = [r for r in R if r['id'] not in have]; f = open(out, 'a')
    async def one(L):
        x = await call(ask_prompt([r['brief'] for r in L]), ASK_SYSTEM, ASK_SCHEMA, lambda s: [y['n'] for y in s['requests']] == list(range(1, len(L) + 1)), f'ask:{L[0]["id"]}', gate)
        for r, y in zip(L, x['requests'] if x else []): f.write(json.dumps(dict(id=r['id'], message=y['message'], quote=y['quote']), ensure_ascii=False) + '\n'); f.flush()
    await asyncio.gather(*(one(R[k:k + N]) for k in range(0, len(R), N)))


async def told(R, out, gate):
    have = {json.loads(l)['id'] for l in open(out)} if pathlib.Path(out).exists() else set(); R = [r for r in R if r['id'] not in have and complaints(r) and r.get('note')]; f = open(out, 'a')
    async def one(r):
        L = complaints(r); x = await call(told_prompt(r['brief'], r['note'], L), TOLD_SYSTEM, TOLD_SCHEMA, lambda s: [y['n'] for y in s['complaints']] == list(range(1, len(L) + 1)), f'told:{r["id"]}', gate)
        if x: f.write(json.dumps(dict(id=r['id'], told=[dict(what=w, **{k: y[k] for k in ('unsaid', 'said', 'quote')}) for w, y in zip(L, x['complaints']) if y['unsaid']]), ensure_ascii=False) + '\n'); f.flush()
    await asyncio.gather(*(one(r) for r in R))


async def falls(R, out, gate):
    """the second, stricter look at what told found: does the complaint fall altogether?"""
    T = {x['id']: [c for c in x['told'] if c['said'] != 'no'] for x in map(json.loads, open(out.replace('falls', 'told')))}
    have = {json.loads(l)['id'] for l in open(out)} if pathlib.Path(out).exists() else set(); R = [r for r in R if T.get(r['id']) and r['id'] not in have]; f = open(out, 'a')
    async def one(r):
        L = [c['what'] for c in T[r['id']]]; big = {m[0] for m in r['mistakes'] if m[1]}; small = {m[0] for m in r['mistakes'] if not m[1]}
        x = await call(falls_prompt(r['brief'], r['note'], L), FALLS_SYSTEM, FALLS_SCHEMA, lambda s: [y['n'] for y in s['complaints']] == list(range(1, len(L) + 1)), f'falls:{r["id"]}', gate, 'high')
        if x: f.write(json.dumps(dict(id=r['id'], falls=[dict(what=w, kind='matters' if w in big else 'slip' if w in small else 'to do', now=y['now'], why=y['why']) for w, y in zip(L, x['complaints'])]), ensure_ascii=False) + '\n'); f.flush()
    await asyncio.gather(*(one(r) for r in R))


if __name__ == '__main__':
    R = [json.loads(r['./rec.json']) for r in pickle.load(open(sys.argv[2], 'rb'))]; ids = set(map(int, sys.argv[4:]))
    if ids: R = [r for r in R if r['id'] in ids]
    t = time.time(); asyncio.run({'ask': ask, 'told': told, 'falls': falls}[sys.argv[1]](R, sys.argv[3], common.Gate(30))); print(sys.argv[1], len(R), 'tasks,', round(time.time() - t), 's')
