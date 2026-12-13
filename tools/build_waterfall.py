#!/usr/bin/env python3
"""Анимация водопада на главном экране главных ru/kz/tg/uz: сплошной поток по сбросу плотины, пена, брызги, туман, стая птиц.
На компьютере слой лежит поверх фона hero-dam (повторяет его кадрирование), на телефоне — отдельная полоса под текстом.
Стили — в assets/kt-ux.css. Повторный запуск ничего не меняет."""
import re
ROOT = __import__('pathlib').Path(__file__).resolve().parent.parent
S, E = '<!--kt:water-->', '<!--/kt:water-->'
# стая: 7 птиц клином, у каждой свой взмах (SMIL, смещение begin)
import random
_r = random.Random(7)
_V = [(160, 40, 1), (135, 27, .92), (135, 53, .92), (110, 14, .84), (110, 66, .84), (85, 1, .76), (85, 79, .76)]
_PATHS = ''.join(
    f'<path fill="#eaf6ff" transform="translate({x - 20 * k:.1f} {y}) scale({k})">'
    f'<animate attributeName="d" dur="{0.62 + 0.04 * i:.2f}s" begin="-{0.13 * i:.2f}s" repeatCount="indefinite" calcMode="spline" '
    'keySplines=".4 0 .6 1;.4 0 .6 1" '
    'values="M0 5Q10 0 20 8Q30 0 40 5Q30 5 20 11Q10 5 0 5Z;M0 11Q10 10 20 8Q30 10 40 11Q30 7 20 11Q10 7 0 11Z;M0 5Q10 0 20 8Q30 0 40 5Q30 5 20 11Q10 5 0 5Z"/></path>'
    for i, (x, y, k) in enumerate(_V))
BIRD = f'<svg class="kw-bird" viewBox="0 0 200 90" width="200" height="90">{_PATHS}</svg>'
STREAKS = ''.join(f'<i class="kw-s kw-t" style="left:{l}%;width:{w}%;--pd:{_r.randint(56, 96)}px;--ad:-{_r.uniform(0, .5):.2f}s{";transform:rotate(%sdeg)" % rot if rot else ""}"></i>'
                  for l, w, rot in [(63.8, 1.2, 0), (65.3, 1.5, 0), (67.0, 1.2, 0), (68.6, 1.6, 0), (70.5, 1.3, 9), (72.4, 1.6, 12), (74.4, 1.4, 14), (76.3, 1.5, 14)])
FOAMB = ''.join(
    f'<i class="kw-fb" style="--x:{x};--y:{y};--s:{s};--t:{t}s;--dl:-{d}s"></i>'
    for x, y, s, t, d in [(_r.uniform(62, 77), _r.uniform(80.5, 87), _r.uniform(1.4, 3.0), round(_r.uniform(.9, 2.2), 2), round(_r.uniform(0, 2), 2)) for _ in range(20)])
DROPS = ''.join(
    f'<i class="kw-d" style="left:{_r.uniform(63, 77):.1f}%;--dx:{_r.uniform(-6, 6):.1f}cqw;--up:-{_r.uniform(2, 6):.1f}cqw;--r:{_r.uniform(.3, .75):.2f};--t:{_r.uniform(1, 1.8):.2f}s;animation-delay:-{_r.uniform(0, 1.6):.2f}s"></i>'
    for _ in range(14))
BLOCK = (S + '<div class="kw" aria-hidden="true"><div class="kw-box">'
         '<div class="kw-fall"><i class="kw-s kw-halo"></i><i class="kw-s kw-s1"></i><i class="kw-s kw-s2"></i><i class="kw-s kw-s3"></i>' + STREAKS + '</div>'
         '<i class="kw-mist"></i><i class="kw-mist kw-mist2"></i><i class="kw-foam"></i><i class="kw-foam kw-foam2"></i><i class="kw-line"></i>' + FOAMB + DROPS +
         '<div class="kw-fly"><div class="kw-bob">' + BIRD + '</div></div>'
         '<div class="kw-fly kw-fly2"><div class="kw-bob">' + BIRD + '</div></div></div></div>' + E)
for f in ['index.html', 'kz/index.html', 'tg/index.html', 'uz/index.html']:
    p = ROOT / f
    s = p.read_text(encoding='utf8')
    s = re.sub(re.escape(S) + r'.*?' + re.escape(E), '', s, flags=re.S)
    a = s.index('<section class="hero">')
    b = s.index('</section>', a)
    s = s[:b] + BLOCK + '\n      ' + s[b:]
    s = re.sub(r'kt-ux\.css\?v=\d+', 'kt-ux.css?v=13', s)
    p.write_text(s, encoding='utf8')
print('ok')
