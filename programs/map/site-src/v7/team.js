'use strict';
/* What became of the work on a task when more AIs reviewed it and the AI revised it. data/team.json: c: the files with the texts, n: how many tasks were drawn for this, e and h: for each task [number of its file, mistakes that matter, of 100 professionals would do better, minutes left, judges who say nothing is left, minutes to read the work, harmless slips, minutes of the AIs after the first try, rounds that changed the work]. Shares its variables with app.js. */
let CREW = null;
const REVIEWS = new Map(), crewOf = (id, l) => CREW?.[l]?.[id];
const loadCrew = (id, l) => { const f = CREW?.c[crewOf(id, l)?.[0]]; if (!f) return Promise.resolve(null); if (!REVIEWS.has(f)) REVIEWS.set(f, getJSON(`data/${f}.json`).catch(() => { REVIEWS.delete(f); return null; })); return REVIEWS.get(f).then(d => d?.[l + id] || null); };
const ROUND = ['', 'one round', 'two rounds', 'three rounds'], words = n => COUNT[n] || fmt(n);
/* one step: how good the work was then */
const stand_ = (name, m, n, slips) => `<i class="hex" style="--c:var(--g${WAY.t.of(m)})"></i><p class="st"><small>${name}</small><b>${left(m)}</b><span>${mist(n)}${slips ? `, ${plural(slips, 'harmless slip')}` : ''}</span></p>`;
/* what two reviewers said, and what the AI made of it */
function review(q, k) {
  const who = k ? 'Two new reviewers' : 'Two more AIs reviewed this and'; if (!q.p) return `<p>${who} ${q.stay === 1 ? 'found nothing that had to be put right, so the work stayed as it was.' : 'had comments, but the AI handed back the same work.'}</p>`;
  const n = q.p.length, must = q.p.filter(x => x[1]).length, did = [2, 1, 0].map(v => q.p.filter(x => x[2] === v).length);
  return `<p>${who} had ${plural(n, 'comment')}, ${must === n ? n > 1 ? 'all of them on things' : 'on something' : `${words(must)} of them on ${must > 1 ? 'things' : 'something'}`} that had to be put right. The AI ${did[0] === n ? n > 1 ? `acted on all of them` : 'acted on it' : `acted on ${listed([did[0] && words(did[0]), did[1] && `${words(did[1])} in part`].filter(Boolean))}${did[2] ? ` and left ${words(did[2])} aside` : ''}`}.</p>
  <details><summary>${n > 1 ? 'The comments' : 'The comment'}, and what the AI did</summary><ul class="faults">${q.p.map(([what, m, d, why], i) => `<li><b${m ? ' class="must"' : ''}>${n > 1 ? `${i + 1}. ` : ''}${m ? 'Had to be put right' : 'Would be better'}</b><span>${esc(what)}</span><small>${['Not done', 'Done in part', 'Done'][d]}. ${esc(why)}</small></li>`).join('')}</ul></details>`;
}
/* the versions one after the other, with what was said and done in between. r: the task's row of results for the first try, c: the reviews */
const steps = (r, c) => {
  const L = [[stand_('One try', r[8], r[0], r[7]), review(c.r[0], 0)]]; /* a version without a grade of its own is no step: what came next stands with the step before */
  c.r.forEach((q, k) => { if (!q.p) return; if (q.g) L.push([stand_(`After ${ROUND[k + 1]} of review`, q.g[0], q.g[1], q.g[2])]); if (c.r[k + 1]) L.at(-1).push(review(c.r[k + 1], k + 1)); });
  return `<ol class="steps">${L.map(l => `<li>${l.join('')}</li>`).join('')}</ol>`;
};
const SINCE = ['Was there from the start.', 'New: the revision brought it in.', 'Was there in part, and got worse.', 'Was there from the start, but had not been found.'];
const faults = (l, f) => `<ul class="faults${f ? ' todo' : ''}">${l.map(x => `<li><b>${f ? minutes(x[1]) : sentence(esc(x[2]))}</b><span>${esc(x[0])}</span>${!f && x[3] != null ? `<small>${SINCE[x[3]]}</small>` : ''}</li>`).join('')}</ul>`;
/* what became of the first try's mistakes that matter. m: [what, 0 put right, 1 in part, 2 still there, 3 worse, do the new graders name it too] */
function fate(m) {
  if (!m?.length) return ''; const n = m.length, k = [0, 1, 2, 3].map(v => m.filter(x => x[1] === v).length), be = (c, a) => c && `${words(c)} ${c > 1 ? 'were' : 'was'} ${a}`, is = (c, a) => c && `${words(c)} ${c > 1 ? 'are' : 'is'} ${a}`;
  const all = k.findIndex(c => c === n), one = ['put right', 'put right in part', 'still there', 'worse than before'];
  return `<p>The first try had ${mist(n)}. ${all < 0 ? sentence(listed([be(k[0], 'put right'), be(k[1], 'put right in part'), is(k[2], 'still there'), is(k[3], 'worse than before')].filter(Boolean))) : n === 1 ? `It ${all > 1 ? 'is' : 'was'} ${one[all]}` : `${n === 2 ? 'Both' : 'All of them'} ${all > 1 ? 'are' : 'were'} ${one[all]}`}, says another AI that laid the two versions side by side.</p>
  <ul class="faults">${m.map(x => `<li><b class="fate"><i class="hex" style="--c:var(--g${[5, 3, 2, 1][x[1]]})"></i>${['Put right', 'Put right in part', 'Still there', 'Worse than before'][x[1]]}</b><span>${esc(x[0])}</span>${x[1] > 1 && !x[2] ? '<small>The new graders did not name it.</small>' : ''}</li>`).join('')}</ul>`;
}
/* what changed in the files between the first try and the last version. w: for each file [name, 0 the same, 1 changed, 2 new, 3 taken out, 4 changed but not comparable, 5 changed like another one, 6 changed but not in its words, number of changed places, some of them or the name of that other file] (whatchanged.py); note.md is the message that came with the files */
/* pieces that nobody can read (the notes of sheet music, see legible) are left out, and so is a passage where no other change is left */
const canRead = p => p.map(x => x[0] + legible(x.slice(1))).filter(x => /[^\s…]/.test(x.slice(1))), revised = p => p.map(x => { const t = esc(x.slice(1)); return x[0] === '-' ? `<del>${t}</del>` : x[0] === '+' ? `<ins>${t}</ins>` : t; }).join(' ');
function changedBox(w) {
  if (!w) return ''; const note = w.find(f => f[0] === 'note.md'), L = w.filter(f => f !== note), of = (...s) => L.filter(f => s.includes(f[1])), ch = of(1, 4, 5, 6), was = L.length - of(2).length, name = f => raw(f[0]), names = l => listed(l.map(name));
  const did = [ch.length && (was === 1 ? 'the file' : ch.length === was ? was === 2 ? 'both files' : `all ${words(was)} files` : `${words(ch.length)} of ${words(was)} files`), note?.[1] && 'its message'].filter(Boolean), more = [of(2).length && `added ${of(2).length > 1 ? `${words(of(2).length)} files` : 'a file'}`, of(3).length && `took ${of(3).length > 1 ? `${words(of(3).length)} files` : 'a file'} out`].filter(Boolean);
  const part = f => { const P = f[3].map(([at, p]) => [at, canRead(p), p.some(x => x[0] !== '=')]).filter(([, p, was]) => p.length && (!was || p.some(x => x[0] !== '='))), rest = f[2] - P.length; return `<details class="chg"><summary>${f === note ? 'The message' : name(f)}<small>${plural(f[2], 'place')}</small></summary>${P.length ? `<ul class="diff">${P.map(([at, p]) => `<li>${at ? `<small>${esc(at)}</small>` : ''}<p>${revised(p)}</p></li>`).join('')}</ul>` : ''}${rest > 0 ? `<p class="quiet">${P.length ? plural(rest, 'more place') : plural(rest, 'place')}, not listed.</p>` : ''}</details>`; };
  const rest = [...of(5).map(f => `${name(f)} changed in the same way as ${raw(f[3])}.`), of(4).length && `${names(of(4))} changed too, but ${of(4).length > 1 ? 'such files' : 'such a file'} cannot be compared here.`, of(6).length && `${names(of(6))} changed in layout or pictures, not in words.`, of(2).length && `New: ${names(of(2))}.`, of(3).length && `Taken out: ${names(of(3))}.`, of(0).length && `Unchanged: ${names(of(0))}.`].filter(Boolean);
  return `<p>After the reviews, the AI ${listed([did.length && `changed ${listed(did)}`, ...more].filter(Boolean)) || 'left everything as it was'}. <span class="dk"><del>Taken out</del> <ins>put in</ins></span></p>${[...of(1), ...(note?.[1] === 1 ? [note] : [])].map(part).join('')}${rest.length ? `<p class="quiet rest">${rest.join(' ')}</p>` : ''}`;
}
function crewBox(r, c) {
  if (!c) return ''; const big = (c.x || []).filter(x => x[1]), last = c.r.findLast(q => q.g), f = fate(c.m);
  return `<h3 id="crew">Checked and revised by more AIs</h3><p class="quiet">On ${fmt(CREW.n)} tasks, drawn at random, the work went on after the first try, and this is one of them. Other AIs, who knew neither the grades nor the answers, reviewed it so that the AI could revise it. New graders judged every version and were not told that there were others. <button type="button" class="ln" data-go="findings">What this did for all ${fmt(CREW.n)}</button></p>
  ${steps(r, c)}${f ? `<h4>What became of the mistakes</h4>${f}` : ''}${c.c ? `<h4>What changed in the files</h4>${changedBox(c.c)}` : ''}${big.length ? `<h4>Still wrong after that</h4>${faults(big)}` : ''}${last?.g[0] && c.todo?.length ? `<h4>What a person would still have to do</h4>${faults(c.todo.filter(x => x[1]), 1)}` : ''}`;
}
/* the same in one line, under the verdict on the first try */
function crewLine(c) {
  const k = c ? c.r.filter(q => q.p).length : 0; if (!k) return ''; const m = c.r.findLast(q => q.g).g[0];
  return `<p class="crewl">After ${ROUND[k]} of review by other AIs${m < .05 ? ', <b>no human effort is needed</b>' : `, <b>${minutes(m)}</b> ${m < 1.5 || m >= 89.5 && m < 90 ? 'is' : 'are'} left`}. <button type="button" class="ln" data-crew>See what changed</button></p>`;
}
/* one of these tasks at random */
const luckyCrew = () => { const l = ['e', 'h'].flatMap(k => Object.keys(CREW?.[k] || {}).filter(id => CREW[k][id][8] && row(id, k) && +id !== M.id[selCell]).map(id => `task-${id}${k === 'h' ? '-demanding' : ''}`)); return l[Math.floor(Math.random() * l.length)]; };
document.addEventListener('click', e => { if (!e.target.closest('[data-crew]')) return; const h = $('#crew'); h.scrollIntoView({ behavior: still ? 'auto' : 'smooth', block: 'start' }); h.tabIndex = -1; h.focus({ preventScroll: true }); });
