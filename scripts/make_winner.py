"""Generate assets/winner.svg (animated hackathon-winner banner).
Usage: python scripts/make_winner.py "Hackathon Name" "1st Place" "Project · short line"
"""
import random, sys
from xml.sax.saxutils import escape

name = sys.argv[1] if len(sys.argv) > 1 else "Your Hackathon Name"
place = sys.argv[2] if len(sys.argv) > 2 else "Winner"
sub = sys.argv[3] if len(sys.argv) > 3 else "Project name · what you built"
name, place, sub = map(escape, (name, place, sub))

W, H = 900, 160
F = "Segoe UI,Helvetica,Arial,sans-serif"
random.seed(7)
colors = ["#3fb950", "#f2cc60", "#58a6ff", "#bc8cff", "#ff7b72", "#56d364"]

confetti = []
for i in range(34):
    x = random.randint(20, W - 20)
    d = round(random.uniform(0, 4), 2)
    dur = round(random.uniform(3.2, 5.5), 2)
    w, h = random.choice([(6, 10), (5, 5), (8, 4)])
    c = random.choice(colors)
    rot = random.choice([-360, 360, 540])
    confetti.append(
        f'<g><rect x="{x}" y="-12" width="{w}" height="{h}" fill="{c}" opacity="0.9">'
        f'<animateTransform attributeName="transform" type="translate" values="0 0;{random.randint(-25,25)} {H+24}" dur="{dur}s" begin="{d}s" repeatCount="indefinite"/>'
        f'</rect>'
        f'<animateTransform attributeName="transform" additive="sum" type="rotate" values="0 {x} -6;{rot} {x} -6" dur="{dur}s" begin="{d}s" repeatCount="indefinite"/></g>'
    )

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Hackathon winner: {name}, {place}">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0d1117"/><stop offset="1" stop-color="#10261a"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe27a"/><stop offset="1" stop-color="#d29922"/></linearGradient>
<linearGradient id="shine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.5" stop-color="#fff" stop-opacity="0.14"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="#f2cc60" stop-opacity="0.45"/><stop offset="1" stop-color="#f2cc60" stop-opacity="0"/></radialGradient>
<clipPath id="card"><rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="10"/></clipPath>
</defs>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="10" fill="url(#bg)" stroke="#30363d"/>
<g clip-path="url(#card)">
{''.join(confetti)}
<rect x="-200" y="0" width="200" height="{H}" fill="url(#shine)"><animate attributeName="x" values="-200;{W}" dur="3.6s" repeatCount="indefinite"/></rect>
</g>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="10" fill="none" stroke="#f2cc60" stroke-width="2"><animate attributeName="opacity" values="0.15;0.9;0.15" dur="2.8s" repeatCount="indefinite"/></rect>

<!-- trophy -->
<g transform="translate(110 80)">
<circle r="62" fill="url(#glow)"><animate attributeName="r" values="52;66;52" dur="2.8s" repeatCount="indefinite"/></circle>
<g>
<path d="M-26 -38 H26 V-12 Q26 14 0 18 Q-26 14 -26 -12 Z" fill="url(#gold)"/>
<path d="M-26 -30 H-40 Q-42 -8 -22 -4" fill="none" stroke="#d29922" stroke-width="5" stroke-linecap="round"/>
<path d="M26 -30 H40 Q42 -8 22 -4" fill="none" stroke="#d29922" stroke-width="5" stroke-linecap="round"/>
<rect x="-5" y="18" width="10" height="14" fill="#d29922"/>
<rect x="-20" y="32" width="40" height="9" rx="3" fill="url(#gold)"/>
<path d="M0 -30 l4 9 10 1 -7.5 6.5 2.5 9.5 -9 -5.5 -9 5.5 2.5 -9.5 -7.5 -6.5 10 -1 z" fill="#0d1117" opacity="0.55"/>
<animateTransform attributeName="transform" type="translate" values="0 0;0 -6;0 0" dur="2.4s" repeatCount="indefinite"/>
</g>
</g>

<!-- sparkles -->
<g fill="#ffe27a">
<path d="M40 38 l3 7 7 3 -7 3 -3 7 -3 -7 -7 -3 7 -3z"><animate attributeName="opacity" values="0;1;0" dur="2s" repeatCount="indefinite"/></path>
<path d="M178 40 l2 5 5 2 -5 2 -2 5 -2 -5 -5 -2 5 -2z"><animate attributeName="opacity" values="0;1;0" dur="2s" begin="0.7s" repeatCount="indefinite"/></path>
<path d="M170 122 l3 6 6 3 -6 3 -3 6 -3 -6 -6 -3 6 -3z"><animate attributeName="opacity" values="0;1;0" dur="2s" begin="1.3s" repeatCount="indefinite"/></path>
</g>

<text x="215" y="48" font-size="13" fill="#f2cc60" font-weight="700" letter-spacing="4" font-family="{F}">HACKATHON WINNER<animate attributeName="opacity" values="0.6;1;0.6" dur="2.4s" repeatCount="indefinite"/></text>
<text x="215" y="90" font-size="34" fill="#e6edf3" font-weight="700" font-family="{F}">{name}</text>
<text x="215" y="118" font-size="18" fill="#3fb950" font-weight="600" font-family="{F}">{place}</text>
<text x="215" y="142" font-size="13" fill="#8b949e" font-family="{F}">{sub}</text>
</svg>'''

import os
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "winner.svg")
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, "w", encoding="utf-8").write(svg)
print("wrote", os.path.normpath(out))
