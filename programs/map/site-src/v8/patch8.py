"""The second set of results (one try, or a team of AIs): changes the page code in /home/study/v7 into that in /home/study/v8/site. Run again after every change of v7. Every place must be found exactly once.
usage: python3 patch8.py [from] [to]"""
import pathlib, shutil, sys
A = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '/home/study/v7'); B = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else '/home/study/v8/site'); B.mkdir(parents=True, exist_ok=True)
for p in A.iterdir():
    if p.is_file(): shutil.copyfile(p, B / p.name)
T = {p.name: p.read_text() for p in B.iterdir() if p.suffix in ('.js', '.css', '.html')}; N = 0
def sub(f, a, b, n=1):
    global N; k = T[f].count(a); assert k == n, (f, k, a[:120]); T[f] = T[f].replace(a, b); N += 1

# ---- app.js: the rows of results
sub('app.js', "const row = (id, l = LEVEL) => RES[l]?.[id], ", "const row = (id, l = LEVEL) => OF(l)[id], ")
sub('app.js', "readOther(); setView(", "readOther(); teamUp(); setView(")
sub('app.js', "Object.keys({ ...RES[LEVEL], ...RES.not?.[LEVEL] }).length; FULL = open <= 0; NEAR = open <= 5; }", "Object.keys({ ...OF(), ...RES.not?.[LEVEL], ...(TEAM ? CREW.not?.[LEVEL] : {}) }).length; FULL = open <= 0; NEAR = open <= 5; }")
# tasks without a result of the team for good, and why (CREW.not, from the factory's noteam.json)
sub('app.js', "const why = i => RES.not?.[LEVEL]?.[M.id[i]] || '',", "const why = i => TEAM && CREW.not?.[LEVEL]?.[M.id[i]] || RES.not?.[LEVEL]?.[M.id[i]] || '',")
# in the team's view every task that is not colored was tried, but has no result of the team
sub('app.js', "noneYet = () => FULL ? 'no result'", "noneYet = () => FULL || TEAM && !going() ? 'no result'")
sub('app.js', "going = () => LEVEL === 'e' || (RES.going || '').includes(LEVEL),", "going = () => TEAM ? (CREW.going || '').includes(LEVEL) : LEVEL === 'e' || (RES.going || '').includes(LEVEL),")
sub('app.js', "if (level === LEVEL && by === BY) return; LEVEL = level; BY = by; JB = 'us';", "if (level === LEVEL && by === BY) return; LEVEL = level; BY = by; JB = 'us'; if (!TEAMS[LEVEL]) TEAM = 0;")
# ---- the key
sub('app.js', "${pick('src', SWITCH, SRC)}</div>` : ''}${levels()}${n ? `<p class=\"head\">", "${pick('src', SWITCH, SRC)}</div>` : ''}${levels()}${teams()}${n ? `<p class=\"head\">")
sub('app.js', ": Object.values(RES[LEVEL] || {}), H = sum(all.map(r => r[6]))", ": Object.values(OF()), H = sum(all.map(r => r[6]))")
sub('app.js', "requests would take people ${ten(H)} hours. After the AI ${ten(M_)} are left,", "requests would take people ${ten(H)} hours. After the ${TEAM ? 'team of AIs' : 'AI'} ${ten(M_)} are left,")
sub('app.js', "averages(Object.keys(RES[l] || {}), l)", "averages(Object.keys(OF(l)), l)")
sub('app.js', "</div>` : ''}${secondLine()}${P && !J && BY !== 's' ?", "</div>` : ''}${teamLine()}${secondLine()}${P && !J && BY !== 's' ?")
# ---- a link that says itself which view it wants is taken as it stands
sub('app.js', "/^(findings|about)$/.test(h) ? h : address(", "/^(findings|about)$/.test(h) || parts(h)[1].length ? h : address(")
# ---- the headline
sub('app.js', "const all = Object.values(RES[LEVEL] || {}), n = all.length, total = FAM.reduce((a, f) => a + f.n[0], 0);", "const all = Object.values(OF()), n = all.length, total = FAM.reduce((a, f) => a + f.n[0], 0);")
sub('app.js', "$('#lede').innerHTML = ARR === 'shares' || SRC !== 'us' ? `<span class=\"say\">${sharesLede()}</span>` : !n ?", "$('#lede').innerHTML = ARR === 'shares' || SRC !== 'us' ? `<span class=\"say\">${sharesLede()}</span>` : TEAM && n ? teamLede(all, total) : !n ?")
# ---- the panels
sub('app.js', "${levels(' tasks')}${backLine()}${f.g ?", "${levels(' tasks')}${teams()}${backLine()}${f.g ?")
sub('app.js', "${j.n[0] ? levels(' tasks') : ''}${backLine()}", "${j.n[0] ? levels(' tasks') + teams() : ''}${backLine()}")
sub('app.js', "`What AIs from other companies say about ${plural(j.g, 'task')}` : `What the AI did with ${plural(j.g, 'task')}`", "`What AIs from other companies say about ${plural(j.g, 'task')}` : `What ${TEAM ? 'a team of AIs' : 'the AI'} did with ${plural(j.g, 'task')}`")
sub('app.js', "both = row(id, 'e') && row(id, 'h'), head =", "both = RES.e?.[id] && RES.h?.[id], head =")
sub('app.js', "['h', 'Demanding assignment']], LEVEL) : ''}`; openPanel(head", "['h', 'Demanding assignment']], LEVEL) : ''}${RES[lev]?.[id] ? teams(id) : ''}`; openPanel(head")
sub('app.js', "${row(id, lev) ? 'This task did not load.", "${TEAM && RES[lev]?.[id] && !row(id) ? `${going() ? 'The team of AIs has not done this task yet.' : CREW.not?.[lev]?.[id] || (CREW.wait?.[lev]?.includes(+id) ? 'The team of AIs is still at work on this one.' : 'The team of AIs has no result for this task.')} “One try” shows what the AI did by itself.` : row(id, lev) ? 'This task did not load.")
sub('app.js', "  openPanel(`${head}<h2>${esc(TI[i])}</h2><p class=\"desc\">${esc(t.sum)}</p>", "  openPanel(TEAM ? crewPage(i, head, t, crew, r, text) : `${head}<h2>${esc(TI[i])}</h2><p class=\"desc\">${esc(t.sum)}</p>")
sub('app.js', "if (selCell !== i || lev !== LEVEL) return; const text", "if (selCell !== i || lev !== LEVEL || tm !== TEAM) return; const text")
sub('app.js', "id = M.id[i], lev = LEVEL, both", "id = M.id[i], lev = LEVEL, tm = TEAM, both")
# ---- the bars of hours: while the team has done one kind of assignment only, each bar says whose work it shows
sub('app.js', "<div><p><b>${KIND[a.l]}</b> ${hrs(a.h)}", "<div><p><b>${KIND[a.l]}${whose(a.l, L)}</b> ${hrs(a.h)}")
sub('app.js', "return `<div class=\"tbs\">${L.map(", "return `<div class=\"tbs${L.some(a => whose(a.l, L)) ? ' mix' : ''}\">${L.map(")
sub('app.js', "aria-label=\"${KIND[a.l]}: ${hours(a.h)} from scratch", "aria-label=\"${KIND[a.l]}${whose(a.l, L)}: ${hours(a.h)} from scratch")
# ---- the table of jobs, the findings, the tour
sub('app.js', "if (v && JB !== 'us') { JB = 'us'; recolor(); }", "if (v && (JB !== 'us' || (TEAM && v !== 'table'))) { JB = 'us'; if (v !== 'table') TEAM = 0; recolor(); }")
sub('app.js', "<div class=\"tools\">${levels()}${pick('by', WAYS, BY)}", "<div class=\"tools\">${levels()}${teams()}${pick('by', WAYS, BY)}")
sub('app.js', "|| (t.jury || 'us') !== JB) { LEVEL = t.level || 'e'; BY = t.by || 't'; JB = SECOND && t.jury || 'us';", "|| (t.jury || 'us') !== JB || (t.team || 0) !== TEAM) { LEVEL = t.level || 'e'; BY = t.by || 't'; JB = SECOND && t.jury || 'us'; TEAM = TEAMS[LEVEL] && t.team || 0;")
sub('app.js', "tour = -1; if (JB !== 'us') { JB = 'us'; recolor(); }", "tour = -1; if (JB !== 'us' || TEAM) { JB = 'us'; TEAM = 0; recolor(); }")
# ---- the download: the first try as before, whatever the map shows, and the team's results behind it
sub('app.js', "of = (i, l) => { const r = row(M.id[i], l); return r ?", "of = (i, l, R = RES) => { const r = R[l]?.[M.id[i]]; return r ?")
sub('app.js', "...cols.map(c => 'demanding_' + c), ...(SECOND ?", "...cols.map(c => 'demanding_' + c), ...Object.keys(TEAMS).flatMap(l => cols.slice(2).map(c => `${l === 'h' ? 'demanding' : 'everyday'}_team_${c}`)), ...(SECOND ?")
sub('app.js', "...of(i, 'e'), ...of(i, 'h'), ...(SECOND ?", "...of(i, 'e'), ...of(i, 'h'), ...Object.keys(TEAMS).flatMap(l => of(i, l, TEAMS).slice(2)), ...(SECOND ?")
# ---- the tour: one stop more
sub('app.js', "FD.tour.splice(Math.max(1, FD.tour.findIndex(t => t.by)), 0, SECOND.sum.tour);", "FD.tour.splice(Math.max(1, FD.tour.findIndex(t => t.by)), 0, SECOND.sum.tour); teamStop();")
# ---- shares.js: the address and the rows
sub('shares.js', "others: { jury: 'them' }, demanding:", "others: { jury: 'them' }, team: { team: 1 }, demanding:")
sub('shares.js', ": jury() ? '-others' : '');\n", ": jury() ? '-others' : TEAM ? '-team' : '');\n")
sub('shares.js', "jury: 'us', by: 't', level:", "jury: 'us', team: 0, by: 't', level:")
sub('shares.js', "else if (!has('e')) w.level = 'h'; if (/^shares-family/", "else if (!has('e')) w.level = 'h'; if (w.src !== 'us' || w.jury === 'them' || !TEAMS[w.level]) w.team = 0; if (/^shares-family/")
sub('shares.js', "|| w.jury !== JB || w.level !== LEVEL || w.by !== BY, other =", "|| w.jury !== JB || w.team !== TEAM || w.level !== LEVEL || w.by !== BY, other =")
sub('shares.js', "JB = w.jury; LEVEL = w.level;", "JB = w.jury; TEAM = w.team; LEVEL = w.level;")
sub('shares.js', "SRC, WHO, USE, LEVEL, BY, jury(), ROT", "SRC, WHO, USE, LEVEL, BY, TEAM, jury(), ROT")
sub('shares.js', "`${LEVEL === 'h' ? 'Demanding' : 'Everyday'} work, ${{ t: 'time left'", "`${LEVEL === 'h' ? 'Demanding' : 'Everyday'} work${TEAM ? ' by a team of AIs' : ''}, ${{ t: 'time left'")
sub('shares.js', "<div class=\"res\">${levels()}${pick('by', WAYS, BY)}", "<div class=\"res\">${levels()}${teams()}${pick('by', WAYS, BY)}")
sub('shares.js', "const L = Object.values(RES[LEVEL] || {}), n = L.length; if (n < 200) return ''; const part", "const L = Object.values(OF()), n = L.length; if (n < 200) return ''; const part")
sub('shares.js', "const L = Object.values(RES[LEVEL] || {}), n = L.length, total", "const L = Object.values(OF()), n = L.length, total")
sub('shares.js', "j.cells.filter(i => RES[LEVEL][M.id[i]]?.[8] === 0)", "j.cells.filter(i => OF()[M.id[i]]?.[8] === 0)")
sub('shares.js', "theirs = hard ? SECOND?.sum.hard?.none : SECOND?.sum.lvl.none,", "theirs = TEAM ? undefined : hard ? SECOND?.sum.hard?.none : SECOND?.sum.lvl.none,")
sub('shares.js', "an AI has done at least one task with no human effort needed", "${TEAM ? 'a team of AIs' : 'an AI'} has done at least one task with no human effort needed")
sub('shares.js', "assignments, an AI ${did ? 'did' : 'could do about'}", "assignments, ${TEAM ? 'a team of AIs' : 'an AI'} ${did ? 'did' : 'could do about'}")
sub('shares.js', ", say copies of itself.</span>`;", ", say copies of ${TEAM ? 'these AIs' : 'itself'}.</span>`;")
sub('shares.js', "`${can(own, done)} copies of itself.${them ?", "`${can(own, done)} copies of ${TEAM ? 'these AIs' : 'itself'}.${them ?")
sub('shares.js', "if (o.src) JB = 'us';", "if (o.src) { JB = 'us'; if (o.src !== 'us') TEAM = 0; }")
sub('shares.js', "const STEPS = ['k1', 'k2', 'kh', 'k3', 'k4', 'k5'];", "const STEPS = ['k1', 'k2', 'kh', 'k3', 'k4', 'k5', 'k6'];")
# ---- second.js: judges from other companies saw the first try only
sub('second.js', "const jury = () => JB === 'them' && !!SECOND", "const jury = () => JB === 'them' && !TEAM && !!SECOND")
sub('second.js', "if (!SECOND || SRC !== 'us') return ''; const S", "if (!SECOND || SRC !== 'us' || TEAM) return ''; const S")
sub('second.js', "JB = v; if (v === 'them') { LEVEL = 'e';", "JB = v; if (v === 'them') { TEAM = 0; LEVEL = 'e';")
# ---- findings.js: a bar for the team below each of the AI's
sub('findings.js', "if (bare() !== 'findings') return;\n", "if (bare() !== 'findings') return; teamBars();\n")
sub('findings.js', "const quote = ([id, t, l], lead) =>", "const quote = ([id, t, l], lead, more = '') =>")
sub('findings.js', "<button type=\"button\" data-go=\"task-${id}${l === 'h' ? '-demanding' : ''}\">", "<button type=\"button\" data-go=\"task-${id}${l === 'h' ? '-demanding' : ''}${more}\">")
sub('findings.js', "FD.team.ex.map(([k, ...q]) => quote(q, k))", "FD.team.ex.map(([k, ...q]) => quote(q, k, TEAMS[q[2] || 'e'] ? '-team' : ''))")
sub('findings.js', "const teamFig = () => `${mkey('t')}", "const teamFig = () => FD.team.all ? teamAll() : `${mkey('t')}")
# ---- team.js: with the whole map there, the page of the first try has no section on the reviews, and its line leads to the page for the team
sub('team.js', ".map(id => `task-${id}${k === 'h' ? '-demanding' : ''}`)); return l[", ".map(id => `task-${id}${k === 'h' ? '-demanding' : ''}${TEAMS[k] ? '-team' : ''}`)); return l[")
sub('team.js', "  if (!c) return ''; const big = (c.x || [])", "  if (!c || TEAMS[LEVEL]) return ''; const big = (c.x || [])")
sub('team.js', "<button type=\"button\" class=\"ln\" data-crew>See what changed</button>", "<button type=\"button\" class=\"ln\" ${TEAMS[LEVEL] ? 'data-team=\"team\"' : 'data-crew'}>See what changed</button>")
# ---- the files of a task, the AI's message among them, and the two bars of time
sub('app.js', "const got = t.msg && t.note ? [...t.files, { n: 'The AI’s reply', md: 1, text: t.note, after: stray }] : t.files;", "const first = gotOf(t, stray), end = TEAM && endOf(crew), got = end ? gotOf(end) : first;")
sub('app.js', "tabs('#ft', '#fv', got); tabs('#it', '#iv', t.inputs);", "tabs('#ft', '#fv', got); tabs('#ot', '#ov', first); tabs('#it', '#iv', t.inputs);")
sub('app.js', "/* a hundred professionals as a hundred strokes;", "const gotOf = (t, stray = '') => t.msg && t.note ? [...t.files, { n: 'The AI’s reply', md: 1, text: t.note, after: stray }] : t.files;\n/* a hundred professionals as a hundred strokes;")
sub('app.js', "function clock(h, secs, rest, read) {", "function clock(h, secs, rest, read, who = 'The AI') {")
sub('app.js', "<span>The AI, then a person</span>", "<span>${who}, then a person</span>")
T['team.js'] += pathlib.Path(__file__).with_name('team_more.js').read_text()
T['app.css'] += pathlib.Path(__file__).with_name('team_more.css').read_text()
for f, s in T.items(): (B / f).write_text(s)
print(N, 'places changed')
