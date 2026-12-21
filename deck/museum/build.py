"""Общая презентация для музея: сайт + гид «Музей в кармане» + визуальная система.
Собрать HTML: python3 deck/museum/build.py   →  deck/museum/index.html
Отрендерить PDF и PNG: python3 deck/museum/r.py  →  deck/museum/out.pdf, png/
Снимки сайта: site-design/assets/system/ и deck/museum/img/, экраны гида: deck/short/img/."""
import pathlib, re
D = pathlib.Path(__file__).resolve().parent
NB = ' '
SD = '../../site-design/'
SH = '../short/img/'

def nb(t):
    t = re.sub(r'(?<![\wА-Яа-яЁё])([А-Яа-яЁёA-Za-z]{1,2}) ', lambda m: m.group(1) + NB, t)
    return t.replace(' — ', NB + '— ')

ASTRA = ("@font-face{font-family:'Astra Grotesk';src:url(fonts/AstraGrotesk-Regular.woff2) format('woff2');font-weight:400}"
         "@font-face{font-family:'Astra Grotesk';src:url(fonts/AstraGrotesk-Medium.woff2) format('woff2');font-weight:500}"
         "@font-face{font-family:'Astra Grotesk Wide';src:url(fonts/AstraGroteskWide-Regular.woff2) format('woff2');font-weight:400}"
         "@font-face{font-family:'Astra Mono';src:url(fonts/AstraMono-Regular.woff2) format('woff2');font-weight:400}"
         "@font-face{font-family:'Astra Serif';src:url(fonts/AstraSerif-Italic.woff2) format('woff2');font-weight:400;font-style:italic}")
FONTS = (f"@font-face{{font-family:Geist;src:url({SD}assets/3c8deaf1f66bde6cd1bf48240be508ff.ttf) format('truetype');font-weight:100 900}}"
         f"@font-face{{font-family:'Geist Mono';src:url({SD}assets/48b37551829e74e3acf3937d85c061c8.ttf) format('truetype');font-weight:100 900}}"
         f"@font-face{{font-family:Plex;src:url({SD}assets/1e89dc4cac31afab2ace3cdd911e2c84.ttf) format('truetype');font-weight:400}}")

TOTAL = [0]
S = []

def slide(body, kind='', ch=None, style=''):
    """ch = (номер раздела, имя раздела) — шапка-индекс как на сайте"""
    S.append((body, kind, ch, style))

def head(ch, n):
    if not ch: return ''
    return (f'<div class="ix"><span class="ixn">{n:02d}<small>/ {{T}}</small></span><span class="ixt">{nb(ch)}</span>'
            f'<span class="ixr">Музей космонавтики / концепт</span></div>')

def phone(src, cap=''):
    return f'<figure class="ph"><div><img src="{src}" alt=""></div>{f"<figcaption>{nb(cap)}</figcaption>" if cap else ""}</figure>'

def shot(src, cls='sh', pos=''):
    return f'<div class="{cls}"><img src="{src}" alt=""{f" style={chr(34)}object-position:{pos}{chr(34)}" if pos else ""}></div>'

def pts(L, cls='pts'):
    return f'<ul class="{cls}">' + ''.join(f'<li><b>{nb(a)}</b>{nb(b)}</li>' if b else f'<li>{nb(a)}</li>' for a, b in L) + '</ul>'

# 1 — обложка
slide(f'''<div class="cov">
  <div class="cov-l"><span class="mk"><i></i>Музей космонавтики / Студия Perasperadastra / декабрь 2026</span>
    <h1>Сайт и гид<br>музея — <em>один</em><br>язык</h1>
    <p class="lead">{nb("Новый сайт, приложение-гид «Музей в кармане» и визуальная система, которая их связывает. Всё живое: откройте по ссылкам и QR.")}</p>
    <div class="qrs"><div><img src="img/qr_site.svg" alt=""><b>Сайт</b><span>kosmo-museum.github.io/site-design</span></div>
      <div><img src="img/qr_app.svg" alt=""><b>Гид</b><span>kosmo-museum.github.io/app</span></div></div></div>
  <div class="cov-r"><img src="{SD}assets/system/welcome.webp" alt=""></div></div>''', 'cover')

# 2 — что внутри
slide(f'''<h2>Три части одной работы</h2>
<div class="three">
  <div><span class="no">01</span><b>Сайт</b><p>{nb("Главная по задачам посетителя: что идёт сегодня, как прийти, что посмотреть. Афиша, коллекция, залы, экскурсии, детям, билеты.")}</p></div>
  <div><span class="no">02</span><b>Гид «Музей в кармане»</b><p>{nb("Маршрут по залам, 3D-карта, истории экспонатов, аудиогид, марки и паспорт. Работает в браузере, без установки.")}</p></div>
  <div><span class="no">03</span><b>Визуальная система</b><p>{nb("Цвет, шрифты, главы, кнопки, марки, иконки и движение — одинаковые на сайте и в гиде.")}</p></div>
</div>
<div class="base"><span class="mk"><i></i>Одна база</span><p>{nb("Экспонаты, залы, афиша, часы работы и расписание экскурсий лежат в одной базе и одной админке. Музей правит раз — меняется и сайт, и гид.")}</p></div>''', '', 'Что внутри')

# 3 — зачем (цифры — из короткой презентации гида, источник mos.ru)
slide(f'''<h2>{nb("Большой поток гостей — у каждого свой маршрут")}</h2>
<div class="nums"><div><b>770+ тыс.</b><span>посещений за 2025 год</span></div><div><b>×3</b><span>рост потока с 2013 года</span></div><div><b>100 000+</b><span>предметов в коллекции</span></div></div>
<div class="two-col">{pts([("Сейчас", "Афиша, часы и цены живут в разных местах, на главной всё сразу и одинаково громко."), ("", "Гость не знает, с чего начать и куда идти дальше; после визита связь с ним теряется.")])}
{pts([("С новым сайтом и гидом", "Первый экран отвечает на «что сегодня и как прийти», дальше главы по задачам."), ("", "Гид ведёт по залам, а марки и паспорт дают повод вернуться.")])}</div>
<p class="src">Источник цифр: mos.ru</p>''', '', 'Зачем')

# 3b — было / стало
slide(f'''<h2>{nb("Было и стало: первый экран")}</h2>
<div class="ba"><figure><span class="k">Сейчас / kosmo-museum.ru, 17 декабря 2026</span><div class="sh"><img src="img/before.jpg" alt=""></div>
<ul class="pts sm">{''.join(f"<li>{nb(x)}</li>" for x in ["Одно событие на весь экран, остальные спрятаны в слайдере", "Четыре оранжевые кнопки подряд: купить, Пушкинская карта, неделя, экскурсия", "Часы работы — мелкой строкой в углу"])}</ul></figure>
<figure><span class="k">Новый сайт</span><div class="sh"><img src="{SD}assets/system/first.webp" alt=""></div>
<ul class="pts sm">{''.join(f"<li>{nb(x)}</li>" for x in ["Афиша марками и лента всех событий — видно, что идёт сегодня и дальше", "Одна красная кнопка «Купить билет», остальное ссылками", "Статус дня крупно: открыто ли музей и до скольки"])}</ul></figure></div>''', '', 'Было и стало')

# 4 — первый экран
slide(f'''<div class="split"><div class="txt"><h2>{nb("Первый экран: что сегодня и как прийти")}</h2>
{pts([("Афиша марками", "Каждое событие — марка гида со штемпелем даты. Слайды листаются сами."), ("Статус дня", "«Открыто до 19:00», ближайшая экскурсия — считаются по часам музея."), ("Лента", "Афиша и новости одной строкой с фильтрами: идёт сейчас, детям, выставки."), ("Приветствие", "Монумент «Покорителям космоса» в 3D — та же модель, что в гиде.")])}</div>
{shot(SD + "assets/system/first.webp", "sh big")}</div><p class="src">Марки, обложки событий и часть фото — сгенерированные кадры-референсы, до запуска заменяются фото музея</p>''', '', 'Сайт')

# 5 — главы
CH = ['Визит', 'Неделя в музее', 'Коллекция', 'Экспозиция', 'Экскурсии', 'Каждый день', 'Бортжурнал', 'Экипаж', 'Партнёры']
slide(f'''<h2>{nb("Главная — девять глав по задачам посетителя")}</h2>
{shot(SD + "assets/system/chapter.webp", "sh strip")}
<div class="chs">{''.join(f'<div><span>{i:02d}</span>{nb(c)}</div>' for i, c in enumerate(CH, 1))}</div>
<p class="lead sm">{nb("Каждая глава начинается одинаково: номер, имя, одна строка о чём она и одно действие. Фон чередуется — тёмный, лента, белый, бумага — поэтому страница читается ритмом, а не сплошным списком.")}</p>''', '', 'Сайт')

# 6 — визит и неделя
slide(f'''<h2>{nb("Живые данные: визит и неделя")}</h2>
<div class="pair">{shot(SD + "assets/system/visit.webp")}{shot(SD + "assets/system/week.webp", "sh", "0 0")}</div>
<div class="two-col">{pts([("Визит", "Часы работы, адрес, «Мосбилет», гид в телефоне и быстрые ссылки: Пушкинская карта, Музейная неделя, доступная среда.")])}
{pts([("Неделя", "Экскурсии по расписанию с сайта музея и события по дням. Сегодняшний день подсвечен.")])}</div>''', '', 'Сайт')

# 7 — коллекция и залы
slide(f'''<h2>{nb("Коллекция и залы — из той же базы, что гид")}</h2>
<div class="pair">{shot(SD + "assets/system/coll.webp", "sh", "0 30%")}{shot(SD + "assets/system/halls.webp", "sh", "0 40%")}</div>
<div class="two-col">{pts([("Подлинники", "Экспонат с этикеткой: инвентарный номер, зал, что есть в гиде. Светлая глава — как белый зал.")])}
{pts([("Залы", "Строки-оглавление: эпоха, описание, число экспонатов, марки. Новый экспонат в базе появляется на сайте сам.")])}</div>''', '', 'Сайт')

# 8 — бумажный слой
slide(f'''<h2>{nb("Бумага музея: бортжурнал и «этот день»")}</h2>
<div class="pair">{shot(SD + "assets/system/journal.webp", "sh", "0 0")}{shot(SD + "assets/system/day.webp", "sh", "0 0")}</div>
<div class="two-col">{pts([("Бортжурнал", "Новости — записи на бумаге с красным полем и датами, текст печатается машинкой.")])}
{pts([("Этот день", "Листок календаря с событием из истории космонавтики и маршрут «Соберите свой полёт» под время гостя.")])}</div>''', '', 'Сайт')

# 9 — разделы
slide(f'''<h2>{nb("Разделы в той же системе")}</h2>
<div class="grid3">{''.join(f'<figure>{shot("img/" + n + ".webp")}<figcaption>{nb(c)}</figcaption></figure>' for n, c in [("deti", "Детям: семейные программы, мастер-классы 7+, школам"), ("sobytie", "Страница события: марка, этикетка, одно действие"), ("tickets", "Билеты: день, что посмотреть, оплата на «Мосбилете»"), ("catalog", "Экспонаты: залы и этажи, поиск по названию и номеру"), ("exhibit", "Экспонат: история, цифры, «Открыть в гиде»"), ("system", "Визуальная система — отдельная страница сайта")])}</div>''', '', 'Сайт')

# 10 — телефон
slide(f'''<div class="split"><div class="txt"><h2>{nb("На телефоне билет и гид всегда под рукой")}</h2>
{pts([("Те же главы, что на десктопе", "Номер и засечка, 3D-монумент, светлая глава «Экскурсии», бумажный бортжурнал."), ("Две кнопки снизу", "«Купить билет» — красный билет с отрывным корешком. «Гид музея» — марка с зубцами."), ("Статус дня", "Подставляется в кнопку билета: «сегодня до 19:00».")])}
<img class="barimg" src="{SD}assets/system/mob-bar.webp" alt=""></div>
<div class="phones">{phone(SD + "assets/system/mob-top.webp")}{phone(SD + "assets/system/mob-mid.webp")}</div></div>''', '', 'Сайт')

# 11 — гид: экраны
slide(f'''<h2>{nb("Гид «Музей в кармане» — весь визит в одном месте")}</h2>
<div class="phones five">{phone(SH + "h_today.webp", "Сегодня")}{phone(SH + "h_map.webp", "3D-карта")}{phone(SH + "h_tour.webp", "Экскурсия")}{phone(SH + "au_full.webp", "Аудиогид")}{phone(SH + "h_pass.webp", "Паспорт")}</div>''', '', 'Гид')

# 12 — гид: экспонаты и марки
slide(f'''<div class="split"><div class="txt"><h2>{nb("QR на табличке — экспонат оживает")}</h2>
{pts([("Истории в 3D", "Модель можно вращать, рядом архивные фото, схемы и озвученный рассказ."), ("Марка за экспонат", "Каждый экспонат — марка в альбом. Те же марки — на сайте в афише и разделе «Детям»."), ("Награды", "Бронза, серебро и золото за маршруты: за один визит всё не собрать.")])}</div>
<div class="phones">{phone(SH + "h_ex12.webp", "«Восток»")}{phone(SH + "au_stamp.webp", "Марка")}{phone(SH + "h_luno.webp", "Луноход-1")}</div></div><p class="src">Марки, обложки событий и часть фото — сгенерированные кадры-референсы, до запуска заменяются фото музея</p>''', '', 'Гид')

# 13 — система: принципы, цвет, шрифты
SW = [('#101214', 'Космос'), ('#16151A', 'Борт'), ('#4A4350', 'Линия'), ('#A399A8', 'Туман'), ('#E6DFE4', 'Лунный'), ('#F4F4F3', 'Белый зал'), ('#F2EDE3', 'Бумага'), ('#FF4F36', 'Сигнал')]
slide(f'''<div class="sys-h"><h2 class="huge">Тёмный зал,<br>один <em>сигнал</em>,<br>бумага музея</h2>
<div class="prs">{''.join(f'<div><span>{i:02d}</span><b>{nb(a)}</b><p>{nb(b)}</p></div>' for i, (a, b) in enumerate([("Один сигнал", "Красный — только действие и то, что идёт сейчас."), ("Экспонат главный", "Интерфейс тихий, говорят подлинники."), ("Музейная бумага", "Марка, штемпель, билет, бортжурнал — по месту."), ("Живые данные", "Статус, расписание и афиша — из одной базы.")], 1))}</div></div>
<div class="sw">{''.join(f'<div><i style="background:{c}"></i><b>{n}</b><code>{c}</code></div>' for c, n in SW)}</div>
<div class="fonts"><div><span>Geist 300–500</span><b style="font:300 72px/1 Geist;letter-spacing:-.05em">Восток</b></div><div><span>Geist Mono / телеметрия</span><b style="font:400 20px 'Geist Mono';letter-spacing:.07em;text-transform:uppercase">Инв. № Вс 882/1</b></div><div class="pp"><span>IBM Plex Mono / бумага</span><b style="font:400 22px Plex">2 декабря 1971</b></div></div>''', '', 'Визуальная система')

# 14 — система: кнопки и приёмы
slide(f'''<h2>{nb("Каждая метафора — про бумагу музея")}</h2>
<div class="tri">
  <div><span class="k">Купить билет</span><img src="{SD}assets/system/mob-bar.webp" alt="" class="bb"><p>{nb("Единственная красная кнопка. Билет с корешком: вырубки по краям, пунктир перед стрелкой. Рядом — гид-марка с зубцами.")}</p>
    <span class="k" style="margin-top:20px">Иерархия действий</span>{pts([("1. Купить билет", "красный билет, один на экран"), ("2. Одно действие на блок", "светлая кнопка с корешком"), ("3. Остальное", "ссылка со стрелкой"), ("4. Фильтры", "вкладки текстом, не пилюли")], "pts sm")}</div>
  <div><span class="k">Марка и спецгашение</span><img src="{SD}assets/system/stamp.webp" alt="" class="st"><p>{nb("События оформлены марками гида. При смене слайда марка приклеивается, штемпель ставит дату.")}</p></div>
  <div><span class="k">Шапка главы</span><img src="{SD}assets/system/chapter.webp" alt="" class="chh"><p>{nb("Красная засечка, номер, имя, одна строка и одна кнопка с корешком. Засечка прорисовывается при прокрутке.")}</p>
    <span class="k" style="margin-top:28px">Иконки</span><div class="ics">{''.join(f'<svg><use href="{SD}assets/icons.svg#i-{n}"/></svg>' for n in ["ticket","route","excursion","exhibit","hall","map","audio","stamp","kids","cafe","planet","sputnik"])}</div>
    <p>{nb("Свои, сетка 24, линия 1,5. В каждом предмете — красная точка-спутник.")}</p></div>
</div>''', '', 'Визуальная система')

# 15 — одна админка
slide(f'''<div class="split"><div class="txt"><h2>{nb("Музей сам ведёт сайт и гид")}</h2>
{pts([("Одна правка — везде", "Экспонаты, часы работы, цены и афиша меняются в одной админке и сразу видны на сайте и в гиде."), ("Анонсы и пуши", "По расписанию, к памятным датам."), ("Аналитика", "Что смотрят и слушают, где бросают маршрут, переходы к покупке."), ("Роли и журнал правок", "С откатом.")])}
<p class="src">На демо — примерные цифры</p></div>
{shot(SH + "adm_dash.webp", "sh big")}</div>''', '', 'Управление')

# 16 — что нужно от музея и ссылки
slide(f'''<div class="split"><div class="txt"><h2>{nb("Что нужно от музея, чтобы запустить")}</h2>
{pts([("Фото", "Монумент и залы для приветствия и разделов; сейчас часть кадров сгенерирована и подписана."), ("Сверка текстов", "Аудиогид, досье экспонатов, «этот день» — научный отдел."), ("Данные", "Программы дня, даты и цены событий — всё, что в макете в [скобках]."), ("Доступ", "Выгрузка афиши и расписания экскурсий, «Мосбилет».")])}</div>
<div class="links">
  <div><img src="img/qr_site.svg" alt=""><b>Сайт</b><span>kosmo-museum.github.io/site-design</span></div>
  <div><img src="img/qr_app.svg" alt=""><b>Гид «Музей в кармане»</b><span>kosmo-museum.github.io/app</span></div>
  <div><img src="img/qr_sys.svg" alt=""><b>Визуальная система</b><span>…/site-design/system.html</span></div>
</div></div>''', '', 'Дальше')

CSS = ASTRA + FONTS + r'''
@page{size:1920px 1080px;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{background:#000;font-family:'Astra Grotesk',Geist,sans-serif;color:#E6DFE4;-webkit-print-color-adjust:exact;print-color-adjust:exact;-webkit-font-smoothing:antialiased}
.s{width:1920px;height:1080px;position:relative;overflow:hidden;background:#101214;padding:72px 96px 80px;break-after:page;page-break-after:always;display:flex;flex-direction:column}
.ix{position:relative;display:grid;grid-template-columns:150px 1fr auto;align-items:baseline;gap:28px;border-top:1px solid #4A4350;padding-top:22px;margin-bottom:48px}
.ix::before{content:"";position:absolute;left:0;top:-2px;width:150px;height:4px;background:#FF4F36}
.ixn{font:400 54px/1 'Astra Grotesk',Geist;letter-spacing:-.04em}.ixn small{font:400 14px 'Astra Mono','Geist Mono';color:#8A8190;margin-left:8px;letter-spacing:.06em}
.ixt{font:400 30px 'Astra Grotesk',Geist;letter-spacing:-.02em}
.ixr{font:400 13px 'Astra Mono','Geist Mono';letter-spacing:.08em;text-transform:uppercase;color:#8A8190}
h2{font:400 64px/1.02 'Astra Grotesk',Geist;letter-spacing:-.04em;max-width:1400px}
h2 em,h1 em{font-style:normal;color:#FF4F36}
.lead{font-size:28px;line-height:1.45;color:#B3A9B8;max-width:980px;margin-top:28px}.lead.sm{font-size:24px;max-width:1300px}
.mk{display:flex;align-items:center;gap:12px;font:400 15px 'Astra Mono','Geist Mono';letter-spacing:.08em;text-transform:uppercase;color:#A399A8}.mk i{width:9px;height:9px;border-radius:50%;background:#FF4F36}
.src{margin-top:auto;padding-top:16px;font:400 13px 'Astra Mono','Geist Mono';letter-spacing:.06em;text-transform:uppercase;color:#6B6270}
.pts{list-style:none;display:flex;flex-direction:column;margin-top:36px}
.pts li{border-top:1px solid #2A262C;padding:18px 0;font-size:22px;line-height:1.45;color:#B3A9B8}.pts li b{display:block;font:400 26px/1.2 'Astra Grotesk',Geist;color:#E6DFE4;margin-bottom:6px;letter-spacing:-.015em}
.two-col{display:grid;grid-template-columns:1fr 1fr;gap:48px;margin-top:8px}.two-col .pts{margin-top:24px}
.sh{border:1px solid #2A262C;overflow:hidden;background:#07080A}.sh img{display:block;width:100%;height:100%;object-fit:cover;object-position:0 0}
/* обложка */
.cover{padding:0}.cov{display:grid;grid-template-columns:1fr 700px;height:100%}
.cov-l{padding:80px 96px;display:flex;flex-direction:column}
.cov h1{font:400 128px/.92 'Astra Grotesk Wide','Astra Grotesk',Geist;letter-spacing:-.05em;margin-top:auto}
.cov .lead{margin-top:36px}
.qrs{display:flex;gap:56px;margin-top:56px}.qrs>div,.links>div{display:grid;grid-template-columns:120px auto;grid-template-rows:auto 1fr;column-gap:22px;align-items:start}
.qrs img,.links img{grid-row:1/3;width:120px;height:120px}.qrs b,.links b{font:400 24px 'Astra Grotesk',Geist}.qrs span,.links span{font:400 14px 'Astra Mono','Geist Mono';color:#8A8190;letter-spacing:.04em;margin-top:6px}
.cov-r{position:relative;border-left:1px solid #2A262C}.cov-r img{width:100%;height:100%;object-fit:cover;object-position:50% 20%}
/* 2 */
.three{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:56px}
.three>div{background:#16151A;padding:40px;min-height:360px;display:flex;flex-direction:column;gap:20px}
.no{font:400 15px 'Astra Mono','Geist Mono';color:#FF4F36}.three b{font:400 42px/1.05 'Astra Grotesk',Geist;letter-spacing:-.035em}.three p{font-size:22px;line-height:1.5;color:#B3A9B8;margin-top:auto}
.base{margin-top:16px;background:#ECE7E0;color:#141216;padding:32px 40px;display:grid;grid-template-columns:260px 1fr;align-items:center;gap:32px}
.base .mk{color:#4A4350}.base p{font-size:26px;line-height:1.4}
/* 3 */
.nums{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:48px}.nums>div{border-top:1px solid #4A4350;padding-top:20px}
.nums b{display:block;font:400 120px/1 'Astra Grotesk',Geist;letter-spacing:-.06em}.nums span{font-size:22px;color:#A399A8}
/* split */
.split{display:grid;grid-template-columns:640px 1fr;gap:64px;flex:1;min-height:0}
.split .txt{display:flex;flex-direction:column}.split h2{font-size:56px}
.sh.big{height:100%;border:0;background:none}.sh.big img{object-fit:contain;object-position:50% 0}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:40px;height:560px}
.strip{height:110px;margin-top:40px}.strip img{object-fit:contain;object-position:0 50%;background:#101214}
.chs{display:grid;grid-template-columns:repeat(9,1fr);gap:8px;margin-top:24px}.chs>div{background:#16151A;padding:24px 20px;font-size:24px;line-height:1.15;min-height:300px;display:flex;flex-direction:column;justify-content:space-between}
.chs span{font:400 56px/1 'Astra Grotesk',Geist;letter-spacing:-.04em;color:#FF4F36}
.chs>div:nth-child(3){background:#F4F4F3;color:#141216}.chs>div:nth-child(7){background:#F2EDE3;color:#2B2520}.chs>div:nth-child(9){background:#FF4F36;color:#141216}.chs>div:nth-child(9) span{color:#141216}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:20px 16px;margin-top:40px}.grid3 .sh{height:300px}.grid3 figcaption{margin-top:12px;font-size:19px;color:#B3A9B8}
/* телефоны */
.phones{display:flex;gap:28px;justify-content:center;align-items:flex-start}
.ph{width:300px;flex:none}.ph>div{aspect-ratio:390/844;border-radius:42px;padding:9px;background:#05060A;box-shadow:0 0 0 1.5px #2A2E38,0 40px 80px rgba(0,0,0,.55);overflow:hidden}
.ph img{width:100%;height:100%;object-fit:cover;object-position:50% 0;border-radius:34px;display:block}
.ph figcaption{margin-top:18px;text-align:center;font:400 14px 'Astra Mono','Geist Mono';letter-spacing:.08em;text-transform:uppercase;color:#A399A8}
.five{margin-top:48px;gap:36px}.five .ph{width:290px}
.barimg{width:520px;margin-top:auto;border-radius:14px}
/* система */
.sys-h{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:end}
.huge{font:400 92px/.95 'Astra Grotesk Wide','Astra Grotesk',Geist;letter-spacing:-.045em}
.prs{display:grid;grid-template-columns:1fr 1fr;gap:10px}.prs>div{background:#16151A;padding:22px 24px;min-height:150px}.prs span{font:400 12px 'Astra Mono','Geist Mono';color:#FF4F36}
.prs b{display:block;font:400 26px 'Astra Grotesk',Geist;margin:8px 0 6px;letter-spacing:-.02em}.prs p{font-size:17px;color:#A399A8;line-height:1.4}
.sw{display:grid;grid-template-columns:repeat(8,1fr);gap:10px;margin-top:40px}.sw i{display:block;height:170px;border:1px solid #2A262C;margin-bottom:10px}.sw b{display:block;font:400 18px 'Astra Grotesk',Geist}.sw code{font:400 12px 'Astra Mono','Geist Mono';color:#8A8190}
.fonts{display:grid;grid-template-columns:1.2fr 1fr 1fr;gap:10px;margin-top:24px}.fonts>div{border-top:1px solid #4A4350;padding-top:14px;display:flex;flex-direction:column;gap:12px}
.fonts span{font:400 12px 'Astra Mono','Geist Mono';letter-spacing:.07em;text-transform:uppercase;color:#8A8190}.fonts .pp{background:#F2EDE3;color:#2B2520;padding:14px 20px;border-left:3px solid #C2412D}
.tri{display:grid;grid-template-columns:1fr 1fr 1.25fr;gap:16px;margin-top:40px;flex:1;min-height:0}
.tri>div{background:#16151A;padding:32px;display:flex;flex-direction:column;gap:18px}
.k{font:400 13px 'Astra Mono','Geist Mono';letter-spacing:.08em;text-transform:uppercase;color:#8A8190}
.tri p{font-size:19px;line-height:1.45;color:#B3A9B8}.bb{width:100%;border-radius:12px}.st{width:100%;height:380px;object-fit:cover}.chh{width:100%}
.ics{display:grid;grid-template-columns:repeat(6,1fr);gap:14px 10px}.ics svg{width:44px;height:44px;color:#E6DFE4}.ics svg .sp{fill:#FF4F36}
.pts.sm{margin-top:0}.pts.sm li{font-size:17px;padding:10px 0}.pts.sm li b{font-size:19px;margin-bottom:2px}
.ba{display:grid;grid-template-columns:1fr 1fr;gap:32px;margin-top:36px}.ba figure{margin:0;display:flex;flex-direction:column;gap:14px}.ba .sh{aspect-ratio:16/10}.ba .sh img{object-fit:cover;object-position:0 0}.ba .pts.sm li{font-size:19px;padding:10px 0;color:#B3A9B8}
.links{display:flex;flex-direction:column;gap:40px;justify-content:center;padding-left:40px;border-left:1px solid #2A262C}

/* почему так */
.why{margin-top:auto;padding-top:22px;display:grid;grid-template-columns:200px 1fr;gap:28px;align-items:baseline;border-top:1px solid #4A4350;position:relative}
.why::before{content:"";position:absolute;left:0;top:-2px;width:64px;height:3px;background:#FF4F36}
.why span{font:400 14px 'Astra Mono','Geist Mono';letter-spacing:.08em;text-transform:uppercase;color:#FF4F36}
.why p{font:400 23px/1.45 'Astra Grotesk',Geist;color:#E6DFE4;max-width:1500px}
.why p em{font:italic 400 24px 'Astra Serif',serif}
.has-why .src{margin-top:0;padding-top:10px}
.has-why .pair{height:430px;margin-top:28px}.has-why .two-col .pts{margin-top:12px}.has-why .two-col .pts li{padding:12px 0;font-size:19px}.has-why .two-col .pts li b{font-size:22px}
.has-why .ba{margin-top:24px;gap:24px}.has-why .ba .sh{aspect-ratio:16/8.4}.has-why .ba .pts.sm li{padding:7px 0;font-size:17px}
.has-why .grid3{margin-top:28px;gap:14px 14px}.has-why .grid3 .sh{height:230px}.has-why .grid3 figcaption{font-size:17px;margin-top:8px}
.has-why .five{margin-top:28px}.has-why .five .ph{width:240px}.has-why .split{min-height:0}.has-why .ph{width:260px}
.has-why .chs>div{min-height:240px}
'''

html = ['<!doctype html><html lang="ru"><head><meta charset="utf-8"><title>Музей космонавтики — сайт, гид и визуальная система</title>',
        f'<style>{CSS}</style></head><body>']
n_ch = 0
T = len(S)
WHY = {2: 'Сайт и гид ведут одного и того же гостя — до визита и в залах. С общим языком и общей базой музей поддерживает один продукт, а не два.', 4: 'Сейчас первый экран отдан одному промо-слайду, а главные вопросы гостя — что идёт сегодня, открыт ли музей, где купить билет — спрятаны в мелкие строки и четыре кнопки одного цвета.', 5: 'Первый экран отвечает на три вопроса, с которыми приходят перед визитом: что сегодня, открыто ли, как купить. Афиша оформлена марками гида — новое событие не требует новой дизайн-работы: марка и штемпель с датой.', 6: 'Главы идут в порядке задач гостя: прийти, что идёт, что смотреть, с кем, новости, кто делает. Одинаковое начало каждой главы даёт ритм и быструю навигацию, а смена фона не даёт блокам слипаться.', 7: 'Часы, статус дня и экскурсии берутся из расписания, а не пишутся руками: сайт не скажет «открыто» в выходной, и никому не нужно помнить об обновлении.', 8: 'Подлинники — то, чего нет ни в одном рассказе о космосе в интернете. Поэтому экспонат показан с этикеткой и инвентарным номером, как в зале. Светлая глава — «белый зал» и пауза в тёмной странице.', 9: 'Новости и «этот день» — живой голос музея. Бумага, машинка и красное поле отделяют их от справочной информации. Бумажных вставок не больше двух на страницу, иначе приём сотрётся.', 10: 'Все страницы собраны из одних деталей — шапка главы, этикетка, кнопка с корешком. Новый раздел делается без нового дизайна, а гость везде сразу видит, где действие.', 11: 'На телефоне два главных действия — купить билет и открыть гид — нужны в любой момент, поэтому они закреплены внизу, под большим пальцем, на каждой странице.', 12: 'Гид работает в браузере, без установки: QR на табличке сразу открывает экспонат — без магазина приложений и регистрации.', 13: 'Марка за экспонат — механика коллекции: она даёт повод пройти маршрут целиком и вернуться. Те же марки на сайте связывают его с гидом.', 14: 'Тёмная основа — потому что металл экспонатов и космос на тёмном читаются лучше. Красный всегда значит действие и ничего больше. Гарнитуры сайта — Geist и IBM Plex Mono: открытая лицензия и полная кириллица.', 15: 'Метафоры взяты из филателии и музейной бумаги — самой масштабируемой части советской космической графики: марка, штемпель, этикетка и билет меняют сюжет, но не форму. Иконки свои, с красной точкой-спутником, а не из стоковых наборов.', 16: 'Содержимое не зашито в макеты: музей правит данные сам и в одном месте, поэтому дизайн не устаревает вместе с афишей.'}
for i, (body, kind, ch, style) in enumerate(S, 1):
    hd = head(ch, i).replace('{T}', f'{T:02d}') if ch else ''
    if i in WHY:
        body += f'<div class="why"><span>Почему так</span><p>{nb(WHY[i])}</p></div>'; kind += ' has-why'
    html.append(f'<section class="s {kind}"{f" style={chr(34)}{style}{chr(34)}" if style else ""}>{hd}{body}</section>')
html.append('</body></html>')

def _nb_all(h):
    import re as _r
    parts = _r.split(r'(<style.*?</style>|<script.*?</script>|<[^>]+>)', h, flags=_r.S)
    return ''.join(p if p.startswith('<') else _r.sub(r'(?<![\wА-Яа-яЁё])([А-Яа-яЁё]{1,2}) ', lambda m: m.group(1) + ' ', p) for p in parts)

def _to_jpg(h):
    """Chrome кладёт webp в PDF без сжатия — для лёгкого PDF подставляем JPEG-копии (img/j/)."""
    from PIL import Image
    J = D / 'img' / 'j'; J.mkdir(parents=True, exist_ok=True)
    def rep(m):
        src = m.group(1); fp = (D / src).resolve()
        if not fp.exists(): return m.group(0)
        out = J / (fp.parent.name + '-' + fp.stem + '.jpg')
        if not out.exists() or out.stat().st_mtime < fp.stat().st_mtime:
            im = Image.open(fp).convert('RGB')
            if im.width > 1700: im = im.resize((1700, round(im.height * 1700 / im.width)), Image.LANCZOS)
            im.save(out, quality=84, optimize=False, progressive=True)
        return 'src="img/j/' + out.name + '"'
    return re.sub(r'src="([^"]+\.webp)"', rep, h)
(D / 'index.html').write_text(_to_jpg(_nb_all(''.join(html))), encoding='utf-8')
print('слайдов:', T)
