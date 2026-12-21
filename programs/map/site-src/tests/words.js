// words like "undefined", "null" and "NaN" on a page can be a slip of the page's code, or words of the work itself ("the term is undefined"). odd(page, text, id, level) gives those that the data of the task do not have in the same surroundings. Used by crew.js and two.js
const ODD = /\b(undefined|NaN|null)\b|\[object/g, plain = s => s.replace(/[“”„"‘’`']/g, "'").replace(/\s+/g, ' ');
module.exports.odd = async (p, text, id, level) => {
  const t = plain(text), hits = [...t.matchAll(ODD)]; if (!hits.length) return [];
  const all = await p.evaluate(async ([id, l]) => { const o = [], walk = x => { if (typeof x === 'string') o.push(x); else if (x && typeof x === 'object') Object.values(x).forEach(walk); }; walk(await Promise.all([loadTask(id), loadSaid(id, l), loadCrew(id, l)])); return o; }, [id, level]), data = plain(all.join(' \n '));
  let rest = hits.filter(m => { const a = t.slice(Math.max(0, m.index - 9), m.index + m[0].length), b = t.slice(m.index, m.index + m[0].length + 9); return !data.includes(a) && !data.includes(b); });
  if (rest.length) { // the comparison of two files is kept in pieces ("-null", "+undefined; Rev J still misses it"), and on the page a piece stands next to others. A piece that is nothing but the word explains one word on the page
    const alone = {}, long = []; for (const s of all) { const x = plain(s.replace(/^[-+ ]/, '')).trim(), h = [...x.matchAll(ODD)]; if (!h.length) continue; if (x.length < h[0][0].length + 4) alone[h[0][0]] = (alone[h[0][0]] || 0) + 1; else for (const m of h) long.push([x, m.index]); }
    rest = rest.filter(m => !long.some(([x, k]) => { const at = m.index - k, from = Math.max(0, k - 30), to = Math.min(x.length, k + 30); return t.slice(at + from, at + to) === x.slice(from, to); }) && !(alone[m[0]]-- > 0)); }
  return rest.map(m => t.slice(Math.max(0, m.index - 40), m.index + m[0].length + 40));
};
