"""Раздел «Детям»: deti.html. Программы — только те, что есть на kosmo-museum.ru (education, master_classes).
Расписания и цен на сайте музея нет — помечено [уточнить]. Потом: header.py . и finish.py.
    python3 _tools/deti.py && python3 _tools/header.py . && python3 _tools/finish.py"""
import os
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
os.chdir(ROOT)
from bs4 import BeautifulSoup
LOGO = str(BeautifulSoup(open('index.html').read(), 'lxml').select_one('.kh').find('svg', attrs={'aria-label': 'Музей космонавтики'}))
ic = lambda k, s=22: f'<svg class="ki" width="{s}" height="{s}" aria-hidden="true"><use href="assets/icons.svg#i-{k}"/></svg>'

MK = [  # мастер-классы с kosmo-museum.ru/master_classes
    ('Создание ракеты 3D-ручкой', '7+', 'Рисуем в воздухе пластиком и собираем свою ракету.', '../app/g/stamps/23.webp'),
    ('Космическая живопись', '7+', 'Рисуем космос на холсте.', 'assets/art-planetarium.webp'),
    ('Индикатор невесомости', '7+', 'Делаем игрушку, с которой космонавты проверяют невесомость.', '../app/g/stamps/12.webp'),
    ('Багаж космонавта', '7+', 'Расписываем шоппер в космическом стиле.', '../app/g/stamps/14.webp'),
]
FAM = [  # для семьи
    ('Космическая ёлка: миссия «Новый год»', '6+ / 14–30 декабря', 'Приключение по экспозиции с роботами-собаками и абонемент на сладкий подарок.', 'sobytie.html?e=elka', 'kids'),
    ('Играй в Москву: Созвездие шифров', 'маршрут для семьи', 'Совместный маршрут Музея космонавтики и Музея криптографии.', 'soon.html?s=Созвездие шифров', 'route'),
    ('Квест «Гагарин. Дорога в космос»', 'для групп и лагерей', 'Знакомство с историей космонавтики в интерактивной форме.', 'soon.html?s=Гагарин. Дорога в космос', 'sputnik'),
    ('Марки в гиде «Музей в кармане»', 'в телефоне, бесплатно', 'Найдите экспонат в зале, наведите камеру на QR — и марка в альбоме.', '../app/', 'stamp'),
]
SCHOOL = [  # школам — с kosmo-museum.ru/education
    ('Учебный день в музее', 'уроки на экспозиции для классов'),
    ('Инженерная экскурсия «Мама, я технарь!»', 'для технических классов'),
    ('Космические и предпрофессиональные классы', 'посвящение, встречи «Мой наставник — космонавт»'),
    ('Трансляции запуска «Союза»', 'смотрим старт экипажа в музее'),
    ('«МИР»: музейная исследовательская работа', 'проекты школьников и защита в музее'),
    ('Олимпиада «Музеи. Парки. Усадьбы»', 'для дошкольников и школьников'),
    ('Шоу «Они среди нас»', 'научно-популярное шоу'),
    ('Посвящение в «Орлята России» и «Движение первых»', 'торжественные мероприятия на экспозиции'),
]
AGES = [('all', 'Всё'), ('fam', 'С семьёй'), ('mk', 'Мастер-классы 7+'), ('sch', 'Школам и классам')]

html = f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Детям — Музей космонавтики</title>
<style>
@font-face{{font-family:'Geist';src:url(assets/3c8deaf1f66bde6cd1bf48240be508ff.ttf) format('truetype');font-weight:100 900}}
@font-face{{font-family:'Geist Mono';src:url(assets/48b37551829e74e3acf3937d85c061c8.ttf) format('truetype');font-weight:100 900}}
@font-face{{font-family:'Plex';src:url(assets/1e89dc4cac31afab2ace3cdd911e2c84.ttf) format('truetype');font-weight:400}}
@font-face{{font-family:'W3SIP';src:url(../app/g/stamps/w3sip.woff2) format('woff2')}}
:root{{--bg:#101214;--p1:#16151A;--ln:#2A262C;--ln2:#3D3740;--ink:#E6DFE4;--mut:#8A8190;--sec:#A399A8;--acc:#FF4F36}}
*{{box-sizing:border-box}}html,body{{margin:0;background:var(--bg);color:var(--ink);font-family:Geist,system-ui,sans-serif;-webkit-font-smoothing:antialiased}}
a{{color:inherit;text-decoration:none}}img{{display:block;max-width:100%}}
.sp{{fill:#FF4F36;stroke:none}}.mr{{stroke:#FF4F36}}.ki{{fill:none;stroke:currentColor;stroke-width:1.5}}
.w{{padding:0 32px}}
.k{{font:400 10px 'Geist Mono';letter-spacing:.07em;text-transform:uppercase;color:var(--mut)}}
.bc{{font-size:13px;color:var(--mut);padding:18px 0 14px}}.bc a:hover{{color:var(--ink)}}
.btn-p{{display:inline-flex;align-items:center;gap:10px;height:48px;padding:0 20px;background:var(--ink);color:#101214;font:500 15px Geist}}.btn-p:hover{{background:#fff}}
.lnk{{font:500 14px Geist;border-bottom:1px solid var(--ln2);padding-bottom:2px}}.lnk:hover{{border-color:var(--ink)}}
/* герой */
.hero{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:14px;padding:14px;background:var(--p1);border:1px solid var(--ln);min-height:clamp(420px,58vh,540px)}}
.hero-l{{display:flex;flex-direction:column;padding:14px 22px 6px 18px}}
.hero h1{{font:300 clamp(64px,8vw,128px)/.86 Geist;letter-spacing:-.065em;margin:10px 0 0}}
.hero p{{font-size:17px;line-height:1.5;color:var(--sec);max-width:460px;margin:22px 0 0}}
.ages{{margin-top:auto;display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid var(--ln)}}
.ages div{{padding:12px 16px 0 0;margin-right:16px;border-right:1px solid var(--ln)}}.ages div:last-child{{border:0}}
.ages b{{display:block;font:300 34px/1 Geist;letter-spacing:-.04em;margin-top:6px}}.ages span{{font-size:13px;color:var(--sec)}}
.hero-r{{position:relative;overflow:hidden;background:#07080A;border:1px solid #232027;display:grid;place-items:center}}
.hero-r>img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.55}}
.album{{position:relative;display:grid;grid-template-columns:repeat(3,1fr);gap:10px;transform:rotate(-2deg);width:62%;margin-bottom:70px}}
.st{{aspect-ratio:3/4;padding:7px;background:#EFE8DA;-webkit-mask:radial-gradient(circle at 4px 4px,#0000 2.6px,#000 3.1px) -4px -4px/8px 8px,linear-gradient(#000 0 0) content-box;-webkit-mask-composite:source-over;mask:radial-gradient(circle at 4px 4px,#0000 2.6px,#000 3.1px) -4px -4px/8px 8px,linear-gradient(#000 0 0) content-box;mask-composite:add;position:relative}}
.st img{{width:100%;height:100%;object-fit:cover}}.st.e{{background:#2A262C}}.st.e::after{{content:"?";position:absolute;inset:7px;display:grid;place-items:center;background:#16151A;color:#5E5764;font:300 34px Geist}}
.st:nth-child(2){{transform:translateY(-14px) rotate(3deg)}}.st:nth-child(4){{transform:rotate(-3deg)}}.st:nth-child(6){{transform:translateY(10px) rotate(2deg)}}
.album-c{{position:absolute;left:0;bottom:0;right:0;padding:14px 18px;background:#0B0C0E;border-top:1px solid #232027;display:flex;justify-content:space-between;align-items:flex-end;gap:12px}}
.album-c b{{font:400 18px/1.2 Geist}}.album-c span{{font-size:13px;color:var(--sec)}}
/* вкладки */
.tabs{{display:flex;gap:22px;border-bottom:1px solid var(--ln);margin:40px 0 0;overflow-x:auto;scrollbar-width:none}}
.tabs button{{background:none;border:0;border-bottom:2px solid transparent;color:var(--mut);font:400 15px Geist;padding:0 0 12px;margin-bottom:-1px;cursor:pointer;white-space:nowrap}}
.tabs button:hover{{color:var(--ink)}}.tabs button.on{{color:var(--ink);border-color:var(--ink)}}
section.b{{padding-top:56px}}section.b[hidden]{{display:none}}
.bh{{display:flex;align-items:flex-end;gap:20px;flex-wrap:wrap;margin-bottom:18px}}.bh h2{{font:300 clamp(36px,3.6vw,52px)/.95 Geist;letter-spacing:-.045em;margin:0}}.bh p{{margin:0;color:var(--sec);font-size:15px;max-width:520px}}.bh .lnk{{margin-left:auto}}
/* мастер-классы */
.mk{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}}
.mk a{{background:var(--p1);border:1px solid var(--ln);padding:12px;display:flex;flex-direction:column;gap:12px;transition:border-color .2s}}.mk a:hover{{border-color:#5E5764}}
.mk .ph{{aspect-ratio:4/3;overflow:hidden;background:#07080A}}.mk .ph img{{width:100%;height:100%;object-fit:cover;transition:transform 1s cubic-bezier(.16,1,.3,1)}}.mk a:hover .ph img{{transform:scale(1.05)}}
.mk b{{font:400 19px/1.2 Geist;letter-spacing:-.01em}}.mk p{{margin:0;font-size:13.5px;color:var(--sec);line-height:1.45}}
.mk .m{{display:flex;justify-content:space-between;border-top:1px solid var(--ln);padding-top:10px;margin-top:auto;font-size:13px;color:var(--sec)}}
.note{{font-size:13px;color:var(--mut);margin-top:12px}}
/* семья */
.fam{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:1px solid var(--ln)}}
.fam a{{padding:20px 22px 22px 0;margin-right:22px;border-right:1px solid var(--ln);display:flex;flex-direction:column;gap:10px}}.fam a:last-child{{border:0;margin:0}}
.fam b{{font:400 20px/1.2 Geist;letter-spacing:-.015em}}.fam p{{margin:0;font-size:14px;color:var(--sec);line-height:1.45;flex:1}}.fam a:hover b{{text-decoration:underline;text-underline-offset:4px}}
.fam .go{{font-size:13px;color:var(--mut)}}
/* школам */
.sch{{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,4fr);gap:40px;align-items:start}}
.rows a{{display:grid;grid-template-columns:36px 1fr auto;gap:12px;align-items:baseline;padding:15px 0;border-bottom:1px solid var(--ln)}}.rows a:first-child{{border-top:1px solid var(--ln)}}
.rows i{{font:400 11px 'Geist Mono';font-style:normal;color:var(--mut)}}.rows b{{font:400 18px/1.25 Geist}}.rows span{{display:block;font-size:13.5px;color:var(--sec);margin-top:3px}}.rows em{{font-style:normal;color:var(--mut);transition:transform .2s}}.rows a:hover em{{transform:translateX(4px);color:var(--ink)}}
.paper{{background:#F2EDE3;color:#2B2520;padding:22px 22px 22px 42px;position:relative}}.paper::before{{content:"";position:absolute;left:24px;top:0;bottom:0;width:1px;background:#C2412D}}
.paper .k{{color:#C2412D;font-family:Plex}}.paper b{{display:block;font:400 22px/1.2 Geist;margin:8px 0 10px}}.paper p{{font:400 14px/1.55 Plex;margin:0 0 10px}}.paper a{{border-bottom:1px solid #C2412D}}
/* доступно всем */
.acc{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:14px;padding:14px;background:var(--p1);border:1px solid var(--ln)}}
.acc .tx{{padding:12px 18px}}.acc b{{font:300 40px/1 Geist;letter-spacing:-.04em}}.acc p{{color:var(--sec);font-size:15px;line-height:1.55}}
.acc .ph{{height:320px;background:#07080A;overflow:hidden}}.acc .ph img{{width:100%;height:100%;object-fit:cover}}
.foot{{padding:56px 0 64px;display:flex;gap:28px;flex-wrap:wrap;color:var(--sec);font-size:14px}}
@media (max-width:760px){{
 .w{{padding:0 16px}}.hero{{grid-template-columns:1fr;padding:8px;gap:8px}}.hero-l{{padding:10px 8px}}.hero h1{{font-size:64px}}.hero p{{font-size:15px}}
 .hero-r{{order:-1;height:300px}}.ages{{margin-top:20px}}.ages b{{font-size:26px}}
 .mk,.fam{{grid-template-columns:1fr 1fr}}.fam a{{border-right:0;margin:0;border-bottom:1px solid var(--ln);padding:16px 0}}.fam{{grid-template-columns:1fr}}
 .sch,.acc{{grid-template-columns:1fr}}.bh .lnk{{margin-left:0}}section.b{{padding-top:40px}}
}}
@media (max-width:340px){{.mk{{grid-template-columns:1fr}}}}
</style></head><body>
<div class="kh">{LOGO}</div>
<main class="w">
 <nav class="bc"><a href="index.html">Главная</a> / Детям</nav>
 <section class="hero">
  <div class="hero-l"><span class="k">Детям и семьям</span><h1>Детям</h1>
   <p>Мастер-классы, семейные маршруты и занятия для классов. Здесь можно потрогать макеты, собрать свою ракету и получить марку за каждый найденный экспонат.</p>
   <div class="ages"><div><span>Новогодняя программа</span><b>6+</b></div><div><span>Мастер-классы</span><b>7+</b></div><div><span>Программ для школ</span><b>{len(SCHOOL)}</b></div></div></div>
  <a class="hero-r" href="../app/"><img src="assets/art-elka.webp" alt="">
   <div class="album">{''.join(f'<div class="st"><img src="../app/g/stamps/{i}.webp" alt=""></div>' for i in (10, 12, 22, 14))}<div class="st e"></div><div class="st e"></div></div>
   <div class="album-c"><div><b>Собери марки в&nbsp;гиде</b><br><span>Каждый экспонат с&nbsp;QR — марка в&nbsp;альбоме</span></div><span class="lnk">Открыть гид →</span></div></a>
 </section>
 <div class="tabs" role="tablist">{''.join(f'<button class="{"on" if k == "all" else ""}" data-f="{k}">{t}</button>' for k, t in AGES)}</div>

 <section class="b" data-g="fam"><div class="bh"><h2>С семьёй</h2><p>Можно прийти в&nbsp;любой день, кроме понедельника.</p></div>
  <div class="fam">{''.join(f'<a href="{h}">{ic(i, 26)}<span class="k">{m}</span><b>{t}</b><p>{d}</p><span class="go">Подробнее →</span></a>' for t, m, d, h, i in FAM)}</div></section>

 <section class="b" data-g="mk"><div class="bh"><h2>Мастер-классы</h2><p>Ведут аниматоры музея. Для детей от&nbsp;7&nbsp;лет.</p><a class="lnk" href="tickets.html">Записаться →</a></div>
  <div class="mk">{''.join(f'<a href="tickets.html"><div class="ph"><img src="{img}" alt="" loading="lazy"></div><b>{t}</b><p>{d}</p><div class="m"><span>{a}</span><span>[дата и&nbsp;цена — уточнить]</span></div></a>' for t, a, d, img in MK)}</div>
  <p class="note">Список — с&nbsp;сайта музея. Картинки временные: нужны фото с&nbsp;мастер-классов.</p></section>

 <section class="b" data-g="sch"><div class="bh"><h2>Школам и&nbsp;классам</h2><p>Уроки на&nbsp;экспозиции, космические классы, исследовательские работы.</p><a class="lnk" href="education.html">Все программы →</a></div>
  <div class="sch"><div class="rows">{''.join(f'<a href="education.html"><i>{i+1:02d}</i><div><b>{t}</b><span>{d}</span></div><em>→</em></a>' for i, (t, d) in enumerate(SCHOOL))}</div>
   <aside class="paper"><span class="k">Как записать класс</span><b>Бронирование экскурсий</b>
    <p>+7 499 750-23-00, добавочный 1017 — заказ и&nbsp;бронирование экскурсий.</p><p>Образовательные программы — добавочный 1170.</p>
    <p><a href="mailto:museikosmonavtiki@culture.mos.ru">museikosmonavtiki@culture.mos.ru</a></p></aside></div></section>

 <section class="b" data-g="fam sch"><div class="acc"><div class="tx"><span class="k">Доступно всем</span><br><br><b>Увидеть космос на&nbsp;Земле</b>
   <p>Занятие для незрячих и слабовидящих детей: макеты можно разобрать и&nbsp;изучить на&nbsp;ощупь каждую деталь.</p><a class="lnk" href="visit.html">Доступная среда →</a></div>
   <div class="ph"><img src="../app/g/stamps/10.webp" alt="" loading="lazy"></div></div></section>

 <div class="foot"><span>Музей космонавтики / Проспект Мира, 111 / м.&nbsp;ВДНХ</span><a class="lnk" href="visit.html">Как добраться →</a><a class="lnk" href="tickets.html">Билеты →</a></div>
</main>
<script>
(function(){{var t=document.querySelectorAll('.tabs button'),s=document.querySelectorAll('section.b');
t.forEach(function(b){{b.onclick=function(){{t.forEach(function(x){{x.classList.toggle('on',x===b)}});var f=b.dataset.f;
s.forEach(function(x){{x.hidden=!(f==='all'||x.dataset.g.split(' ').indexOf(f)>=0)}});}}}});}})();
</script>
</body></html>'''
open('deti.html', 'w').write(html)
print('deti.html', len(html))
