"""The last step for the folders that other threads prepared (analysis, second opinions, the side experiment, the programs):
puts the model's name where their texts say that it has none yet, brings a few sentences up to date, and takes out the checksums
of files that hold the name that the model had while the study ran, because that name could be worked out from them: replace the
name in the published copy by a guess, and the checksum says whether the guess is right. It also gives the folders of our machines
the names that they have in programs/ (programs.py says which and why).

usage: named.py <repository>      after analysis.py, opinion.py and programs.py, before check.py. It may be run twice.
Every sentence that is replaced stands in SAY with the number of its places; if one is not found, neither old nor new, it stops."""
import csv, io, json, pathlib, re, shutil, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import names as N
R = pathlib.Path(sys.argv[1]).resolve(); WHERE = ('analysis', 'fixing-mistakes', 'second-opinion-demanding', 'second-opinion-everyday', 'programs'); TEXT = {'.md', '.py', '.sh', '.js', '.cjs', '.css', '.html', '.json', '.jsonl', '.csv', '.txt', '.vtt'}
SUM = re.compile(r'(?<![0-9A-Za-z#_-])(?=[0-9a-f]*[a-f])(?=[0-9a-f]*[0-9])(?:[0-9a-f]{64}|[0-9a-f]{16}|[0-9a-f]{10}|[0-9a-f]{8})(?![0-9A-Za-z_-])')
EARLIER = N.EARLIER.replace('this model', N.NAME); WAS = 'a new Claude model'; Q = f'"[{WAS[2:]}]"'   # how the copies called it until 21 December 2026
SAY = {
    'analysis/README.md': [
        ('every number in the paper, as written by the programs.', 'the numbers in the paper, as written by the programs. (A few numbers of the first grading methods come from the pilot and are not here.)', 1),
        (f'The model under study has no public name yet. In this folder it is called `new-claude-model` (in prose: "{WAS}"). The folders of the machines on which all this ran are called `SHARED`, `WORK` and `SCRATCH`, and the log describes the requests of the study\'s author without a name or a quotation. Nothing else was changed. The time stamps and the hashes belong to the originals, which can be checked once the model\'s name may be used.',
         f'{EARLIER} The folders of the machines on which all this ran have other names here: `/mnt/shared` is the one that all the machines saw, `/home/study` a machine\'s own, and `/tmp/scratch` was for passing files. The log describes the requests of the study\'s author, which means the person who oversees the study, without a name or a quotation. Nothing else was changed.\n\nThe plan, the log and the programs were given time stamps (OpenTimestamps) as they were written. The stamps and the checksums belong to the originals and are not here, because the model\'s earlier name could be worked out from them.', 1),
        ('which analyses were added and why, and the hash of each program.', 'and which analyses were added and why.', 1),
        ('\n- [`plan/stamps/`](plan/stamps/): OpenTimestamps proofs (`ots verify` with the original file).', '', 1),
        ('What the AI\'s work used in tokens is not in here, because it could give the model away.', 'What the AI\'s work used in tokens is not in here.', 1),
        ('To run the programs, put your own folders in place of `SHARED` and `WORK` and adapt', 'To run the programs, make folders with the names above, or links from these names to folders of yours, and adapt', 1)],
    'analysis/plan/analysis_plan_v1.md': [
        (re.compile(r'\A> \*\*Copy with one change\.\*\* The name of the model under study is replaced by ' + re.escape(Q) + r' in 9 places because it is not public yet\. Nothing else differs from the original, whose SHA-256 is `[0-9a-f]{64}`\. The original carries the time stamp and can be checked against it once the name may be published\.'),
         f'> **Copy with one change.** The name that the model under study had when this was written is replaced by "[{N.NAME}]" in 9 places. Nothing else differs from the original, which carries the time stamp. Its checksum is not given here, because that earlier name, which is not public, could be worked out from it.', 1)],
    'analysis/plan/additions.md': [
        ('This file and the plan keep the name. Copies without it, which say so, are in plan/redacted.',
         'This file and the plan keep the name. [In the copy here it is replaced, as the note at the top says, and the copies of the plan that this entry pointed to are not part of this repository.]', 1),
        (re.compile(r'\A> \*\*Copy with three changes\.\*\* The name of the model under study is replaced by ' + re.escape(Q) + r' because it is not public yet\. The study\'s author is not named, and two messages that the original quotes are described instead\. Folders of our machines are called SHARED, WORK and SCRATCH\. Nothing else differs from the original, whose SHA-256 is `[0-9a-f]{64}`\. The original carries the time stamp and can be checked against it once the name may be published\.'),
         f'> **Copy with six changes.** The name that the model under study had when this was written is replaced by "[{N.NAME}]". The study\'s author is not named, and two messages that the original quotes are described instead. Folders of our machines are called /mnt/shared, /home/study and /tmp/scratch. The checksums of programs and files stand as [checksum], because the model\'s earlier name, which is not public, could be worked out from them. Where the log gave answers to the question how many of 100 professionals would hand in something better, there is [left out], because this study does not report that measure. The last sentence of the entry of 11 December, 04:30 UTC, pointed to copies of the plan that are not part of this repository; in its place there is a note in square brackets. Nothing else differs from the original, which carries the time stamp. "I" is the AI agent that did the analysis.', 1)],
    'fixing-mistakes/README.md': [
        ('This folder has the numbers, not the files. The factory is to run on all tasks of the repository, with two rounds on demanding work and one on everyday work. That run begins when the main run and the second grading are finished, and the revised assignments will be added then.',
         'This folder has the numbers, not the files. After this experiment the factory ran on all tasks of the repository, with two rounds on demanding work and one on everyday work. [What came of that](../factory/README.md) is in a folder of its own, with the revised files of a sample of the tasks.', 1),
        ('"Our own model" is the new Claude model that did the work; it also graded it.', f'"Our own model" is {N.NAME}, which did the work; it also graded it.', 1),
        ('The model under study has no public name yet; in `code/draw.py` it is called `new-claude-model`, as everywhere in this repository.', EARLIER, 1),
        ('The folders of the machines are called `SHARED` there, and', 'The folder that all the machines saw is called `/mnt/shared` in these programs, and', 1),
        ('and the one that bought the votes of the judges from other companies. What is here is',
         'and the one that bought the votes of the judges from other companies. Those that did the same for all tasks are in [`programs/team/`](../programs/team/README.md) and [`programs/outside/`](../programs/outside/README.md). What is here is', 1)],
    'fixing-mistakes/results.md': [
        ('That run begins when the main run and the second grading of this repository are finished, and the revised work itself will be added then.', 'That run has been made since: [what came of it](../factory/README.md).', 1),
        ("The first try stands at 51% here and at a higher share on the front page, because these 100 everyday pieces were graded with the AI's covering note from the start, and because the sample is small.",
         'The first try stands at 51% here and at 52% on the front page, which counts all everyday assignments.', 1)],
    'second-opinion-everyday/README.md': [
        ('Since then our graders also see the message that came back with the files,', 'Since then our graders also see the message that came back with the files (elsewhere in this repository it is called the covering note),', 1)],
    'fixing-mistakes/more-rounds/README.md': [
        ('The versions themselves are not in the repository yet, nor the records of the runs: they hold what each run cost and how many tokens it took, and none of that is published for now. The same programs are being run over all tasks, and the revised work will come here when that is finished.',
         'The versions themselves are not in the repository, nor the records of the runs: they hold what each run cost and how many tokens it took, and none of that is published for now. The same programs have been run over all tasks since. [What came of that](../../factory/README.md) is in a folder of its own.', 1),
        ('the folders of our machines are written as `SHARED` and the model is called', 'the folder that all our machines saw is written as `/mnt/shared` and the model is called', 1)],
    # who "I" is, on pages that an agent wrote
    'second-opinion-demanding/results.md': [
        ('I opened the files for 25 of these mistakes.', 'The AI agent that wrote this page opened the files for 25 of these mistakes.', 1), ('I run on the same model as our graders, so', 'It runs on the same model as our graders, so', 1),
        ('The map and the paper give 48% where this page has 51% for everyday work. Both come from the same answers: 51% is the share on these 837 tasks, and 48% is the estimate for all 5,324 everyday tasks.',
         'The same answers also give 48% for everyday work, where this page has 51%: 51% is the share on these 837 tasks, and 48% is the estimate for all 5,324 everyday tasks.', 1)],
    'second-opinion-everyday/results.md': [
        ('I opened the files for all 28 of these mistakes.', 'The AI agent that wrote this page opened the files for all 28 of these mistakes.', 1), ('I run on the same model as our graders, so', 'That agent runs on the same model as our graders, so', 1)],
    'second-opinion-demanding/checked.md': [
        ('So I opened the files and looked at 25 of these mistakes', 'So the AI agent that wrote this page opened the files and looked at 25 of these mistakes', 1), ('I compared them with the answers', 'It compared them with the answers', 1), ('I run on the same model as our own graders', 'It runs on the same model as our own graders', 1)],
    'second-opinion-everyday/checked.md': [
        ('I opened the files for all 28 mistakes there', 'The AI agent that wrote this page opened the files for all 28 mistakes there', 1), ('I run on the same model as our own graders', 'It runs on the same model as our own graders', 1)],
    'analysis/programs/disputed.md': [
        ('I opened the files for each.', 'The AI agent that wrote this page opened the files for each.', 1), ('In none did I find a mistake', 'In none did it find a mistake', 1),
        ('I run on the same model as our own checker, so this reading is not independent. If you want to settle it, read them yourself. Each is about 150 words long.', 'It runs on the same model as our own checker, so this reading is not independent. Anyone who wants to settle it can read them here. Each is about 150 words long.', 1)],
}
KEEP = {'analysis/plan/additions.md': [f'"{WAS}" until its name may be used'],   # what was asked for on 11 December, in the words of that day
        'analysis/programs/tables.py': [f'"{WAS}"', '"the new Claude model"', "'the new Claude model'", f"'{WAS}'", "'The new Claude model'", "'New Claude model'"],   # the program has a switch for a model without a name
        'programs/publishing/tools/names.py': [f'"{WAS}", "the new Claude model", "The new Claude model"', 'new Claude model', 'new-claude-model'], 'programs/publishing/tools/named.py': ['new Claude model', 'new-claude-model'], 'programs/publishing/tools/programs.py': [f'"{WAS}"'],
        'programs/publishing/tools/pages.py': [f"'{WAS}'"]}   # a word in the outside judges' raw data
SUMS = {'analysis/plan/additions.md': None, 'analysis/programs/text_numbers.py': None, 'analysis/programs/load.py': None}   # files in which every checksum goes
FOLDERS = [(re.compile(r'(?<![\w-])SHARED(?=[/\'"])'), '/mnt/shared'), (re.compile(r'(?<![\w-])WORK(?=[/\'"]| &&)'), '/home/study'), (re.compile(r'(?<![\w-])SCRATCH(?=[/\'"])'), '/tmp/scratch')]   # how the copies called them until then
PRIVATE = pathlib.Path(__file__).resolve().parent.parent / 'private_fixes.json'   # a few remarks between ourselves, which are not published here either
for area, rel, old, new, k in json.loads(PRIVATE.read_text()) if PRIVATE.exists() else []:
    if area == 'named': SAY.setdefault(rel, []).append((old, new, k))
GONE = ('analysis/plan/SHA256.txt', 'analysis/programs/SHA256.txt', 'analysis/plan/stamps')


def items(t, head, begins, lead):
    """a long paragraph behind a point of a list becomes points of its own, one for each program or group of programs; the words stay. lead: the first sentence stays where it is"""
    i = t.find(head)
    if i < 0: return t
    j = t.find('\n- ', i); j = len(t.rstrip('\n')) if j < 0 else j; s = t[i + len(head):j]; out = []; at = depth = 0
    for k, c in enumerate(s):
        if c == '(': depth += 1
        elif c == ')': depth -= 1
        elif k > at + 2 and depth == 0 and s[k - 2:k] in ('. ', ') ') and re.match(begins, s[k:]) and s[:k].rstrip()[-1] in '.)' and (s[k - 2] == '.' or s[k - 3] == '.') and (lead or '[`' in s[at:k]): out.append(s[at:k].strip()); at = k
    out.append(s[at:].strip()); return t[:i] + (head + out.pop(0) if lead else head.rstrip()) + '\n' + '\n'.join('  - ' + x for x in out) + t[j:]


def main():
    n = said = sums = places = files = 0; gone = []
    for g in GONE:
        p = R / g
        if p.is_dir(): shutil.rmtree(p); gone.append(g)
        elif p.exists(): p.unlink(); gone.append(g)
    for w in WHERE:
        for p in sorted((R / w).rglob('*')):
            if not p.is_file() or p.suffix.lower() not in TEXT: continue
            rel = str(p.relative_to(R)); b = p.read_bytes(); t = b.decode('utf-8'); a = t
            for old, new, k in SAY.get(rel, ()):
                f = len(old.findall(t)) if isinstance(old, re.Pattern) else t.count(old)
                if f == 0 and (new and new in t or not new): continue
                if f != k: raise SystemExit(f'named: {rel}: {f} places instead of {k} for {str(old)[:90]!r}')
                t = old.sub(lambda m: new, t) if isinstance(old, re.Pattern) else t.replace(old, new); said += k
            if rel == 'analysis/README.md':
                t = items(t, '- [`programs/`](programs/): ', r'\[`|(?:Two exploratory|Four programs|Eight more programs|Six programs|Since 12 December)', False)
                t = items(t, '- [`results/`](results/): ', r'\[`|(?:The folder `demanding|The files whose|The agents|Work on GDPval)', True) if '\n  - The folder `demanding' not in t else t
            if rel in SUMS: t, k = SUM.subn('[checksum]', t); sums += k
            if w != 'programs' and p.suffix != '.csv':
                for rx, new in FOLDERS: t, k = rx.subn(new, t); places += k
            c = N.right(t, KEEP.get(rel, ())); n += t.count('new-claude-model') + len(re.findall('new Claude model', t)) - c.count('new-claude-model') - len(re.findall('new Claude model', c)); t = c
            if t != a: p.write_bytes(t.encode('utf-8')); files += 1
    print(f'named: {files} files changed: {said} sentences, {n:,} places with the name, {sums} checksums, {places} of our folders; taken out: {", ".join(gone) or "nothing"}')
    left = [(str(p.relative_to(R)), m.group(0)) for w in WHERE for p in sorted((R / w).rglob('*')) if p.is_file() and p.suffix.lower() in TEXT and str(p.relative_to(R)) not in KEEP for m in re.finditer(r'(?i)new[- ]claude[- ]model|no public name yet|once the (?:model\'s )?name may', p.read_text(encoding='utf-8'))]
    print('named: still there:', left or 'nothing')


if __name__ == '__main__': main()
