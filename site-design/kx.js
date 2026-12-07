/* Интерактив для статичных слепков концепта.
   Слепки сняты с макетов Claude Design: состояние (выбранная вкладка, счётчики, раскрытые ответы)
   там было в коде компонента, а в слепке осталось только нарисованное. Этот файл возвращает
   основное поведение без сборщика и без зависимостей.
   Данные страниц (FAQ, карта) — в window.KX, их кладёт _tools/interact.py. */
(() => {
  const KX = window.KX || {};
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));
  const inChrome = (el) => el.closest('.kh, .kh-full');
  const txt = (el) => (el.textContent || '').replace(/\s+/g, ' ').trim();

  /* ---------- 1. Группы кнопок с aria-pressed: вкладки, чипсы, даты, типы билета ---------- */
  // перенос оформления «активный/неактивный» с образца на кнопку, по порядку вложенных элементов
  const look = (btn, tpl) => {
    btn.style.cssText = tpl.style.cssText;
    const a = $$('*', btn), b = $$('*', tpl);
    a.forEach((el, i) => { const t = b[i]; if (t && t.tagName === el.tagName && t.getAttribute('style') !== null) el.style.cssText = t.style.cssText; });
  };
  const groups = new Map();
  $$('button[aria-pressed]').forEach(b => { if (inChrome(b) || b.closest('.cx-bar')) return; const p = b.parentElement; if (!groups.has(p)) groups.set(p, []); groups.get(p).push(b); });
  groups.forEach((btns) => {
    if (btns.length < 2) return;
    const on = btns.find(b => b.getAttribute('aria-pressed') === 'true'), off = btns.find(b => b.getAttribute('aria-pressed') !== 'true');
    if (!on || !off) return;
    const tplOn = on.cloneNode(true), tplOff = off.cloneNode(true);
    const multi = btns.filter(b => b.getAttribute('aria-pressed') === 'true').length > 1 || btns.some(b => /[✓]/.test(b.textContent)) ;
    btns.forEach(b => b.addEventListener('click', () => {
      if (multi) { const v = b.getAttribute('aria-pressed') !== 'true'; b.setAttribute('aria-pressed', String(v)); look(b, v ? tplOn : tplOff);
        const ck = $$('span, i', b).find(s => /✓/.test(s.textContent)); if (ck) ck.style.visibility = v ? 'visible' : 'hidden'; }
      else { btns.forEach(o => { o.setAttribute('aria-pressed', String(o === b)); look(o, o === b ? tplOn : tplOff); }); }
      filterFor(btns, b);
      document.dispatchEvent(new CustomEvent('kx:change'));
    }));
  });

  // фильтрация списка под группой чипсов: ищем карточки, где встречается слово чипса
  const STEM = (s) => s.toLowerCase().replace(/[^а-яёa-z]/g, '').slice(0, 5);
  function filterFor(btns, b) {
    const label = txt(b).replace(/\d+$/, '').trim();
    // фильтруем только «словесные» чипсы: Все / Выставки / Детям… (не даты, не карточки-варианты)
    if (!label || btns.length < 3 || btns.some(x => /\d/.test(txt(x).replace(/\s\d+$/, '')) || txt(x).length > 24)) return;
    const box = btns[0].parentElement;
    // ближайший следующий блок с однотипными карточками
    let scope = box.closest('section') || box.parentElement, list = null;
    for (let s = scope; s && !list; s = s.nextElementSibling || (s.parentElement && s.parentElement.nextElementSibling)) {
      const cands = $$('a, article, button', s).filter(x => !btns.includes(x) && !x.hasAttribute('aria-pressed') && txt(x).length > 20 && !inChrome(x) && !x.closest('.d-only, .m-only') === !box.closest('.d-only, .m-only'));
      if (cands.length >= 3) list = cands.filter(x => !cands.some(y => y !== x && y.contains(x)));
      if (s.tagName === 'FOOTER') break;
    }
    if (!list) return;
    const all = /^(все|всё)/i.test(label), st = STEM(label);
    let shown = 0;
    list.forEach(x => { const ok = all || STEM(txt(x)).length && txt(x).toLowerCase().replace(/[^а-яёa-z ]/g, '').split(' ').some(w => w.startsWith(st)); x.style.display = ok ? '' : 'none'; if (ok) shown++; });
    let empty = list[0].parentElement.querySelector('.kx-empty');
    if (!shown) { if (!empty) { empty = document.createElement('p'); empty.className = 'kx-empty'; empty.style.cssText = "font:400 16px 'Geist';color:#8A8190;padding:24px 0"; list[0].parentElement.appendChild(empty); }
      empty.textContent = 'В этой подборке пока ничего нет — загляните во «Все».'; empty.style.display = ''; }
    else if (empty) empty.style.display = 'none';
  }

  /* ---------- 2. Счётчики «− 1 +» ---------- */
  const num = (el) => parseInt((el.textContent || '').replace(/\D/g, ''), 10) || 0;
  $$('button').forEach(b => {
    const t = txt(b); if (!(t === '+' || t === '−' || t === '–' || t === '-') || inChrome(b)) return;
    if (b.closest('[aria-expanded]') || b.hasAttribute('aria-expanded')) return;
    b.addEventListener('click', () => {
      const row = b.parentElement; const val = Array.from(row.children).find(c => c !== b && c.tagName !== 'BUTTON' && /^\d+$/.test(txt(c)));
      if (!val) return; const n = Math.max(0, Math.min(20, num(val) + (t === '+' ? 1 : -1))); val.textContent = n;
      document.dispatchEvent(new CustomEvent('kx:change'));
    });
  });

  /* ---------- 3. Билеты: состав, итог и дата пересчитываются ---------- */
  if ($$('button[aria-label^="Добавить:"]').length || /Билеты/.test(document.title)) {
    const leafs = (root) => $$('*', root).filter(e => !e.children.length);
    const recalc = () => {
      [false, true].forEach(mob => {
        const scope = mob ? document.querySelector('.m-only') : document.body; if (!scope) return;
        const own = (e) => mob || !e.closest('.m-only');
        const $s = (sel) => $$(sel, scope).filter(own), leafsS = () => leafs(scope).filter(own);
        let sum = 0, people = 0; const cats = {};
        let pluses = $s('button[aria-label^="Добавить:"]'); if (!pluses.length) pluses = $s('button').filter(b => txt(b) === '+');
        pluses.forEach(plus => {
          let rr = plus.parentElement; while (rr && !/[А-Яа-я]/.test(txt(rr))) rr = rr.parentElement;
          const name = plus.hasAttribute('aria-label') ? plus.getAttribute('aria-label').replace('Добавить: ', '') : (rr ? (leafs(rr).find(x => /[А-Яа-я]/.test(txt(x))) || {}).textContent || '' : '').trim();
          const v = Array.from(plus.parentElement.children).find(c => /^\d+$/.test(txt(c)));
          let row = plus.parentElement; while (row && !/₽|Бесплатно/.test(txt(row))) row = row.parentElement;
          const pm = row && txt(row).match(/(\d[\d\s\u00a0]*)\s*₽/); const price = pm ? parseInt(pm[1].replace(/\D/g, ''), 10) : 0;
          const n = v ? num(v) : 0; people += n; sum += n * price; cats[name] = { n, price };
        });
        // строки состава «Взрослый × 1 … 500 ₽»: обновляем, недостающие клонируем с первой
        const lines = leafsS().filter(e => / × \d+$/.test(txt(e)));
        if (lines.length) {
          const rowOf = (e) => { let r = e; while (r.parentElement && !/₽/.test(txt(r))) r = r.parentElement; return r; };
          const tpl = rowOf(lines[0]), box = tpl.parentElement;
          Object.entries(cats).forEach(([name, c]) => {
            let line = lines.find(e => txt(e).startsWith(name + ' ×'));
            if (!line) { const r = tpl.cloneNode(true); delete r.dataset.kxD; box.insertBefore(r, rowOf(lines[lines.length - 1]).nextSibling); line = leafs(r).find(e => / × \d+$/.test(txt(e))); lines.push(line); }
            line.textContent = name + ' × ' + c.n; const row = rowOf(line);
            const pr = leafs(row).find(x => x !== line && /₽$/.test(txt(x))); if (pr) pr.textContent = (c.n * c.price).toLocaleString('ru-RU') + ' ₽';
            if (row.dataset.kxD === undefined) row.dataset.kxD = row.style.display || '';
            row.style.display = c.n ? row.dataset.kxD : 'none'; });
        }
        // итог: крупная цена или строка «Входные/Итого», не внутри строк счётчиков
        leafsS().filter(e => /^\d[\d\s\u00a0]*₽$/.test(txt(e))).forEach(e => {
          if (e.closest('button')) return; const p2 = e.parentElement && e.parentElement.parentElement;
          if (p2 && Array.from(p2.querySelectorAll('button')).some(b => txt(b) === '+')) return;
          const label = txt(e.parentElement.parentElement || e.parentElement); if (/ × \d/.test(txt(e.parentElement))) return;
          if (/Входные|Итого|итог/i.test(label) || parseFloat(getComputedStyle(e).fontSize) >= 22) e.textContent = sum.toLocaleString('ru-RU') + ' ₽'; });
        leafsS().filter(e => /\/\s*\d+\s*человек/.test(txt(e))).forEach(e => { e.textContent = e.textContent.replace(/\d+\s*человек\S*/, people + ' человек'); });
        const day = $s('button[aria-pressed="true"]').find(b => /^(Сегодня|Завтра|Пн|Вт|Ср|Чт|Пт|Сб|Вс)(?=\s)/.test(txt(b)));
        if (day) { const d = txt(day).split(' ')[1];
          leafsS().filter(e => /^\s*\d{1,2}\s+дек/.test(e.textContent)).forEach(e => { e.textContent = e.textContent.replace(/^\s*\d{1,2}/, d); }); }
      });
    };
    document.addEventListener('kx:change', recalc); recalc();
  }

  /* ---------- 4. Вопросы-ответы: раскрываются по одному ---------- */
  const qs = $$('button[aria-expanded]').filter(b => !inChrome(b));
  if (qs.length && KX.faq) {
    const openBtn = qs.find(b => b.getAttribute('aria-expanded') === 'true');
    const tplA = openBtn && openBtn.nextElementSibling ? openBtn.nextElementSibling.cloneNode(true) : null;
    const sign = (b, open) => { const s = $$('span', b).reverse().find(x => /^[+−]$/.test(txt(x))); if (s) s.textContent = open ? '−' : '+'; };
    const ans = (b) => { const q = txt(b).replace(/[+−]$/, '').trim(); const hit = KX.faq.find(([qq]) => q.startsWith(qq.trim().slice(0, 18))); return hit ? hit[1] : null; };
    qs.forEach(b => b.addEventListener('click', () => {
      const willOpen = b.getAttribute('aria-expanded') !== 'true';
      qs.forEach(o => { o.setAttribute('aria-expanded', 'false'); sign(o, false); const n = o.nextElementSibling; if (n && n.dataset.kxA !== undefined || (n && o === openBtn)) n.remove(); });
      if (willOpen && tplA) { const a = tplA.cloneNode(true); a.dataset.kxA = ''; const leaf = $$('*', a).filter(x => !x.children.length).sort((x, y) => txt(y).length - txt(x).length)[0] || a;
        const t = ans(b); if (t) leaf.textContent = t; b.after(a); b.setAttribute('aria-expanded', 'true'); sign(b, true); }
    }));
  }

  /* ---------- 5. Карта: переключение этажей ---------- */
  if (KX.map) {
    const fl = $$('button[aria-pressed]').filter(b => /^Этаж [01]$/.test(txt(b)));
    const img = document.querySelector('img[alt^="3D-карта этажа"]');
    const pins = $$('button[style*="border-radius: 50%"][style*="left:"]').filter(p => p.style.left.endsWith('%'));
    const halls = $$('button').filter(b => KX.map.halls.upper.concat(KX.map.halls.lower).some(h => txt(b).startsWith(h[0])));
    const cards = $$('button[aria-label]').filter(b => b.getAttribute('style') && b.getAttribute('style').includes('aspect-ratio'));
    const pinTpl = pins[0] && pins[0].cloneNode(true), hallTpl = halls[0] && halls[0].cloneNode(true), cardTpl = cards[0] && cards[0].cloneNode(true);
    const pinBox = pins[0] && pins[0].parentElement, hallBox = halls[0] && halls[0].parentElement, cardBox = cards[0] && cards[0].parentElement;
    const set = (floor) => {
      if (img) img.src = KX.map.img[floor];
      if (pinBox && pinTpl) { $$(':scope > button', pinBox).filter(p => p.style.left.endsWith('%')).forEach(p => p.remove());
        KX.map.ex.filter(e => e.floor === floor && KX.map.pos[e.id]).forEach((e, i) => { const p = pinTpl.cloneNode(true); p.style.left = KX.map.pos[e.id][0] + '%'; p.style.top = KX.map.pos[e.id][1] + '%';
          p.setAttribute('aria-label', e.name); p.title = e.name; if (p.textContent.trim()) p.textContent = i + 1; pinBox.appendChild(p); }); }
      if (hallBox && hallTpl) { $$(':scope > button', hallBox).forEach(b => b.remove());
        KX.map.halls[floor].forEach(([n, c]) => { const b = hallTpl.cloneNode(true); const leaves = $$('*', b).filter(x => !x.children.length && txt(x)); if (leaves[0]) leaves[0].textContent = n; if (leaves[1]) leaves[1].textContent = c; hallBox.appendChild(b); }); }
      if (cardBox && cardTpl) { $$(':scope > button[aria-label]', cardBox).forEach(b => b.remove());
        KX.map.ex.filter(e => e.floor === floor).forEach(e => { const b = cardTpl.cloneNode(true); b.setAttribute('aria-label', e.name); const im = b.querySelector('img');
          if (im) { if (e.img) im.src = e.img; else im.remove(); } const leaves = $$('*', b).filter(x => !x.children.length && txt(x)); if (leaves.length) leaves[leaves.length - 1].textContent = e.name; cardBox.appendChild(b); }); }
      $$('*').filter(e => !e.children.length && /^Этаж [01] \/ \d+ зон/.test(txt(e))).forEach(e => { const z = KX.map.halls[floor].length, x = KX.map.ex.filter(q => q.floor === floor).length; e.textContent = 'Этаж ' + (floor === 'upper' ? 1 : 0) + ' / ' + z + ' зон / ' + x + ' экспонатов'; });
    };
    fl.forEach(b => b.addEventListener('click', () => set(txt(b) === 'Этаж 1' ? 'upper' : 'lower')));
  }

  /* ---------- 6. Стрелки галерей и «показать ещё» ---------- */
  $$('button').forEach(b => {
    const t = txt(b); if (inChrome(b) || !/^[←→‹›]$/.test(t)) return;
    b.addEventListener('click', () => { let p = b.parentElement, sc = null;
      for (let i = 0; i < 5 && p && !sc; i++, p = p.parentElement) sc = $$('*', p).find(x => /(auto|scroll)/.test(getComputedStyle(x).overflowX) && x.scrollWidth > x.clientWidth + 8);
      if (sc) sc.scrollBy({ left: (/[→›]/.test(t) ? 1 : -1) * sc.clientWidth * 0.8, behavior: 'smooth' }); });
  });

  /* ---------- 7. Корзина, запись, отправка — демо-отклик ---------- */
  $$('button').forEach(b => {
    const t = txt(b).toLowerCase(); if (inChrome(b)) return;
    if (t === 'в корзину') b.addEventListener('click', () => { const on = b.dataset.kxIn !== '1'; b.dataset.kxIn = on ? '1' : '0'; b.textContent = on ? 'В корзине ✓' : 'В корзину'; b.style.color = on ? '#FF4F36' : ''; });
    else if (/^(отправить|записаться|зарегистрироваться|отправить заявку|забронировать)/.test(t)) b.addEventListener('click', () => { b.dataset.kxT = b.dataset.kxT || b.textContent; b.textContent = 'Готово — это демо, заявка не уходит'; setTimeout(() => b.textContent = b.dataset.kxT, 2600); });
    else if (/^показать ещё/.test(t)) b.addEventListener('click', () => { b.textContent = 'Это все записи в макете'; });
  });

  /* ---------- 8. Плеер аудиогида: play/pause без звука ---------- */
  $$('button[aria-label*="Слушать"], button[aria-label*="Воспроизвести"], button[aria-label*="Пауза"]').forEach(b => b.addEventListener('click', () => {
    const p = b.getAttribute('aria-label').includes('Пауза'); b.setAttribute('aria-label', p ? 'Воспроизвести' : 'Пауза');
    const s = b.querySelector('svg'); if (s) s.style.opacity = p ? '1' : '.55'; }));
})();

/* ---------- Версия для слабовидящих: крупнее, контрастнее, без анимаций. Запоминается в браузере ---------- */
(() => {
  const css = `html.a11y{font-size:118%}
html.a11y body{zoom:var(--a11y-z,1.15)}
html.a11y *{animation:none!important;transition:none!important;text-shadow:none!important}
html.a11y body, html.a11y [style*="color"]{color:#FFFFFF!important}
html.a11y [style*="rgb(138, 129, 144)"], html.a11y [style*="rgb(163, 153, 168)"], html.a11y [style*="rgb(107, 98, 112)"], html.a11y .kb-k, html.a11y .cx-k{color:#F2F2F2!important}
html.a11y a{text-decoration:underline!important;text-underline-offset:3px}
html.a11y :focus-visible{outline:3px solid #FFD400!important;outline-offset:3px}
html.a11y img{filter:none!important}
html.a11y [aria-hidden="true"][style*="position: absolute"]{display:none!important}
.a11y-bar{position:fixed;left:16px;bottom:16px;z-index:90;display:flex;gap:6px;align-items:center;padding:8px;border-radius:6px;background:#000;border:2px solid #FFD400;font:500 15px Geist,system-ui,sans-serif;color:#fff}
.a11y-bar button{min-width:44px;height:44px;padding:0 12px;border:1px solid #fff;border-radius:4px;background:#000;color:#fff;font:inherit;cursor:pointer}
.a11y-bar button[aria-pressed=true]{background:#FFD400;color:#000}`;
  const st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
  let bar = null;
  const setZ = (z) => { document.documentElement.style.setProperty('--a11y-z', z); try { localStorage.setItem('kmA11yZ', z); } catch (e) {} if (bar) bar.querySelectorAll('[data-z]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.z === z))); };
  const on = (v) => {
    document.documentElement.classList.toggle('a11y', v); try { localStorage.setItem('kmA11y', v ? '1' : ''); } catch (e) {}
    if (v && !bar) { bar = document.createElement('div'); bar.className = 'a11y-bar'; bar.setAttribute('role', 'region'); bar.setAttribute('aria-label', 'Настройки версии для слабовидящих');
      bar.innerHTML = '<span style="padding:0 6px">Шрифт</span><button type="button" data-z="1.15">А</button><button type="button" data-z="1.35" style="font-size:18px">А</button><button type="button" data-z="1.6" style="font-size:22px">А</button><button type="button" data-off>Обычная версия</button>';
      bar.addEventListener('click', ev => { const b = ev.target.closest('button'); if (!b) return; if (b.dataset.z) setZ(b.dataset.z); if (b.hasAttribute('data-off')) on(false); });
      document.body.appendChild(bar); let z = '1.15'; try { z = localStorage.getItem('kmA11yZ') || z; } catch (e) {} setZ(z); }
    if (bar) bar.style.display = v ? '' : 'none';
  };
  document.addEventListener('click', ev => { const a = ev.target.closest('a, button'); if (!a || a.closest('.a11y-bar')) return;
    if (/слабовидящих/i.test(a.textContent)) { ev.preventDefault(); on(!document.documentElement.classList.contains('a11y')); window.scrollTo({ top: 0 }); } });
  try { if (localStorage.getItem('kmA11y') === '1') on(true); } catch (e) {}
})();
