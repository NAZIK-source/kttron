#!/usr/bin/env python3
"""Анимация водопада на главном экране главных ru/kz/tg/uz: сплошной поток по сбросу плотины, пена, брызги, туман, птица.
На компьютере слой лежит поверх фона hero-dam (повторяет его кадрирование), на телефоне — отдельная полоса под текстом.
Стили — в assets/kt-ux.css. Повторный запуск ничего не меняет."""
import re
ROOT = __import__('pathlib').Path(__file__).resolve().parent.parent
S, E = '<!--kt:water-->', '<!--/kt:water-->'
BIRD = ('<svg class="kw-bird" viewBox="0 0 40 16" width="40" height="16"><path fill="#eaf6ff">'
        '<animate attributeName="d" dur=".7s" repeatCount="indefinite" calcMode="spline" keySplines=".4 0 .6 1;.4 0 .6 1" '
        'values="M0 5Q10 0 20 8Q30 0 40 5Q30 5 20 11Q10 5 0 5Z;M0 11Q10 10 20 8Q30 10 40 11Q30 7 20 11Q10 7 0 11Z;M0 5Q10 0 20 8Q30 0 40 5Q30 5 20 11Q10 5 0 5Z"/></path></svg>')
DROPS = ''.join(f'<i class="kw-d kw-d{n}"></i>' for n in range(1, 7))
BLOCK = (S + '<div class="kw" aria-hidden="true"><div class="kw-box">'
         '<div class="kw-fall"><i class="kw-s kw-halo"></i><i class="kw-s kw-s1"></i><i class="kw-s kw-s2"></i><i class="kw-s kw-s3"></i></div>'
         '<i class="kw-mist"></i><i class="kw-mist kw-mist2"></i><i class="kw-foam"></i><i class="kw-foam kw-foam2"></i>' + DROPS +
         '<div class="kw-fly"><div class="kw-bob">' + BIRD + '</div></div></div></div>' + E)
for f in ['index.html', 'kz/index.html', 'tg/index.html', 'uz/index.html']:
    p = ROOT / f
    s = p.read_text(encoding='utf8')
    s = re.sub(re.escape(S) + r'.*?' + re.escape(E), '', s, flags=re.S)
    a = s.index('<section class="hero">')
    b = s.index('</section>', a)
    s = s[:b] + BLOCK + '\n      ' + s[b:]
    s = re.sub(r'kt-ux\.css\?v=\d+', 'kt-ux.css?v=11', s)
    p.write_text(s, encoding='utf8')
print('ok')
