/* Общая база контента сайта и приложения «Музей в кармане».
   Экспонаты, залы, цифры и факты — из site/data/exhibits.json; правки из админки — поверх, из app/content.json
   (тот же файл, что читает приложение). Картинки — из app/: кадр «марки» (g/stamps/<id>.webp) и аватарка (thumbs/gen/<id>.webp).
   Использование:  KBASE.load().then(db => …)  */
(() => {
  const ROOT = (() => { const s = document.currentScript && document.currentScript.src; return s ? s.replace(/site-design\/kbase\.js.*$/, '') : '../'; })();
  const nb = (s) => String(s || '').replace(/ · /g, ' / ').replace(/(^|[\s(«])([А-Яа-яЁёA-Za-z]{1,3}) /g, '$1$2 ').replace(/ —/g, ' —');
  const FLOOR = { upper: 'Этаж 1', lower: 'Этаж 0' };
  // страницы-лонгриды, которые нарисованы отдельно
  const LONG = { 12: 'exhibit-vostok.html', 10: 'exhibit-sputnik.html' };
  let cache = null;
  async function load() {
    if (cache) return cache;
    const get = (u) => fetch(ROOT + u, { cache: 'no-cache' }).then(r => r.ok ? r.json() : null).catch(() => null);
    const [base, kc] = await Promise.all([get('site/data/exhibits.json'), get('app/content.json')]);
    if (!base) throw new Error('Нет базы экспонатов');
    const over = {}; ((kc && kc.exhibits) || []).forEach(e => { over[e.id] = e; });
    const hallOf = {}; (base.mex || []).forEach(m => { hallOf[m.id] = m.hall; });
    const halls = {}; Object.entries(base.halls || {}).forEach(([k, h], i) => { halls[k] = { key: k, n: i + 1, name: nb(h.name), desc: nb(h.desc), floor: FLOOR[h.floor] || '', color: h.color || '#8A8190', items: [] }; });
    const ex = base.exhibits.map(e0 => {
      const e = Object.assign({}, e0, over[e0.id] || {}), info = (base.info || {})[e.id] || {};
      const hk = hallOf[e.id] || '';
      const it = {
        id: e.id, inv: e.inv, title: nb(e.title), short: nb(e.short), desc: nb(e.desc), dog: nb(e.dog),
        hall: hk, hallName: halls[hk] ? halls[hk].name : nb(String(e.hall || '').replace(/^Зал \d+ · /, '')), floor: halls[hk] ? halls[hk].floor : '',
        nums: info.nums || [], sum: nb(info.sum || ''), facts: (info.facts || []).map(nb),
        stamp: e.stamp ? (/^https?:/.test(e.stamp) ? e.stamp : ROOT + e.stamp) : ROOT + 'app/g/stamps/' + e.id + '.webp',
        thumb: e.thumb ? (/^https?:/.test(e.thumb) ? e.thumb : ROOT + e.thumb) : ROOT + 'app/thumbs/gen/' + e.id + '.webp',
        photos: (e.photos || []).map(p => ROOT + 'app/' + p),
        long: LONG[e.id] || '', guide: ROOT + 'app/?ex=' + e.id,
        url: 'exhibit.html?id=' + e.id };
      if (halls[hk]) halls[hk].items.push(it);
      return it;
    });
    cache = { ex, halls, byId: Object.fromEntries(ex.map(e => [String(e.id), e])), contacts: (kc && kc.contacts) || {} };
    return cache;
  }
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  window.KBASE = { load, esc, nb };
})();
