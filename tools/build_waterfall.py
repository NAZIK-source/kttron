#!/usr/bin/env python3
"""Анимация водопада на главном экране главных ru/kz/tg/uz: струи, пена, туман и пролетающая птица.
Слой лежит в .hero-stage поверх фона hero-dam и повторяет его кадрирование (cover, 50% 48%). Стили — в assets/kt-ux.css.
Повторный запуск ничего не меняет."""
import re
ROOT = __import__('pathlib').Path(__file__).resolve().parent.parent
S, E = '<!--kt:water-->', '<!--/kt:water-->'
BIRD = ('<svg class="kw-bird" viewBox="0 0 40 16" width="40" height="16"><path fill="#eaf6ff">'
        '<animate attributeName="d" dur=".7s" repeatCount="indefinite" calcMode="spline" keySplines=".4 0 .6 1;.4 0 .6 1" '
        'values="M0 5Q10 0 20 8Q30 0 40 5Q30 5 20 11Q10 5 0 5Z;M0 11Q10 10 20 8Q30 10 40 11Q30 7 20 11Q10 7 0 11Z;M0 5Q10 0 20 8Q30 0 40 5Q30 5 20 11Q10 5 0 5Z"/></path></svg>')
BLOCK = (S + '<div class="kw" aria-hidden="true"><div class="kw-box">'
         '<div class="kw-fall"><i class="kw-s kw-s1"></i><i class="kw-s kw-s2"></i><i class="kw-s kw-s3"></i></div>'
         '<i class="kw-foam"></i><i class="kw-foam kw-foam2"></i>'
         '<i class="kw-mist"></i><i class="kw-mist kw-mist2"></i><i class="kw-mist kw-mist3"></i>'
         '<div class="kw-fly"><div class="kw-bob">' + BIRD + '</div></div></div></div>' + E)
for f in ['index.html', 'kz/index.html', 'tg/index.html', 'uz/index.html']:
    p = ROOT / f
    s = p.read_text(encoding='utf8')
    s = re.sub(re.escape(S) + r'.*?' + re.escape(E), '', s, flags=re.S)
    m = '<div class="hero-orb"></div>'
    assert s.count(m) == 1, f
    s = s.replace(m, m + BLOCK)
    s = s.replace('kt-ux.css?v=9', 'kt-ux.css?v=10')
    p.write_text(s, encoding='utf8')
print('ok')
