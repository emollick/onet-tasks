"""Put the programs that ran the study into the repository, with what must not be published taken out.
usage: programs.py <area> <repository>      areas: team, outside, run, map, publishing
Every file of an area, and every substitution, stands in this file, so that the copy can be repeated and checked.
What is changed: the name that the model had while the study ran becomes its public name (names.py), our own folders become
/mnt/shared, /home/study and /tmp/scratch (under /mnt and /home as before, because the box in which an agent works hides those two),
the author of the study's name and account become placeholders, and a few remarks between ourselves go out (these stand in private_fixes.json, which is
not published). Each area's CHANGES.md lists what was changed in which file, with counts. Nothing is copied if a key, a session link,
an address, one of our folders or the model's earlier name is left."""
import collections, json, pathlib, re, shutil, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import names as N

S = pathlib.Path('/mnt/shared'); PRIVATE = pathlib.Path(__file__).resolve().parent.parent / 'private_fixes.json'
FOLDERS = [(re.compile(r'/tmp/claude-\d+/[^\s\'"]*?scratchpad'), '/tmp/scratch'), (re.compile('/mnt/shared'), '/mnt/shared'), (re.compile(r'/home/study\b'), '/home/study')]
SECRET = [re.compile(N.SECRET.encode(), re.I), re.compile((r'\b' + N.SECRET.split('-')[0] + r'\b').encode(), re.I), re.compile((r'\b' + N.SECRET.split('-')[1] + r'\b').encode(), re.I)]
STOP = re.compile('|'.join([N.SECRET.split('-')[0], r'(?:\\b|\b)' + N.SECRET.split('-')[1] + r'\b', r'\[Mm\]' + N.SECRET.split('-')[0][1:], r'\[Mm\]ollick', r'\bethan\b', 'the-account', 'the-owners-own-site', 'the site of the owner', r'/mnt/(?!shared\b)', r'/home/study', r'/tmp/claude',
                            r'session_0', r'\bcse_0', r'chan_0', r'\bcmsg_', r'claude\.ai/', r'\bsk-[a-zA-Z0-9]{6}', r'Bearer [A-Za-z0-9]{12}',
                            r'[\w.+-]+@(?!example)[\w-]+\.(?:com|org|net|edu|ai)']).encode(), re.I)
TEXT = {'.py', '.sh', '.json', '.md', '.txt', '.js', '.css', '.html', '.jsonl', '.yml', '.csv'}
GLUE = r"""['"]\s*[+,]?\s*['"]"""   # how a name can hide from a search for the word: its letters split over two string literals that are joined again


def in_pieces(w):
    """the word with the glue of joined string literals allowed between its letters; a match with no glue in it is the plain word, which other rules take"""
    return re.compile('(?<![A-Za-z])' + f'(?:{GLUE})?'.join(re.escape(c) for c in w) + '(?![A-Za-z])', re.I)


PIECES = [in_pieces(w) for w in N.SECRET.split('-')]
split_only = lambda m: None if re.fullmatch(r'[A-Za-z]+', m.group(0)) else m   # True for a match that really is written in pieces


def clean(p, rel, fixes=(), protect=()):
    """the file as it goes into the repository, and what was changed in it"""
    raw = p.read_bytes(); t = raw.decode('utf-8', errors='replace'); c = collections.Counter()
    keep = [m.group(0) for f, rx in protect if str(rel) == f for m in re.finditer(rx, t, re.S)]   # a place that must stay exactly as it is, such as a list of common first names
    for i, s in enumerate(keep): t = t.replace(s, f'\x00KEEP{i}\x00', 1)
    for f, old, new, k in fixes:   # named places, each one counted, so that a changed program cannot slip through unseen
        if str(rel) != f: continue
        if t.count(old) != k: raise SystemExit(f'programs: {f}: {t.count(old)} places instead of {k} for {old[:60]!r}')
        t = t.replace(old, new); c['a remark between ourselves' if (f, old) in OURS else 'a placeholder for a name of ours'] += k
    for a, b in (('[Tt]he-earlier-name', '[Tt]he-earlier-name'), ('[Tt]he-account', '[Tt]he-account'), ('the-chat-system', 'the-chat-system')):
        if a in t: c['a name of ours written as a pattern'] += t.count(a); t = t.replace(a, b)
    for w in N.SECRET.split('-'):   # a part of the name written as a pattern, with the letter b of a word boundary directly before it, so that no search for the word alone would find it
        a = r'\b' + w + r'\b'
        if a in t: c['a name of ours written as a pattern'] += t.count(a); t = t.replace(a, 'the-earlier-name')
    for r in PIECES:   # the name split across two string literals, which a search for the word itself walks past
        n = [m for m in r.finditer(t) if split_only(m)]   # count what really changes: the plain word, which later rules take, is left as it is
        if n: t = r.sub(lambda m: 'the-earlier-name' if split_only(m) else m.group(0), t); c['a name of ours written in pieces'] += len(n)
    for r, new in zip(SECRET, (N.ID, 'the-earlier-name', 'the-earlier-name')):   # the whole name is what a program asks for; a part of it stands only in the checks that look for it
        t, k = re.subn(r.pattern.decode(), new, t, flags=re.I); c['the model\'s earlier name'] += k
    for rx, new in FOLDERS: t, k = rx.subn(new, t); c['our own folders'] += k
    for a, b in (('the-account-that-runs-this', 'the-account-that-runs-this'), ('the-account', 'the-account'), ('The-Account', 'The-Account'),
                 ('the-owners-own-site', 'the-owners-own-site'), ('the site of the owner', 'the site of the owner'), ('The site of the owner', 'The site of the owner')):
        if a in t: c["the owner's account"] += t.count(a); t = t.replace(a, b)
    t, k = re.subn(r'(?i)(\. )?\bethan\b', lambda m: '. The author of the study' if m.group(1) else 'the author of the study', t); c["the owner's name"] += k   # no quote character in any placeholder: it may stand inside a string
    for i, s in enumerate(keep): t = t.replace(f'\x00KEEP{i}\x00', s)
    return t, {k: v for k, v in c.items() if v}


AREAS = {}; OURS = {(x[1], x[2]) for x in json.loads(PRIVATE.read_text())} if PRIVATE.exists() else set()

AREAS['team'] = dict(title='The team of AI reviewers, on every task', root=S / 'factory/code', about="""
Every task of the run was given back to the AI with a team of AI reviewers. These programs did that: they share the tasks out, run
the reviewers, the revision and the fresh grading, and work out the figures. The grading programs under `run/` are the main run's own,
so a new version is graded exactly as a first try was. The two data files they read, `onet.json` and `final.json`, are in [the run's own programs](../run/).""", files="""
orders.py longlist.py extras.py factory.py loop_prompts.py stream.py long.py go.sh long.sh
aside.py drift.py insight.py results.py pools_all.py give.py hold.py steady.py again.sh wait.sh progress.py
run/run2.py run/run_all.py run/common.py run/everyday.py run/prompts.py run/inspect_prompts.py run/standing.py
run/judge3.py run/judge4.py run/judge5.py run/seeds.py run/views.py run/audio.py run/siterec.py run/siterec2.py
run/calm.py run/diskguard_run.py run/clockguard.py
lead/go_on.py lead/second_goes.sh lead/end.sh lead/missing.py lead/twice.py lead/stale.py lead/clocks.py lead/others.py
lead/look.py lead/by_machine.py lead/whole.py lead/sample.py lead/late.py lead/against.py""".split(), fixes=[('run/run_all.py', r"r'the-account-that-runs-this|the-account|session_01|claude\.ai|anthropic'", r"r'the-account-that-runs-this|the-name-that-runs-this|session_01|claude\.ai|anthropic'", 1),
            ('run/run_all.py', r"rb'the-account-that-runs-this|the-account|session_01|claude\.ai/code'", r"rb'the-account-that-runs-this|the-name-that-runs-this|session_01|claude\.ai/code'", 1)],
     protect=[('run/seeds.py', r'FIRST = """.*?"""')],
     allow=[rb"(?:r|rb)'[^']*session_01\|claude\\\.ai[^']*'", rb'FIRST = """[^"]*"""', rb"'/tmp/claude-\d+'"],   # the check that looks for such traces in the handed-in files has to name them
     extra=[(S / 'factory', 'stages.txt')] + [(S / 'factory', f'{s}/settings.json') for s in ('demanding', 'everyday', 'gdpval', 'second', 'look')])

AREAS['outside'] = dict(title='The judges from other companies', root=S / 'outside/code', about="""
Samples of the work were graded again by models from other companies, through OpenRouter, with the same files and the same questions that our own
graders had. These programs made the plans, ran the judges in a locked box, and counted what came back. The judges' answers themselves are in
`second-opinion-demanding/` and `second-opinion-everyday/`, and the keys they needed are not here: the programs read them from the environment.""",
    fixes=[('config.json', '"our_model": "a new Claude model"', f'"our_model": "{N.NAME}"', 1), ('config.json', '"never_send": ["the-account-that-runs-this", "the-account", "session_01", "chan_01", "cmsg_01", "cse_01", "claude\\\\.ai/(code|artifact)"]',
            '"never_send": ["the-account-that-runs-this", "the-name-that-runs-this", "session_01", "chan_01", "cmsg_01", "cse_01", "claude\\\\.ai/(code|artifact)"]', 1)],
    allow=[rb'"never_send": \[[^]]*\]'],   # the list of traces that must never be sent to another company has to name them
    left_out='`tokens.json` is not here: it holds how many tokens a judging step takes on average, and this repository gives no prices and no token counts. `outside.py` needs it to say beforehand what a run may cost, and `measure_tokens.py` writes it from your own runs. The tests of the judge\'s loop (`test_loop.py`, `test_run.py`) are left out as well.',
    files="""
outside.py agent.py box.py show.py steps.py pieces.py prices.py measure_tokens.py config.json setup.sh fake.py
make_demanding.py make_everyday.py make_gdp_pairs.py
report.py ranges.py range_chart.py two_judges.py first_round.py overlap.py pooled.py referee.py compare_judges.py
same_work.py partial.py pairs.py disputed_pairs.py check_everyday.py for_repo.py
demanding_page.py everyday_page.py disputed_page.py human_page.py human_votes.py""".split())

AREAS['publishing'] = dict(title='The programs that made this repository', root=pathlib.Path('/home/study/pub'), about="""
These are the programs that turn the run's own folders into the pages and tables of this repository: they unpack what is finished, build a folder for
each assignment, write the front page and the tables, mark files that could pass for real papers, have every file read by an agent before it is
published, check every page and link, and push what is new. `round.sh` runs them in order.""",
    left_out='The programs that fetch from our own machines (`refresh.sh`, `prefetch.sh`, `sync_src.sh`, `sync_regrade.sh`, `take_next.sh`, `pre.sh`) are not here: they only copy files between folders of ours. Three small files that the tools read are missing as well: `versions.json`, the checksums that tell the versions of the run\'s programs apart, because the name that the model had then could be worked out from them, `private_fixes.json`, a few remarks between ourselves that were taken out of the programs, and `left_out.json`, the sentences of the log from which `tools/hide.py` takes the answers that this study does not report.',
    allow=[rb"(?<![A-Za-z0-9_])r'[^'\n]{0,160}'", rb'(?<![A-Za-z0-9_])r"[^"\n]{0,160}"', rb"(?<![A-Za-z0-9_])rb'[^'\n]{0,160}'", rb'(?<![A-Za-z0-9_])rb"[^"\n]{0,160}"', rb"(?:CREDIT|COPYRIGHT) = '[^'\n]*'"],   # a pattern in these programs is what they search FOR, not a trace of ours
    fixes=[('tools/names.py', "SECRET = 'the-earlier-name' + '-the-earlier-name'         # the name that must not appear anywhere in what is published",
            "SECRET = 'the-name-that-must-not-appear'   # the name that the model had while the study ran, which is not in this repository; the programs refuse to publish anything that holds it", 1)],
    protect=[('tools/names.py', r"(?:CREDIT|COPYRIGHT) = '[^'\n]*'"), ('tools/analysis.py', r'ALLOW = \[[^\n]*'), ('tools/opinion.py', r'ALLOW = \[.*?restore-\)\']')],   # the public credit, and invented people of some assignments
    files="""
round.sh ahead.sh screen_all.sh
tools/build.py tools/pages.py tools/hide.py tools/front.py tools/astext.py tools/names.py tools/stamp.py tools/studies.py tools/notes.json tools/exceptions.json
tools/titles.json tools/no_result.json tools/license-cc-by-4.0.txt tools/license-mit.txt tools/mit_gpts.txt tools/screen.py tools/screen_scans.py tools/ocr.py tools/scan_ocr.py tools/classify_text.py tools/deep.py
tools/check.py tools/lint.py tools/scan.py tools/new.py tools/big.py tools/defang.py tools/soften.py tools/late.py tools/others.py tools/redraw.py tools/guard.py
tools/opinion.py tools/analysis.py tools/twice.py tools/factory.py tools/handed.py tools/film.py tools/programs.py tools/named.py tools/upload.py tools/flags.py tools/marks_check.py
tools/notes_check.py tools/inmap.py tools/render.py tools/shot.js tools/unfinished.py tools/screen.py""".split())

AREAS['run'] = dict(title='The run: choosing the tasks, writing them, doing them, grading them', root=S / 'code', about="""
These are the programs of the study itself, in the order of the work: they turn the O*NET workbooks into the list of computer tasks, have an AI author write each
assignment with its files, have another AI do the work, and have inspectors, a checker and judges grade it. Then the second grading with the AI's covering note, the
rule for "no human effort needed", and the tests of the graders: work done twice, hurried and spoiled versions, planted mistakes, and the professionals' work from
GDPval through the same graders. The prompts are also in [`prompts/`](../../prompts/README.md) as plain text, in the order they were used.""",
    left_out="""`gdpval.json` is not here: it holds the 220 requests of GDPval word for word, which have no licence. `gdp_pick.py` writes it again from the public file.
Older versions, the pilot, the programs that watch the machines and one-off repairs are left out as well; so are the ledgers in which each agent's own numbers were kept.""",
    protect=[('seeds.py', r'FIRST = """.*?"""'), ('onet.json', r'Objectif \w+ PrintShop Mail')],   # common first names, and a product in O*NET's list of tools
    allow=[rb'Objectif \w+ PrintShop Mail', rb'FIRST = """[^"]*"""', rb"(?:r|rb)'[^']*session_01\|claude\\\.ai[^']*'", rb'LEAK = [^\n]*', rb'PRIVATE = [^\n]*', rb"'/tmp/claude-\d+'"],
    fixes=[('run_all.py', r"r'the-account-that-runs-this|the-account|session_01|claude\.ai|anthropic'", r"r'the-account-that-runs-this|the-name-that-runs-this|session_01|claude\.ai|anthropic'", 1),
           ('run_all.py', r"rb'the-account-that-runs-this|the-account|session_01|claude\.ai/code'", r"rb'the-account-that-runs-this|the-name-that-runs-this|session_01|claude\.ai/code'", 1)],
    extra=[(S / 'regrade/long2', 'long_go.py')],
    files=['adjudicate.py', 'agree.py', 'classify.py', 'final.json', 'finalize_sort.py', 'onet.json', 'order.json', 'order.py', 'partly.py', 'prep.py', 'audio.py', 'common.py', 'diskguard.py', 'diskstep.sh', 'everyday.py', 'go.sh', 'go3.sh', 'inspect_prompts.py', 'judge3.py', 'judge4.py', 'long_in.py', 'noresult.json', 'prompts.py', 'restart.sh', 'run2.py', 'run_all.py', 'seeds.py', 'setup.sh', 'siterec.py', 'siterec2.py', 'standing.py', 'tidy.py', 'views.py', 'watch2.sh', 'first.py', 'fix5.py', 'fixahead.py', 'fixlist.py', 'goall.sh', 'judge5.py', 'message.py', 'message/all_everyday.py', 'message/firstback.py', 'message/fixopen.py', 'message/goregrade.sh', 'message/merge_fast.py', 'message/recheck.py', 'message/round.py', 'message/rounds.sh', 'regrade.py', 'time4.py', 'gdp.py', 'gdp3.py', 'gdp_again.py', 'gdp_part.sh', 'gdp_pick.py', 'gdpget.py', 'hours4.py', 'message/chain_twice.sh', 'message/final_rep.sh', 'message/fmodels.py', 'message/goplanted.sh', 'message/gotwice.sh', 'message/models.py', 'message/rounds_rep.sh', 'models.py', 'offline.py', 'panel.py', 'planted2.py', 'planted_msg.py', 'twice.py', 'twice_msg.py', 'twice_sum.py'])

AREAS['map'] = dict(title='The map', root=S / 'code', about="""
These programs build the map: a place for every one of the 18,838 O*NET task statements, the data of the finished tasks, the texts of the findings and of the method
page, the page code itself, the tests of the pages in a browser, and a second count of every figure the map shows, made from the graders' own answers without any of
the code above. The result is a folder of plain files that any web server can serve.""",
    allow=[rb"re\.compile\(r'\[[^\n]*'\)", rb'/\[Tt\]he-earlier-name\|[^\n/]*/', rb'PRIVATE = [^\n]*', rb"'/tmp/claude-\d+'", rb'grep -rlE "[^"]*"'],
    left_out='The programs that put the map on claude.ai or test it there, and the one-off repairs, are not here. `say2.json` and `titles.json` are written by hand and are here.',
    files=['about2.py', 'build2.py', 'build_base.py', 'changed_run.py', 'export2.py', 'findings2.py', 'kinds2.py', 'layout.py', 'message/gochanged.sh', 'message/local.sh', 'message/pagecode.sh', 'message/pre.sh', 'message/prep.sh', 'message/rest_build.sh', 'message/straywords.py', 'message/team_build.sh', 'message/team_examples.py', 'message/team_ready.py', 'message/titles_new.py', 'model_name.py', 'other2.py', 'overlap.py', 'parts2.py', 'rasters.py', 'refresh2.sh', 'say2.json', 'second2.py', 'state.py', 'team2.py', 'team_site.py', 'times.py', 'titles.json', 'unpack2.py', 'wages.jsonl', 'wages.py', 'whatchanged.py', 'whole.py', 'site-src/v7/app.css', 'site-src/v7/app.js', 'site-src/v7/findings.js', 'site-src/v7/index.html', 'site-src/v7/second.js', 'site-src/v7/shares.js', 'site-src/v7/team.js', 'site-src/v8/patch8.py', 'site-src/v8/team_more.css', 'site-src/v8/team_more.js', 'checks/both.py', 'checks/lint.py', 'checks/loop_count.py', 'checks/loop_count2.py', 'checks/pages.py', 'checks/pages2.py', 'checks/pages_raw.py', 'checks/recount.py', 'checks/small.py', 'checks/team.py', 'message/counts.sh', 'site-src/tests/a11y.js', 'site-src/tests/about2.js', 'site-src/tests/addr.js', 'site-src/tests/chg.js', 'site-src/tests/cold.js', 'site-src/tests/crew.js', 'site-src/tests/csv2.js', 'site-src/tests/ctrl_list.py', 'site-src/tests/curve.js', 'site-src/tests/endfiles.js', 'site-src/tests/firstload.js', 'site-src/tests/foldclick.js', 'site-src/tests/fonts.js', 'site-src/tests/fontwidth.js', 'site-src/tests/gest.js', 'site-src/tests/hid1.js', 'site-src/tests/hidden.js', 'site-src/tests/homefit.js', 'site-src/tests/hours.js', 'site-src/tests/keep.py', 'site-src/tests/key.js', 'site-src/tests/legible.js', 'site-src/tests/links8.js', 'site-src/tests/look.js', 'site-src/tests/nofont.js', 'site-src/tests/nofontshot.js', 'site-src/tests/noteam.js', 'site-src/tests/old.js', 'site-src/tests/others.js', 'site-src/tests/outside.js', 'site-src/tests/packed.js', 'site-src/tests/part.js', 'site-src/tests/ptext2.js', 'site-src/tests/rehome.js', 'site-src/tests/rounding.js', 'site-src/tests/rowtest.js', 'site-src/tests/save.js', 'site-src/tests/sec.js', 'site-src/tests/section.js', 'site-src/tests/smoke.js', 'site-src/tests/tableaddr.js', 'site-src/tests/tallpanel.js', 'site-src/tests/taskpage.js', 'site-src/tests/teamsec.js', 'site-src/tests/tests.sh', 'site-src/tests/text.js', 'site-src/tests/toc.js', 'site-src/tests/tourshot.js', 'site-src/tests/two.js', 'site-src/tests/two1.js', 'site-src/tests/two2.js', 'site-src/tests/two3.js', 'site-src/tests/two4.js', 'site-src/tests/views.js', 'site-src/tests/words.js'])



INDEX = """# The programs: how all of this was made, and how to run it again

[Front page](../README.md)

Everything in this repository was made by AI agents driven by the programs in these folders. They are the programs as they ran, except
that the name the model had then, our own folders, and the owner's name and account were replaced, and a few remarks between ourselves
taken out; each folder's `CHANGES.md` says what was changed in which file, with counts, and nothing else was touched.

| Folder | What it does |
| --- | --- |
| [`run/`](run/README.md) | Choosing the O*NET tasks, writing each assignment, doing the work, grading it, the second grading with the AI's covering note, and the tests of the graders |
| [`team/`](team/README.md) | The team of AI reviewers that went over every finished task, and the fresh grading of each new version |
| [`outside/`](outside/README.md) | The judges from other companies, through OpenRouter, and the counting of their answers |
| [`map/`](map/README.md) | The map: its data, its texts, its page code, its tests, and a second count of every figure it shows |
| [`publishing/`](publishing/README.md) | The programs that turn the run's own folders into the pages and tables of this repository |

Two more sets of programs are already elsewhere in this repository: the paper's analysis is in
[`analysis/programs/`](../analysis/programs/), and the first test of the reviewers, on 200 assignments, in
[`fixing-mistakes/code/`](../fixing-mistakes/README.md). Every prompt that an agent was given is in [`prompts/`](../prompts/README.md)
as plain text, in the order it was used, and all the results are in [`data/`](../data/README.md).

## Before you start

Linux with root, because every agent works in a mount namespace of its own; the `claude` command line program with an account that may
run as many agents as this takes; and about twenty agents at a time on a machine with four cores and 16 GB. `bash setup.sh` in `run/`
installs the rest and must end with `ready`. Each step leaves a file behind when it is done, so any program can be stopped and started
again.

Our own folders have other names here: `/mnt/shared` is a folder that all the machines see, `/home/study` is one on the machine's own
disk, and `/tmp/scratch` is for passing files. Make them, or links with these names to folders of yours. Keep the first under `/mnt` and
the second under `/home`, because the box in which each agent works hides those two places from it. The machines were called `m1` to `m13`.

**Nobody has run this whole chain afresh on an empty machine**, so take the order below as a description of what was done, not as
a tested installation script.

## From start to finish

**1. Choosing the tasks** — `run/`
1. `prep.py <folder with the O*NET 31.0 workbooks> onet.json`: jobs, task statements, importance, work activities.
2. `classify.py onet.json A 40` and `classify.py onet.json B 40`: two coders, each on its own, say for every statement whether it is
   computer work, partly, or not. Coder A is this study's model; coder B is another Claude model, named in line 6.
3. `agree.py`, then `adjudicate.py` where the two disagree, then `finalize_sort.py`. That gives `final.json`: 5,327 computer tasks.
4. `order.py order.json`: the order of work, one task from every job first, then a second from every job, and so on.
5. `partly.py partly.json`: how the partly-computer tasks split. The map shows this; nothing is attempted.

**2. The run** — `run/`
- `run2.py` does every step of one task: an author writes the assignment and the files that come with it; a worker does the work; two
  inspectors test it, each on its own; a checker rules on every mistake they report; three judges place the work among a hundred
  professionals; three estimate how long a person would need; three say what is left for a person to do; and a record and an archive are
  written. `common.py` starts each agent in its own folder with its own copy of the disk, and no internet for authors and workers.
- Everyday work: `bash go.sh m1`. Demanding work: `bash go3.sh m1`, which is the same program with `ONET_LEVEL=hard`. What a
  machine is to do stands in `run2/plan.json` and `run3/plan.json`, for example `{"m1": {"ranges": [[0, 5327, 1]], "conc": 20}}`.
- The prompts: `everyday.py` (author of everyday work), `prompts.py` (author of demanding work, and the worker for both), `judge3.py`
  (inspectors, checker, judges), `judge4.py` (hours, and what is left). `seeds.py` draws names, places, the size of the organization and
  the tone of the request, so that the assignments do not come out alike.
- `--check-share 40` for everyday work, `30` for demanding: for one task in so many, a hurried and a spoiled version are made and graded
  as well, as a test of the graders.
- A demanding task that ran out of its seventy minutes five times was given six hours: `long_go.py`, and `long_in.py` puts the result in
  place.

**3. The second grading, with the AI's covering note** — `run/`
- At first the graders did not see the message that came back with the files; since 12 December they do, at both levels, and everything
  graded before was graded again: `message.py` (which requests ask for something in the reply), `regrade.py` (the same graders, with the
  message), `merge_fast.py` (puts the second grading in place and keeps the first).
- Starting afresh, this step is not needed: take `HARD and` out of line 17 of `run2.py` and the graders have the message from the start at
  both levels.
- `fixlist.py`, then `fix5.py`: where the judges leave nothing to do although a mistake that matters was confirmed, three more agents
  (`judge5.py`) say how long it takes to put right. `times.py` holds the rule for "no human effort needed", and is the only place where
  that rule stands.

**4. The tests of the graders, and people's work through the same graders** — `run/`
- GDPval: `gdp_pick.py` draws the 98 tasks from the public file, `gdp.py` has the model attempt them, `gdp3.py` puts the professionals'
  work and the AI's through the graders of step 2, `gdp_again.py` does it with the covering note, `hours4.py` and `time4.py --source gdp`
  ask about time. GDPval's own requests and the professionals' files are not in this repository and are not republished.
- Planted mistakes: `planted2.py`, `planted_msg.py`. The same work graded twice: `twice_msg.py`, `twice_sum.py`. The same task done
  twice: `twice.py`. Whether any other model answered, and whether anybody reached the internet: `models.py`, `fmodels.py`, `offline.py`.

**5. The team of AI reviewers** — `team/` (needs steps 2 and 3)
- `stages.txt` and each stage's `settings.json` say which level, how many rounds, and how many first tries are graded again as a control.
  `orders.py` makes the lists and shares them out, `longlist.py` names the tasks that need more time, `extras.py` makes the three small
  stages.
- `factory.py` does the work of one task: unpack the first try, two reviewers, the revision, a fresh grading, the comparison, the record.
  Whether a round counts as having changed nothing is decided by `stays()` in the same file. `loop_prompts.py` holds every prompt of the
  reviewers, the revision and the comparison; `stream.py` talks to the AI that revises; the grading is the run's own, in `team/run/`.
- `bash go.sh` and `bash long.sh` start it; `lead/end.sh` runs every check and table afterwards, and `lead/whole.py`, `lead/sample.py`
  and `lead/late.py` work out the figures.

**6. The judges from other companies** — `outside/`
- `make_demanding.py`, `make_everyday.py` and `make_gdp_pairs.py` write the plans; `outside.py` runs the judges through OpenRouter, each
  in the locked box of `box.py`, with the same files and the same questions our own graders had; `report.py`, `ranges.py`, `two_judges.py`
  and the rest count what came back. The key is read from the environment and is not in these files.

**7. The map** — `map/`
1. Once: `wages.py onet.json wages.jsonl`, `layout.py` (a place for each of the 18,838 task statements), `build_base.py`.
2. `unpack2.py <records>`, `kinds2.py`, `changed_run.py <the team's folder>`, `overlap.py e` and `overlap.py h`.
3. `pagecode.sh`: the page code, which is `site-src/v7` with `site-src/v8/patch8.py` on top (that adds the switch between one try and the
   team of AIs).
4. `local.sh`: all texts and data in the right order. The result is a folder of plain files that any web server will serve.
- `state.py` holds the switches (which levels the map shows for the team, and that the measure about a hundred professionals is hidden),
  `model_name.py` the name the site gives the AI, and `say2.json` and `titles.json` the texts written by hand.

**8. The checks** — `map/checks/` and `publishing/`
- `map/checks/` counts every figure of the map a second time, from the graders' own answers in the archives, with none of the code above;
  `site-src/tests/` tests the pages in a browser. In `publishing/`, `round.sh` builds this repository: it unpacks what is finished, has
  every file read by an agent before it is published, marks files that could pass for real papers, writes the pages and tables, checks
  every page and link, and pushes what is new.

## What a repeat will not give back

- **The same figures.** The model, its graders and the safety filter are not constant over time. The authors write new assignments; only
  their settings and the order of work are fixed.
- **The same name.** <<EARLIER>> Other models keep their names.
- **The same stopped tasks.** Which tasks a safety filter stopped is not reproducible. The ones that have no result here are named on the
  pages that report them.
- **One change during the run.** From 02:19 UTC on 14 December a setting (`switchModelsOnFlag: false`) ends a call that the filter stops.
  Before that the program would go on with another Claude model by itself, and such answers were thrown away. So the answers that count
  come from one model throughout, but the mechanics differ either side of that hour.
- **GDPval's own files.** The requests and the professionals' work are not here and may not be republished; only our grades of them are.
- **What the runs cost.** No prices and no token counts are published anywhere in this repository, and the ledgers in which each agent's
  own numbers were kept are not here either.
"""


def index(repo):
    (repo / 'programs').mkdir(parents=True, exist_ok=True); (repo / 'programs/README.md').write_text(INDEX.replace('<<EARLIER>>', N.EARLIER.replace('this model', N.NAME)), encoding='utf-8'); print('programs/README.md written')

if __name__ == '__main__':
    area, repo = sys.argv[1], pathlib.Path(sys.argv[2])
    if area == 'index': index(repo); raise SystemExit
    A = AREAS[area]; out = repo / 'programs' / area
    F = [(A['root'], f) for f in A['files']] + [(r, f) for r, f in A.get('extra', [])]
    miss = [str(r / f) for r, f in F if not (r / f).exists()]
    if miss: raise SystemExit('programs: not there: ' + ', '.join(miss))
    if out.exists(): shutil.rmtree(out)
    changed = {}; bad = []; private = [tuple(x[1:]) for x in json.loads(PRIVATE.read_text()) if x[0] == area] if PRIVATE.exists() else []
    for r, f in F:
        p = r / f; t, c = clean(p, f, [*A.get('fixes', ()), *private], A.get('protect', ()))
        q = out / f; q.parent.mkdir(parents=True, exist_ok=True); q.write_text(t, encoding='utf-8')
        if c: changed[str(f)] = c
        b = t.encode(); ok = [m.span() for x in A.get('allow', ()) for m in re.finditer(x, b)]
        for m in list(STOP.finditer(b))[:3]:
            if any(x <= m.start() and m.end() <= y for x, y in ok): continue
            bad.append((str(f), m.group(0).decode(errors='replace'), b[max(0, m.start() - 60):m.end() + 40].decode(errors='replace').replace('\n', ' ')))
        for r in PIECES:   # a name written in pieces is never allowed: after clean() none can be left
            for m in list(r.finditer(t))[:3]:
                if split_only(m): bad.append((str(f), m.group(0)[:40], t[max(0, m.start() - 60):m.end() + 40].replace('\n', ' ')))
    if bad:
        shutil.rmtree(out); print(*bad, sep='\n'); raise SystemExit(f'programs: {len(bad)} things that must not be published are still there, nothing copied')
    head = {}
    def short(s):
        """the first lines of the program, without the line that says how to call it, cut at a word"""
        a = re.split(r'\s+[Uu]sage:|(?<=[.:])\s+python3 \S+\.py ', s)[0]; s = a if len(a) > 20 else s
        return s if len(s) <= 300 else s[:300].rsplit(' ', 1)[0].rstrip(',;:(') + ' …'
    for r, f in F:
        if str(f).endswith('.py'):
            t = (out / f).read_text(); m = re.match(r'\s*(?:"""|\'\'\')(.{0,4000}?)(?:"""|\'\'\')', t, re.S)
            head[str(f)] = short(' '.join((m.group(1) if m else '').split()))
        elif str(f).endswith('.sh'):
            L = [l.lstrip('# ').strip() for l in (out / f).read_text().split('\n')[:6] if l.startswith('#') and not l.startswith('#!') and len(l) > 3]
            head[str(f)] = short(' '.join(' '.join(L).split()))
    put = lambda p, t: (p.parent.mkdir(parents=True, exist_ok=True), p.write_text(t, encoding='utf-8'))
    up = '../' * len(out.relative_to(repo).parts)
    put(out / 'README.md', '\n\n'.join([f'# {A["title"]}', f'[Front page]({up}README.md) · [all the programs](../README.md) · [what was changed in them](CHANGES.md)',
        ' '.join(A['about'].split())] + (['**Not here.** ' + ' '.join(A['left_out'].split())] if A.get('left_out') else []) + ['## The programs', '\n'.join(f'- [`{f}`]({f})' + (f' — {head[str(f)]}' if head.get(str(f)) else '') for _, f in F)]) + '\n')
    put(out / 'CHANGES.md', '\n\n'.join(['# What was changed in these programs', '[Back](README.md)',
        'The programs are as they ran, except for what this table lists. Nothing else was touched, so a line number in a note elsewhere still points at the same line.',
        '\n'.join(['| File | What was changed |', '| --- | --- |'] + [f'| `{f}` | ' + ', '.join(f'{k} ({v})' for k, v in sorted(c.items())) + ' |' for f, c in sorted(changed.items())])]) + '\n')
    print(f'programs/{area}: {len(F)} files, {sum((out / f).stat().st_size for _, f in F) / 1e6:.2f} MB, changed in {len(changed)} of them')
