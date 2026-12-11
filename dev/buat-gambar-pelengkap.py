# -*- coding: utf-8 -*-
"""Gambar pelengkap: cadangan, favicon, dan dekorasi hero."""
import os

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   'public', 'img')
os.makedirs(OUT, exist_ok=True)

GELAP = '#6B4A32'
KREM = '#F6E9D8'


def biji(cx, cy, r, putar, isi=GELAP, krem=KREM, op=1.0):
    return (
        '<g transform="translate({cx} {cy}) rotate({p})" opacity="{op}">'
        '<ellipse rx="{rx:.1f}" ry="{r}" fill="{isi}"/>'
        '<path d="M0,{nr:.1f} C {k1:.1f},{k2:.1f} {k1:.1f},-{k2:.1f} 0,-{nr:.1f}" '
        'stroke="{krem}" stroke-width="{sw:.1f}" fill="none" stroke-linecap="round" '
        'opacity="0.85"/></g>'
    ).format(cx=cx, cy=cy, p=putar, rx=r * 0.72, r=r, isi=isi, krem=krem,
             nr=r * 0.86, k1=r * 0.26, k2=r * 0.42, sw=max(2.0, r * 0.10), op=op)


# ---------------------------------------------------------- gambar cadangan
cadangan = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" width="800" height="500" role="img" aria-label="Ilustrasi kopi">
  <defs>
    <linearGradient id="l" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{k}"/>
      <stop offset="100%" stop-color="#DCC4A6"/>
    </linearGradient>
    <pattern id="g" width="22" height="22" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">
      <line x1="0" y1="0" x2="0" y2="22" stroke="{d}" stroke-width="2" opacity="0.05"/>
    </pattern>
  </defs>
  <rect width="800" height="500" fill="url(#l)"/>
  <rect width="800" height="500" fill="url(#g)"/>
  <circle cx="640" cy="120" r="150" fill="{d}" opacity="0.05"/>
  {biji}
  <rect x="28" y="28" rx="7" width="92" height="30" fill="{d}" opacity="0.9"/>
  <text x="74" y="48" font-family="Segoe UI, Arial, sans-serif" font-size="14" font-weight="600"
        fill="#FBF5EC" text-anchor="middle" letter-spacing="1.2">KOPI</text>
</svg>
'''.format(k=KREM, d=GELAP, biji=biji(400, 250, 96, -6))

# ------------------------------------------------------------------ favicon
favicon = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">
  <rect width="64" height="64" rx="14" fill="{d}"/>
  <g transform="translate(32 32) rotate(24)">
    <ellipse rx="13.5" ry="19" fill="{k}"/>
    <path d="M0,16.5 C 5.5,8 5.5,-8 0,-16.5" stroke="{d}" stroke-width="2.6"
          fill="none" stroke-linecap="round" opacity="0.75"/>
  </g>
</svg>
'''.format(d=GELAP, k=KREM)

# ---------------------------------------------------------- dekorasi hero
hero = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 620" width="900" height="620" aria-hidden="true">
  <g opacity="0.5">
    {b1}
    {b2}
    {b3}
  </g>
  <!-- karung kopi sederhana -->
  <g transform="translate(470 300) rotate(-8)" opacity="0.35">
    <path d="M-96,-150 C -70,-168 70,-168 96,-150 C 112,-60 118,60 104,140
             C 60,158 -60,158 -104,140 C -118,60 -112,-60 -96,-150 Z"
          fill="{d}" opacity="0.55"/>
    <path d="M-96,-150 C -70,-168 70,-168 96,-150" stroke="{k}" stroke-width="6"
          fill="none" opacity="0.6"/>
    <text x="0" y="10" font-family="Segoe UI, Arial, sans-serif" font-size="30"
          font-weight="700" fill="{k}" text-anchor="middle" opacity="0.85">KOPI</text>
  </g>
</svg>
'''.format(
    d=GELAP, k=KREM,
    b1=biji(150, 180, 62, -22, op=0.55),
    b2=biji(250, 430, 44, 14, op=0.45),
    b3=biji(760, 150, 52, 28, op=0.4),
)

for nama, isi in (('kopi-cadangan.svg', cadangan), ('favicon.svg', favicon),
                  ('hero-dekor.svg', hero)):
    with open(os.path.join(OUT, nama), 'w', encoding='utf-8') as f:
        f.write(isi)
    print('%-22s %5.1f KB' % (nama, len(isi.encode()) / 1024))
