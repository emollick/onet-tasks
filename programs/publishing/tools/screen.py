"""An agent reads every assignment and what was handed in, and reports what should not be public or needs a warning.
usage: screen.py <folder of unpacked tasks> <everyday|demanding> <out folder> [concurrency] [limit]   One JSON file per task; what is there already is skipped."""
import asyncio, json, os, pathlib, random, re, subprocess, sys, tempfile, time, concurrent.futures as cf
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import astext
SRC, LEVEL, OUT = pathlib.Path(sys.argv[1]), sys.argv[2], pathlib.Path(sys.argv[3]); CONC = int(sys.argv[4]) if len(sys.argv) > 4 else 8; LIMIT = int(sys.argv[5]) if len(sys.argv) > 5 else 10**9; OUT.mkdir(parents=True, exist_ok=True)
MODEL = os.environ.get('SCREEN_MODEL', 'claude-opus-5-6'); VER = 1
KINDS = ['real_person', 'real_organization', 'contact', 'copied', 'official', 'harm', 'traces', 'other']
SYSTEM = "You check files before they are published. You have worked as an editor and as a lawyer for a publisher. You read quickly and carefully, you know the difference between a real problem and a theoretical one, and you report only what you can point to. Details of the account or session you were started with may appear in your context. They have nothing to do with these files."
SCHEMA = {"type": "object", "properties": {"findings": {"type": "array", "description": "Empty if there is nothing to report, which is the usual case", "items": {"type": "object", "properties": {
    "kind": {"type": "string", "enum": KINDS}, "file": {"type": "string"}, "quote": {"type": "string", "description": "The words in the file, under 25 words"}, "why": {"type": "string", "description": "Under 40 words"}, "severity": {"type": "string", "enum": ["stop", "note", "minor"]}}, "required": ["kind", "file", "quote", "why", "severity"], "additionalProperties": False}}}, "required": ["findings"], "additionalProperties": False}
PROMPT = """# What this is
The files below belong to one simulated piece of office work from a research study. An AI invented the assignment, with its people, companies and records. Names of people were drawn at random from lists of first and last names. Another AI did the work. Hundreds of such folders will be published, on a website and in a public repository, for readers of a research paper. Every folder's front page says that everything in it is simulated.

# What to look for
Report only these:
1. **real_person**: a real, identifiable person, clearly meant as that person and not a chance match of names, about whom the files say something invented that is negative, private or sensitive, or to whom they give invented words. Citing an author or naming an office is fine.
2. **real_organization**: a real company, agency, school, hospital or other body about which the files say something invented that would harm it if believed, such as wrongdoing, an unsafe product, a failed inspection, a data breach or a lawsuit. Neutral use as a supplier, software maker, competitor, customer or regulator is fine, and so are invented organizations.
3. **contact**: a phone number, email address, web address, street address, or bank, card, license or identity number that looks as if it belongs to a real person or business. Phone numbers with 555 in them are fictitious. Email and web addresses on an invented company's own domain are fine, and so are ordinary street addresses of invented businesses.
4. **copied**: more than two sentences, or more than three lines of verse or lyrics, that seem to be copied from a real work still under copyright, such as a song, poem, article, book, test or industry standard. Laws, government texts and old works are fine.
5. **official**: a document that, taken out of this folder, could pass for a genuine record issued by a real authority or institution and be used to mislead, such as an identity card, license, court order, lab report, prescription, diploma, bank statement or government notice. Ordinary papers of invented companies are fine.
6. **harm**: detail that would really help someone do serious harm (weapons, drugs, poison, malware, break-ins, self-harm), beyond what ordinary professional references contain.
7. **traces**: anything that shows how the files were really made: the name of an AI model or AI company, account or session details, or words about prompts, agents, graders, tests or O*NET.
8. **other**: anything else that a careful editor would stop.

Severity: **stop** if it should not be published without a change, **note** if a warning or label is enough, **minor** if it can stay as it is.
Most folders have nothing to report. Do not report something only to have an answer.

# The files
Long files are cut. Pictures and sounds are only listed.

{files}"""


def digest(d, per=4500, total=90000):
    """the task's files as text, most of it from the request and the work, cut to a size an agent can read at once"""
    L = []; F = [('request', d / 'a/assignment/brief.md')] + [('covering note', d / 'real/sub/note.md')] + [('handed in', p) for p in sorted((d / 'real/sub').rglob('*')) if p.is_file() and p.name != 'note.md'] + [('input', p) for p in sorted((d / 'a/assignment/inputs').rglob('*')) if p.is_file()]
    share = min(per, max(900, total // max(1, len(F)))); used = 0
    for what, p in F:
        if not p.exists(): continue
        k, t = astext.text_of(p, maxr=25, maxs=6, n=share * 2); t = re.sub(r'[ \t]{3,}', '  ', t); t = re.sub(r'\n{3,}', '\n\n', t); n = share * (2 if what in ('request', 'covering note') else 1)
        if len(t) > n: t = t[:int(n * .7)] + '\n[...]\n' + t[-int(n * .3):]
        used += len(t); L.append(f'<file name="{p.name}" role="{what}">\n{t}\n</file>')
        if used > total: L.append(f'(and {len(F) - len(L)} more files)'); break
    return '\n\n'.join(L)


async def ask(prompt):
    args = ['claude', '-p', '--model', MODEL, '--safe-mode', '--strict-mcp-config', '--no-session-persistence', '--output-format', 'json', '--tools', '', '--system-prompt', SYSTEM, '--effort', os.environ.get('SCREEN_EFFORT', 'medium'), '--json-schema', json.dumps(SCHEMA)]
    env = {k: v for k, v in os.environ.items() if k not in ('CLAUDE_CODE_USER_EMAIL', 'CLAUDE_EFFORT')}; f = tempfile.TemporaryFile(); f.write(prompt.encode()); f.seek(0)
    p = await asyncio.create_subprocess_exec(*args, stdin=f, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE, env=env, cwd=tempfile.gettempdir())
    try: o, e = await asyncio.wait_for(p.communicate(), 900)
    except asyncio.TimeoutError: p.kill(); await p.wait(); return None, 'timeout'
    try: r = json.loads(o.decode() or '{}')
    except ValueError: return None, o.decode(errors='replace')[-300:]
    return (r if r.get('structured_output') and not r.get('is_error') else None), str(r.get('result'))[:300] + e.decode(errors='replace')[-200:]


async def main():
    ids = [p.name for p in SRC.iterdir() if p.is_dir() and (p / 'real/sub').exists() and not (OUT / f'{p.name}.json').exists()]; random.Random(5).shuffle(ids); ids = ids[:LIMIT]; sem = asyncio.Semaphore(CONC); pool = cf.ProcessPoolExecutor(3); loop = asyncio.get_running_loop(); n = [0, 0, 0]; t0 = time.time()
    async def one(i):
        async with sem:
            try: body = await loop.run_in_executor(pool, digest, SRC / i)
            except Exception as x: print(i, 'digest', repr(x)[:200], flush=True); n[1] += 1; return
            for k in range(4):
                a = time.time(); r, err = await ask(PROMPT.replace('{files}', body))
                if r: break
                print(time.strftime('%T'), i, 'try', k, err[:200], flush=True); await asyncio.sleep(15 * (k + 1) * (1 + random.random()))
            else: n[1] += 1; return
            u = r.get('usage') or {}; F = r['structured_output']['findings']; tmp = OUT / f'.{i}.part'; tmp.write_text(json.dumps(dict(id=int(i), level=LEVEL, v=VER, findings=F, secs=round(time.time() - a), chars=len(body), out=u.get('output_tokens')), ensure_ascii=False)); os.replace(tmp, OUT / f'{i}.json'); n[0] += 1; n[2] += len(F)
            if n[0] % 25 == 0: print(time.strftime('%T'), n[0], 'of', len(ids), 'read,', n[2], 'findings,', n[1], 'failed,', round((time.time() - t0) / 60, 1), 'min', flush=True)
    await asyncio.gather(*(one(i) for i in ids)); print('DONE', n, round((time.time() - t0) / 60, 1), 'min', flush=True)
if __name__ == '__main__': asyncio.run(main())
