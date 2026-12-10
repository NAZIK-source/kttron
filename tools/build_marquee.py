#!/usr/bin/env python3
"""Бегущая лента всех материалов на главных ru/kz/tg/uz (перед блоком «С чего начать на объекте»).
Берёт фото, названия и ссылки из каталога той же страницы. Запускать после prerender_langs.js; повторный запуск ничего не меняет."""
import re, html
ROOT = __import__('pathlib').Path(__file__).resolve().parent.parent
TITLES = {'index.html': 'Все материалы КТ ТРОН', 'kz/index.html': 'КТ ТРОН барлық материалдары',
          'tg/index.html': 'Ҳамаи маводҳои КТ ТРОН', 'uz/index.html': 'KT TRON barcha materiallari'}
S, E = '<!--kt:marquee-->', '<!--/kt:marquee-->'
for f, title in TITLES.items():
    p = ROOT / f
    s = p.read_text(encoding='utf8')
    s = re.sub(re.escape(S) + r'.*?' + re.escape(E) + r'\n\s*', '', s, flags=re.S)
    cards = []
    for a in re.findall(r'<article class="product">.*?</article>', s, re.S):
        img = re.search(r'<img src="(/images/[^"]+)" alt="([^"]*)"', a)
        href = re.search(r'href="(/materials/[^"]+)"', a)
        if not (img and href): continue
        src, name = img.groups()
        cards.append(f'<a class="mq-card" href="{href.group(1)}"><img src="{src}" alt="{name}" loading="lazy" width="160" height="130"><span>{name}</span></a>')
    assert len(cards) == 50, (f, len(cards))
    one = ''.join(cards)
    dup = one.replace('<a class="mq-card"', '<a class="mq-card" tabindex="-1" aria-hidden="true"')
    block = (f'{S}<section class="mq" aria-label="{html.escape(title)}"><p class="mq-title">{html.escape(title)}</p>'
             f'<div class="mq-track"><div class="mq-row">{one}{dup}</div></div></section>{E}\n      ')
    m = '<section class="section solutions" id="solutions">'
    assert s.count(m) == 1, f
    s = s.replace(m, block + m)
    p.write_text(s, encoding='utf8')
print('ok')
