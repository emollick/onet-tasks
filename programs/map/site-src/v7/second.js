'use strict';
/* A second opinion. For some tasks two AIs from other companies, drawn at random, also said what a person would still have to do; for some of the everyday ones a stronger one did as well. Their view can color the map for everyday work only.
   data/second.json: j: the judges, c: the files with their words, r: for each task the number of its file, then [judge, minutes left, hours from scratch] for each judge, and at the end the number of confirmed mistakes that matter where the judge left nothing to do (the minutes are then those for the mistakes), rh: the same for demanding tasks, a: the everyday tasks that they judged with the AI's message at hand, sum: the totals, with those for demanding work in sum.hard. Shares its variables with app.js. */
let SECOND = null, JB = 'us'; /* JB: whose judgment colors the map */
const jury = () => JB === 'them' && !!SECOND && SRC === 'us' && LEVEL === 'e' && BY === 't';
const drawn = id => SECOND?.r[id]?.slice(1, 3); /* the two drawn at random; a stronger one comes after them */
const part100 = v => Math.round(v) + '%';
/* in their view a task shows the average of its two judges. Shares for a job or a family count each answer once. Those for all the work (sum.lvl) are an estimate for all everyday tasks, set to the level of the stronger judges that checked some of them */
const theySay = i => drawn(M.id[i]).map(([j, m]) => `${SECOND.j[j][0]}: ${m ? minutes(m) + ' left' : 'nothing left'}`).join('. ');
const triedBy = () => jury() ? 'judged by AIs from other companies' : 'tried';
/* the line in the key on what AIs from other companies say about the measure in view; for the time it leads to their view and back */
function secondLine() {
  if (!SECOND || SRC !== 'us') return ''; const S = SECOND.sum, D = S.hard, hard = LEVEL === 'h', R = hard ? D?.ref : S.ref, B = hard ? null : S.own?.better; if (hard && !D) return '';
  if (BY === 'm') return R ? `<p class="ref sec">This count is low: strong AIs from other companies come to <b>${R.all.toFixed(1)}</b> a task, our testers to ${R.ours.toFixed(1)} (on ${R.n} tasks${R.files ? ', from the files alone' : ''}).</p>` : '';
  if (BY === 'b') return B ? `<p class="ref sec">It depends on who judges: AIs from other companies say ${B.slice(0, -1).map(x => x[1]).sort((a, b) => a - b).map(v => `<b>${v}</b>`).join(', ').replace(/, (?=[^,]*$)/, ' or ')} of 100, ours ${B.at(-1)[1]} (on ${S.own.n} tasks).</p>` : '';
  if (BY === 's') return ''; return jury() ? `<p class="ref sec on"><span class="why">${ARR === 'shares' && selFam >= 0 ? 'The percentages count every answer.' : `The percentages are estimates for all the tasks, ${S.strong ? `set to the level of stronger judges, who checked ${fmt(S.strong.n)} of them` : `from the ${fmt(S.n)} that they judged`}.`} </span><button type="button" data-jury="us">Back to our own judges</button></p>`
    : `<p class="ref sec">AIs from other companies are stricter: they say <b>${part100(hard ? D.none : S.lvl.none)}</b> needs no human effort.${hard ? '' : ' <button type="button" data-jury="them">Color by their view</button>'}</p>`;
}
/* a family's or a job's page says whose judgment it shows */
const backLine = () => jury() ? '<p class="quiet jury">The colors and minutes on this page are from AIs from other companies. <button type="button" data-jury="us">Back to our own judges</button></p>' : '';
function setJury(v) {
  if (v === JB || !SECOND) return; JB = v; if (v === 'them') { LEVEL = 'e'; BY = 't'; SRC = 'us'; } show = [0, 1, 1, 1, 1, 1]; faces.clear(); recolor(); readdress();
  if (ARR === 'shares' && settle(1100)) fly(LAY.home, 900); if (!$('#panel').hidden) route(null);
}
document.addEventListener('click', e => { const b = e.target.closest('[data-jury]'); if (b) setJury(b.dataset.jury); });

/* ---------- one task ---------- */
const SAID = new Map(), asked = (id, l) => (l === 'h' ? SECOND?.rh : SECOND?.r)?.[id], loadSaid = (id, l) => { const c = SECOND?.c[asked(id, l)?.[0]]; if (!c) return Promise.resolve(null); if (!SAID.has(c)) SAID.set(c, getJSON(`data/${c}.json`).catch(() => { SAID.delete(c); return null; })); return SAID.get(c).then(d => d?.[id] || null); };
function opinion(id, said, reply) {
  const hard = LEVEL === 'h', v = asked(id, LEVEL)?.slice(1); if (!v) return '';
  return `<h3>What AIs from other companies say</h3><p class="quiet">${hard || SECOND.a?.includes(+id) ? 'They had the same files, the AI’s reply and our testers’ list of mistakes in front of them, and answered the same question.' : reply ? 'They had the same files and our testers’ first list of mistakes in front of them, but not the AI’s reply, and answered the same question.' : 'They had the same files and our testers’ list of mistakes in front of them, and answered the same question.'}</p><ul class="crit oth">${v.map(([j, m, h, held], k) => {
    const [name, firm] = SECOND.j[j], [why, todo] = said?.[k] || ['', []];
    return `<li style="--c:var(--g${WAY.t.of(m)}t)"><span class="p">${!m || held ? 'Nothing left' : m >= h * 60 - .5 ? 'Start again' : `${mins(m)} left`}</span><div><b>${name}</b>, ${firm}${k > 1 ? '. A stronger AI, asked as a check' : ''}<p>${esc(why)}</p>${held ? `<p class="quiet">But our testers have confirmed ${held > 1 ? `${COUNT[held] || held} mistakes that matter` : 'a mistake that matters'}, and putting ${held > 1 ? 'them' : 'it'} right counts: about ${minutes(m)}.</p>` : ''}${todo.length ? `<details><summary>What it would still do</summary><ul class="plainlist">${todo.map(x => `<li>${esc(x[0])} <span class="quiet">(${mins(x[1])})</span></li>`).join('')}</ul></details>` : ''}</div></li>`; }).join('')}</ul>`;
}

/* ---------- findings ---------- */
/* two shares of the same tasks on one line: our judges and the others */
const duel = (rows, a, b) => `<p class="fkey dkey"><span><i class="do"></i>${a}</span><span><i class="dr"></i>${b}</span></p><div class="dumb"><div class="dh" aria-hidden="true"><span></span><div>${[0, 25, 50, 75, 100].map(v => `<i style="left:${v}%">${v}%</i>`).join('')}</div></div>${rows.map(([name, sub, us, them]) => `<div class="dl"><span>${name}<small>${sub}</small></span><div role="img" aria-label="${a} ${part100(us)}, ${b} ${part100(them)}"><u style="left:${Math.min(us, them)}%;width:${Math.abs(us - them)}%"></u><i class="do" style="left:${us}%"></i><i class="dr" style="left:${them}%"></i></div></div>`).join('')}</div>`;
function outsideFig() {
  const S = SECOND.sum, D = S.hard, bar = (who, k, sub, lv) => { const n = sum(lv); return `<div class="${who}"><p><b>${k}</b> <span>${sub}</span></p><div class="hbar" role="img" aria-label="${BANDS.map(l => `${WAY.t.band[l]}: ${PC(lv[l] / n)}`).join('. ')}">${BANDS.filter(l => lv[l]).map(l => `<i style="--c:var(--g${l});flex:${lv[l]}">${lv[l] / n > .07 ? `<u style="color:${onInk(l)}">${PC(lv[l] / n)}</u>` : ''}</i>`).join('')}</div><p class="hm"><b>${part100(who === 'ai' ? S.us[2] : S.them[2])}</b> of the time saved</p></div>`; };
  return `${mkey('t')}<div class="heroes">${bar('ai', 'Our judges', `copies of the AI that did the work, all ${fmt(S.lvl.n)} tasks`, S.lvl.us)}${bar('ot', 'AIs from other companies', `an estimate for the same tasks, from the ${fmt(S.n)} they judged${S.strong ? ', set to the level of stronger ones' : ''}`, S.lvl.bands)}</div>
  ${D ? `<h4>“No human effort needed”, everyday and demanding work</h4>${duel([['Everyday work', `estimated from ${plural(S.n, 'task')}`, 100 * S.lvl.us[5] / S.lvl.n, S.lvl.none], ['Demanding work', `estimated from ${plural(D.n, 'task')}`, D.all, D.none]], 'Our judges', 'AIs from other companies')}` : ''}
  <h4>“No human effort needed”, where our testers had found no mistake that matters</h4>${D ? '<p>Everyday work only.</p>' : ''}${duel(S.list.filter(x => x.n).map(x => [x.k, plural(x.n, 'task'), x.us[0], x.them[0]]), 'Our judges', 'AIs from other companies')}`;
}
/* the rest of it, to open: judge by judge, how it was done and how far to trust it */
function outsideMore(open) {
  const S = SECOND.sum, J = w => S.judges.filter(x => x.strong === w).map(x => [SECOND.j[x.j][0], `${SECOND.j[x.j][1]}, ${plural(x.n, 'task')}`, x.us, x.them[0]]), fig = (h, p, w) => `<div><h4>${h}</h4><p>${p}</p>${duel(J(w), 'Our judges, same tasks', 'This judge')}</div>`;
  return !S.more?.length ? '' : `<details class="more"${open ? ' open' : ''}><summary>How this second opinion was made, judge by judge</summary><div class="duels">${fig('“No human effort needed”, judge by judge', 'Everyday work. Chance decided which of the three saw which task.', false)}${S.strong ? fig('Stronger AIs, as a check', 'Everyday work. Each was asked about some of the same tasks.', true) : ''}</div><div class="cols">${S.more.map(([h, p]) => `<div><h4>${h}</h4><p>${p}</p></div>`).join('')}</div></details>`;
}
