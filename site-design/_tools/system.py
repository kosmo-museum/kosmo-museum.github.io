"""Страница визуальной системы сайта и гида: site-design/system.html (адаптивная, не слепок).
Картинки — живые снимки главной из assets/system/ (переснять: python3 /tmp/cap.py, см. README в шапке файла).
python3 _tools/system.py"""
import os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
os.chdir(ROOT)
NB = ' '

def nb(t):
    t = re.sub(r'(?<![\wА-Яа-яЁё])([А-Яа-яЁёA-Za-z]{1,2}) ', lambda m: m.group(1) + NB, t)
    return t.replace(' — ', NB + '— ')

ICONS = re.findall(r'id="i-([a-z-]+)"', open('assets/icons.svg').read())
FONTS = ''.join(re.findall(r'@font-face\{[^}]*\}', open('index.html').read())[:4])

def ic(n, cls='ic'):
    return f'<svg class="{cls}" aria-hidden="true"><use href="assets/icons.svg#i-{n}"/></svg>'

def sec(n, title, lead, body, cls=''):
    return (f'<section class="s {cls}" id="s{n}"><header class="ch"><span class="n">{n:02d}</span>'
            f'<h2>{nb(title)}</h2><p>{nb(lead)}</p></header>{body}</section>')

SW = [('#101214', 'Космос', 'фон страницы'), ('#16151A', 'Борт', 'карточки, подложки'), ('#1A181E', 'Лента', 'глава на подложке'),
      ('#4A4350', 'Линия', 'шапки глав, разделители'), ('#8A8190', 'Пыль', 'подписи'), ('#A399A8', 'Туман', 'вторичный текст'),
      ('#E6DFE4', 'Лунный', 'основной текст, светлая кнопка'), ('#FF4F36', 'Сигнал', 'одно пятно на экран')]
PAPER = [('#F4F4F3', 'Белый зал', 'светлая глава «Коллекция»'), ('#F2EDE3', 'Бумага', 'бортжурнал, «этот день»'),
         ('#2B2520', 'Чернила', 'текст на бумаге'), ('#C2412D', 'Штемпель', 'спецгашение, поля журнала'), ('#CDBF9F', 'Крафт', 'дело экспоната')]

def swatches(L):
    return '<div class="sw">' + ''.join(
        f'<div><i style="background:{c}"></i><b>{n}</b><span>{d}</span><code>{c}</code></div>' for c, n, d in L) + '</div>'

body = []
# 01 принципы
P = [('Один сигнал', 'Тёмный зал и одно красное пятно на экран. Красный значит действие: купить билет, что идёт сейчас, засечка главы.'),
     ('Экспонат главный', 'Интерфейс тихий, говорят подлинники: кадр, рендер, этикетка с инвентарным номером.'),
     ('Музейная бумага', 'Марка, штемпель, бортжурнал, билет с корешком. Бумажный слой — по месту, не больше двух вставок на экран.'),
     ('Живые данные', 'Статус дня, расписание экскурсий, афиша и экспонаты берутся из одной базы — той же, что у гида.')]
body.append(sec(1, 'Принципы', 'Четыре правила, из которых выводится всё остальное.',
    '<div class="pr">' + ''.join(f'<div><span>{i:02d}</span><b>{nb(a)}</b><p>{nb(b)}</p></div>' for i, (a, b) in enumerate(P, 1)) + '</div>'))
# 02 цвет
body.append(sec(2, 'Цвет', 'Тёмная основа, светлые и бумажные главы для ритма, один акцент.',
    swatches(SW) + '<h3>Светлые слои</h3>' + swatches(PAPER) +
    '<div class="rhythm"><span style="background:#101214">Афиша</span><span style="background:#101214">Визит</span><span style="background:#1A181E">Неделя</span>'
    '<span style="background:#F4F4F3;color:#141216">Коллекция</span><span style="background:#1A181E">Залы</span><span style="background:#101214">Экскурсии</span>'
    '<span style="background:#F2EDE3;color:#2B2520">Бортжурнал</span><span style="background:#1A181E">Экипаж</span><span style="background:#FF4F36;color:#141216">Партнёры</span></div>'
    f'<p class="note">{nb("Ритм главной: тёмное, лента на подложке, белое, бумага и красный подвал. Два одинаковых фона подряд — только если между ними линия главы.")}</p>'))
# 03 шрифты
body.append(sec(3, 'Шрифты', 'Три гарнитуры, у каждой своя работа. Жирнее 500 не бывает.',
    '<div class="ty">'
    '<div><span class="k">Geist 300 / гигант и номера</span><p style="font:300 clamp(64px,9vw,140px)/.9 Geist;letter-spacing:-.06em">Восток</p></div>'
    '<div><span class="k">Geist 400 / заголовки 32–64</span><p style="font:400 clamp(32px,4vw,56px)/1 Geist;letter-spacing:-.035em">Спланировать визит</p></div>'
    '<div><span class="k">Geist 400 / текст 15–19</span><p style="font:400 17px/1.5 Geist;color:#B3A9B8;max-width:52ch">' + nb('Подлинный аппарат, на котором Юрий Гагарин 12 апреля 1961 года совершил первый полёт человека в космос.') + '</p></div>'
    '<div><span class="k">Geist 500 / кнопки</span><p style="font:500 15px Geist">Купить билет</p></div>'
    '<div><span class="k">Geist Mono / телеметрия 10–12, капс</span><p style="font:400 12px \'Geist Mono\';letter-spacing:.07em;text-transform:uppercase;color:#A399A8">Инв. № Вс 882/1 / Зал «Утро космической эры» / на связи</p></div>'
    '<div class="paper"><span class="k">IBM Plex Mono / только бумажный слой</span><p style="font:400 15px/1.6 Plex;color:#2B2520">2 декабря 1971. Спускаемый аппарат «Марс-3» впервые совершил мягкую посадку на Марс.</p></div>'
    '</div><p class="note">' + nb('Шкала скачет, а не растёт плавно: 10–12 → 15–19 → 32–64 → 90 → гигант 160–330. Трекинг заголовков отрицательный, у телеметрии +0,05…0,07 em.') + '</p>'))
# 04 сетка и главы
body.append(sec(4, 'Сетка, ритм и главы', 'Поля 32, шаг между главами 160 на десктопе. Каждая глава начинается одинаково.',
    '<figure class="shot"><img src="assets/system/chapter.webp" alt="Шапка главы"><figcaption>' +
    nb('Шапка-индекс: красная засечка, номер «01 / 09», иконка и имя главы, одна строка о чём глава, одна кнопка с корешком. Засечка прорисовывается при прокрутке.') + '</figcaption></figure>'
    '<div class="two"><figure class="shot"><img src="assets/system/visit.webp" alt="Глава «Визит»"><figcaption>Тёмная глава</figcaption></figure>'
    '<figure class="shot"><img src="assets/system/coll.webp" alt="Глава «Коллекция»"><figcaption>Светлая глава: серые плашки на белом</figcaption></figure></div>'))
# 05 кнопки
body.append(sec(5, 'Кнопки и действия', 'Иерархия из четырёх ступеней. Каждая метафора — про бумагу музея.',
    '<div class="bt">'
    '<div><span class="k">1 / Купить билет — единственная красная</span><a class="buy" href="tickets.html"><span class="tk">' + ic('ticket') + '<span><b>Купить билет</b><small>сегодня до 19:00</small></span></span><span class="stub">→</span></a>'
    '<p>' + nb('Билет с отрывным корешком: вырубки по краям, пунктир перед стрелкой.') + '</p></div>'
    '<div><span class="k">2 / Одно действие на блок</span><a class="btn-p" href="#">Выбрать билеты <span>→</span></a>'
    '<p>' + nb('Светлая кнопка, называет действие. Стрелка на «корешке» через пунктир.') + '</p></div>'
    '<div><span class="k">3 / Всё остальное</span><a class="lnk" href="#">Вся афиша →</a><p>Ссылка со стрелкой.</p></div>'
    '<div><span class="k">4 / Фильтры</span><span class="tabs"><b>Всё</b><span>Идёт сейчас</span><span>Детям</span></span><p>' + nb('Вкладки текстом с подчёркиванием, не пилюли.') + '</p></div>'
    '<div><span class="k">Гид — марка</span><a class="app" href="../app/"><span class="st">' + ic('phone') + '<span><b>Гид музея</b><small>марки и аудиогид</small></span></span></a>'
    '<p>' + nb('Вход в приложение оформлен как марка с зубцами: в гиде за экспонаты дают марки.') + '</p></div>'
    '</div>'))
# 06 приёмы
T = [('stamp.webp', 'Марка и спецгашение', 'События — марками гида, штемпель с датой ставится при смене слайда.'),
     ('welcome.webp', 'Шлейф', 'Монумент «Покорителям космоса» в 3D — та же модель и свет, что в онбординге гида.'),
     ('journal.webp', 'Бортжурнал', 'Новости — записи на бумаге с красным полем, текст печатается машинкой.'),
     ('day.webp', 'Этот день', 'Бумажный листок календаря и маршрут «Соберите свой полёт».')]
body.append(sec(6, 'Фирменные приёмы', 'Один приём — одна задача. Иллюминатор только для людей, перфорация только для покупки.',
    '<div class="tiles">' + ''.join(f'<figure><img src="assets/system/{f}" alt="{a}" loading="lazy"><figcaption><b>{nb(a)}</b>{nb(b)}</figcaption></figure>' for f, a, b in T) + '</div>'
    '<div class="lab"><span class="k">Этикетка</span><div class="lb"><div><small>Инв. №</small><b>Вс 882/1</b></div><div><small>Зал</small><b>Утро космической эры</b></div><div><small>В гиде</small><b>марка и рассказ</b></div></div>'
    '<p>' + nb('Музейная подпись к объекту: инвентарный номер, зал, что есть в гиде. Только реальные данные из базы.') + '</p></div>'))
# 07 иконки
body.append(sec(7, 'Иконки', 'Свои, не из наборов: сетка 24, линия 1,5, прямые концы. В каждом предмете — красная точка-спутник.',
    '<div class="icons">' + ''.join(f'<div>{ic(n)}<span>{n}</span></div>' for n in ICONS) + '</div>'))
# 08 изображения
C = ['cover-sputnik', 'cover-vostok', 'cover-station', 'cover-lunokhod']
body.append(sec(8, 'Изображения', 'Объект маленький, справа вверху, летит вправо-вверх. Левая половина и низ тёмные — там текст.',
    '<div class="covers">' + ''.join(f'<img src="assets/{c}.webp" alt="" loading="lazy">' for c in C) + '</div>'
    '<div class="stamps">' + ''.join(f'<img src="../app/g/stamps/{i}.webp" alt="" loading="lazy">' for i in (10, 11, 12, 14, 20, 36)) + '</div>'
    '<ul class="rules"><li>' + nb('Тёмные рендеры экспонатов не высветлять градиентом — только тёмное окно или вырез.') + '</li><li>' +
    nb('Марки — кадры серии «Кино и хром»: реальное место, хром, плёночное зерно. Те же кадры в гиде и на сайте.') + '</li><li>' +
    nb('Сгенерированные кадры подписаны и заменяются фото музея до запуска.') + '</li></ul>'))
# 09 движение
M = [('Засечка главы', 'прорисовывается слева направо при прокрутке', '1 с'), ('Марка', 'приклеивается при смене слайда', '.6 с'),
     ('Штемпель', 'бьёт после марки', '.45 с'), ('Статус «открыто»', 'точка пульсирует', '2 с, цикл'),
     ('Бортжурнал', 'строки печатаются машинкой', 'по символу'), ('Монумент', 'камера медленно покачивается', 'бесконечно, стоп вне экрана'),
     ('Кнопки', 'плюс поворачивается, стрелка сдвигается', '.25–.3 с')]
body.append(sec(9, 'Движение', 'Медленно и по делу. При «уменьшить движение» в системе всё стоит.',
    '<div class="mv">' + ''.join(f'<div><b>{nb(a)}</b><span>{nb(b)}</span><code>{c}</code></div>' for a, b, c in M) + '</div>'))
# 10 телефон
body.append(sec(10, 'Телефон', 'Отдельная мобильная главная. Снизу всегда две кнопки: билет и гид.',
    '<div class="phones"><img src="assets/system/mob-top.webp" alt="Мобильная главная, первый экран"><img src="assets/system/mob-mid.webp" alt="Мобильная главная, разделы">'
    '<div><img class="bar" src="assets/system/mob-bar.webp" alt="Нижние кнопки"><p>' + nb('«Купить билет» — красный билет с корешком, «Гид музея» — светлая марка с зубцами. Статус дня подставляется из шапки.') + '</p></div></div>'))
# 11 нельзя
N = ['Второе яркое пятно рядом с красной кнопкой', 'Жирность 600 и 700', 'Средняя точка как разделитель — только «/» или тире',
     'Висячие предлоги: после коротких слов неразрывный пробел', 'Выдуманные цены, цифры и даты — всё черновое в [скобках]',
     'Цепочки капса «НОВАЯ ПРОГРАММА / 6+» вместо этикетки «Когда / Возраст»', 'Пилюли-чипсы и градиенты поверх экспонатов',
     'Иллюминатор для экспонатов, перфорация для новостей']
body.append(sec(11, 'Чего не делаем', 'Короткий список того, что ломает систему.',
    '<ul class="no">' + ''.join(f'<li>{nb(x)}</li>' for x in N) + '</ul>'))
# 12 где лежит
F = [('Главная', 'index.html', '_tools/home_fs.py, _tools/rhythm.py'), ('Шапка и меню', 'все страницы', '_tools/header.py'),
     ('Кнопки, статус дня, подвал', 'все страницы', '_tools/polish.py'), ('Иконки', 'assets/icons.svg', '_tools/icons.py'),
     ('3D-монумент', 'assets/monument3d.js', 'модель — app/monument.js'), ('Правила для агентов', 'AGENTS.md', '')]
body.append(sec(12, 'Где это лежит', 'Система собрана в генераторах — правится в одном месте.',
    '<div class="files">' + ''.join(f'<div><b>{a}</b><code>{b}</code><span>{c}</span></div>' for a, b, c in F) + '</div>'))

CSS = FONTS + r'''
*{box-sizing:border-box}html{background:#101214;color:#E6DFE4;font:400 16px/1.5 Geist,system-ui,sans-serif;-webkit-font-smoothing:antialiased}
body{margin:0}a{color:inherit}
.top{display:flex;justify-content:space-between;align-items:center;padding:20px 32px;border-bottom:1px solid #2A262C;font:400 11px 'Geist Mono',monospace;letter-spacing:.07em;text-transform:uppercase;color:#8A8190}
.top a{text-decoration:none}.top a:hover{color:#E6DFE4}
.hero{padding:96px 32px 80px;display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:48px;align-items:end;border-bottom:1px solid #2A262C}
.hero h1{margin:0;font:300 clamp(56px,8.5vw,150px)/.88 Geist;letter-spacing:-.065em}
.hero h1 em{font-style:normal;color:#FF4F36}
.hero p{margin:0;font-size:19px;line-height:1.5;color:#B3A9B8;max-width:40ch}
.toc{display:flex;flex-wrap:wrap;gap:6px 20px;padding:18px 32px;border-bottom:1px solid #2A262C;font-size:14px;color:#A399A8;position:sticky;top:0;background:rgba(16,18,20,.92);backdrop-filter:blur(10px);z-index:5}
.toc a{text-decoration:none}.toc a:hover{color:#E6DFE4}.toc a span{font:400 10px 'Geist Mono';color:#5E5764;margin-right:6px}
.s{padding:0 32px;margin-top:140px}
.ch{position:relative;display:grid;grid-template-columns:96px minmax(0,1fr) minmax(0,1.2fr);gap:28px;align-items:center;border-top:1px solid #4A4350;padding-top:22px;margin-bottom:48px}
.ch::before{content:"";position:absolute;left:0;top:-2px;width:96px;height:3px;background:#FF4F36}
.ch .n{font:300 44px/1 Geist;letter-spacing:-.04em}
.ch h2{margin:0;font:400 clamp(28px,3vw,40px)/1.05 Geist;letter-spacing:-.035em}
.ch p{margin:0;color:#B3A9B8;max-width:46ch}
h3{font:400 13px 'Geist Mono';letter-spacing:.07em;text-transform:uppercase;color:#8A8190;margin:40px 0 16px}
.k{display:block;font:400 11px 'Geist Mono',monospace;letter-spacing:.07em;text-transform:uppercase;color:#8A8190;margin-bottom:14px}
.note{color:#A399A8;max-width:70ch;margin:20px 0 0;font-size:15px}
.pr{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}
.pr>div{background:#16151A;padding:24px;min-height:220px;display:flex;flex-direction:column;gap:12px}
.pr span{font:400 11px 'Geist Mono';color:#FF4F36}.pr b{font:400 24px/1.1 Geist;letter-spacing:-.03em}.pr p{margin:0;color:#A399A8;font-size:15px}
.sw{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px}
.sw>div{display:flex;flex-direction:column;gap:4px;font-size:14px}.sw i{display:block;height:96px;border:1px solid #2A262C;margin-bottom:8px}
.sw span{color:#8A8190;font-size:13px}.sw code{font:400 11px 'Geist Mono';color:#A399A8}
.rhythm{display:flex;margin-top:32px;border:1px solid #2A262C}.rhythm span{flex:1;padding:40px 10px 12px;font:400 11px 'Geist Mono';letter-spacing:.05em;text-transform:uppercase;color:#E6DFE4;min-width:0;overflow:hidden;text-overflow:ellipsis}
.ty>div{border-top:1px solid #2A262C;padding:22px 0}.ty p{margin:0}
.ty .paper{background:#F2EDE3;padding:22px 24px;border-left:3px solid #C2412D;margin-top:4px}.ty .paper .k{color:#8A7A6A}
.shot{margin:0}.shot img{display:block;width:100%;height:auto;border:1px solid #2A262C}
.shot figcaption{margin-top:12px;color:#A399A8;font-size:14px;max-width:70ch}
.two{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:24px}
.bt{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:10px}
.bt>div{background:#16151A;padding:24px;display:flex;flex-direction:column;align-items:flex-start;gap:14px}.bt p{margin:auto 0 0;color:#A399A8;font-size:14px}
.ic{width:24px;height:24px;color:currentColor}.ic .sp{fill:#FF4F36}
.buy{display:flex;height:58px;text-decoration:none;color:#fff;filter:drop-shadow(0 6px 18px rgba(255,79,54,.35))}
.buy .tk{display:flex;align-items:center;gap:10px;padding:0 14px;background:#FF4F36;border-radius:6px 0 0 6px;
  -webkit-mask:radial-gradient(circle 6px at 100% 0,#0000 98%,#000) top/100% 51% no-repeat,radial-gradient(circle 6px at 100% 100%,#0000 98%,#000) bottom/100% 51% no-repeat;
  mask:radial-gradient(circle 6px at 100% 0,#0000 98%,#000) top/100% 51% no-repeat,radial-gradient(circle 6px at 100% 100%,#0000 98%,#000) bottom/100% 51% no-repeat}
.buy .ic .sp{fill:#101214}.buy b,.app b{display:block;font:500 15px/1.15 Geist}.buy small,.app small{display:block;font:400 9px/1.3 'Geist Mono';letter-spacing:.05em;text-transform:uppercase;opacity:.8}
.buy .stub{display:grid;place-items:center;width:40px;background:#FF4F36;border-radius:0 6px 6px 0;border-left:1.5px dashed rgba(16,18,20,.45);
  -webkit-mask:radial-gradient(circle 6px at 0 0,#0000 98%,#000) top/100% 51% no-repeat,radial-gradient(circle 6px at 0 100%,#0000 98%,#000) bottom/100% 51% no-repeat;
  mask:radial-gradient(circle 6px at 0 0,#0000 98%,#000) top/100% 51% no-repeat,radial-gradient(circle 6px at 0 100%,#0000 98%,#000) bottom/100% 51% no-repeat}
.btn-p{display:inline-flex;align-items:center;justify-content:space-between;height:48px;padding:0 0 0 20px;background:#E6DFE4;color:#101214;font:500 15px Geist;border-radius:4px;text-decoration:none;min-width:220px}
.btn-p>span{display:grid;place-items:center;align-self:stretch;width:48px;margin-left:20px;border-left:1.5px dashed rgba(20,18,22,.3)}
.lnk{font-size:15px;text-decoration:none;border-bottom:1px solid #4A4350;padding-bottom:2px}
.tabs{display:flex;gap:18px;font-size:14px;color:#A399A8;border-bottom:1px solid #2A262C}.tabs>*{padding-bottom:10px}.tabs b{font-weight:400;color:#E6DFE4;border-bottom:2px solid #E6DFE4;margin-bottom:-1px}
.app{display:flex;height:58px;text-decoration:none;color:#141216}
.app .st{display:flex;align-items:center;gap:10px;padding:0 16px;background:#ECE7E0;position:relative;
  --m:linear-gradient(#000 0 0) center/calc(100% - 7px) calc(100% - 7px) no-repeat,radial-gradient(circle 3px,#0000 95%,#000) -4px -4px/8px 8px round;-webkit-mask:var(--m);mask:var(--m)}
.app .st::after{content:"";position:absolute;inset:8px;border:1px solid rgba(20,18,22,.22)}
.tiles{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.tiles figure{margin:0;background:#16151A;display:flex;flex-direction:column}.tiles img{width:100%;aspect-ratio:16/9;object-fit:cover;object-position:0 0;display:block;background:#07080A}
.tiles figure:nth-child(-n+2) img{object-fit:contain}
.tiles figcaption{padding:16px;font-size:14px;color:#A399A8;display:flex;flex-direction:column;gap:6px}.tiles b{font:400 18px Geist;color:#E6DFE4}
.lab{margin-top:10px;background:#16151A;padding:24px;display:grid;grid-template-columns:auto 1fr;gap:16px 40px;align-items:center}.lab .k{grid-column:1/-1;margin:0}
.lb{display:flex;border-top:1px solid #4A4350}.lb>div{padding:12px 28px 0 0;margin-right:28px;border-right:1px solid #2A262C}.lb small{display:block;font:400 10px 'Geist Mono';letter-spacing:.07em;text-transform:uppercase;color:#8A8190}.lb b{font-weight:400}
.lab p{margin:0;color:#A399A8;font-size:14px}
.icons{display:grid;grid-template-columns:repeat(auto-fill,minmax(110px,1fr));gap:10px}
.icons>div{background:#16151A;display:flex;flex-direction:column;align-items:center;gap:14px;padding:28px 8px 16px}.icons .ic{width:36px;height:36px}
.icons span{font:400 10px 'Geist Mono';color:#8A8190}
.covers{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}.covers img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block}
.stamps{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:10px;margin-top:10px}.stamps img{width:100%;aspect-ratio:3/4;object-fit:cover;display:block}
.rules,.no{list-style:none;padding:0;margin:24px 0 0;display:grid;gap:0}.rules li,.no li{border-top:1px solid #2A262C;padding:14px 0 14px 28px;position:relative;color:#B3A9B8}
.rules li::before{content:"→";position:absolute;left:0;color:#8A8190}.no li::before{content:"×";position:absolute;left:2px;color:#FF4F36}
.mv{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:10px}.mv>div{background:#16151A;padding:20px;display:flex;flex-direction:column;gap:6px}
.mv span{color:#A399A8;font-size:14px}.mv code{font:400 11px 'Geist Mono';color:#FF4F36;margin-top:auto}
.phones{display:grid;grid-template-columns:repeat(2,minmax(0,280px)) minmax(0,1fr);gap:16px;align-items:start}.phones img{width:100%;display:block;border-radius:22px;border:1px solid #2A262C}
.phones .bar{border-radius:12px}.phones p{color:#A399A8;margin-top:16px;max-width:36ch}
.files{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:10px}.files>div{background:#16151A;padding:20px;display:flex;flex-direction:column;gap:6px}
.files code{font:400 12px 'Geist Mono';color:#E6DFE4}.files span{font-size:13px;color:#8A8190}
.foot{margin-top:160px;padding:32px;border-top:1px solid #2A262C;display:flex;justify-content:space-between;gap:20px;font:400 11px 'Geist Mono';letter-spacing:.07em;text-transform:uppercase;color:#8A8190}
@media (max-width:900px){.hero{grid-template-columns:1fr;padding-top:56px}.pr,.tiles,.covers{grid-template-columns:1fr 1fr}.two{grid-template-columns:1fr}
  .ch{grid-template-columns:64px 1fr}.ch p{grid-column:1/-1}.stamps{grid-template-columns:repeat(3,1fr)}.phones{grid-template-columns:1fr 1fr}.phones>div{grid-column:1/-1}
  .rhythm{flex-wrap:wrap}.rhythm span{flex:1 1 30%}.lab{grid-template-columns:1fr}.lb{flex-wrap:wrap}}
@media (max-width:560px){.s,.hero,.top,.toc{padding-left:16px;padding-right:16px}.s{margin-top:96px}.pr,.tiles,.covers{grid-template-columns:1fr}.toc{display:none}}
'''
TOC = ''.join(f'<a href="#s{i}"><span>{i:02d}</span>{t}</a>' for i, t in enumerate(
    ['Принципы', 'Цвет', 'Шрифты', 'Сетка и главы', 'Кнопки', 'Приёмы', 'Иконки', 'Изображения', 'Движение', 'Телефон', 'Чего не делаем', 'Где лежит'], 1))
HTML = f'''<!doctype html><html lang="ru" data-resp="1"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Визуальная система — Музей космонавтики</title><meta name="robots" content="noindex"><style>{CSS}</style></head><body>
<div class="top"><a href="index.html">← Музей космонавтики / сайт</a><span>Визуальная система / сайт и гид / декабрь 2026</span></div>
<div class="hero"><h1>Тёмный зал,<br>один <em>сигнал</em>,<br>бумага музея</h1>
<p>{nb("Один язык для сайта и приложения-гида «Музей в кармане»: цвет, шрифты, главы, кнопки, марки и движение. Всё на этой странице собрано из живых экранов.")}</p></div>
<nav class="toc">{TOC}</nav>
{''.join(body)}
<div class="foot"><span>Музей космонавтики / концепт</span><span>Студия Perasperadastra</span></div>
</body></html>'''

def _nb_all(h):
    import re as _r
    parts = _r.split(r'(<style.*?</style>|<script.*?</script>|<[^>]+>)', h, flags=_r.S)
    return ''.join(p if p.startswith('<') else _r.sub(r'(?<![\wА-Яа-яЁё])([А-Яа-яЁё]{1,2}) ', lambda m: m.group(1) + ' ', p) for p in parts)
open('system.html', 'w', encoding='utf-8').write(_nb_all(HTML))
print('system.html', len(HTML) // 1024, 'КБ')
