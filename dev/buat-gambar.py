# -*- coding: utf-8 -*-
"""Membuat gambar placeholder kopi dalam format SVG.

Dibuat sendiri, jadi bebas atribusi, ukurannya kecil (2-4 KB), dan tetap
tajam saat dicetak. Tidak perlu internet.
"""
import os

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   'public', 'img')
os.makedirs(OUT, exist_ok=True)

# kode, warna gelap, warna terang, jumlah biji, label sudut
VARIAN = [
    ('rb-01', '#6B4A32', '#C79A62', 3, 'GRADE 1'),
    ('rb-02', '#7A5233', '#D3A46A', 4, 'NATURAL'),
    ('rb-03', '#54382A', '#B58553', 2, 'SEMI WASHED'),
    ('rb-04', '#8A5A38', '#E0B584', 5, 'HONEY'),
]


def biji(cx, cy, r, putar, isi, krem):
    rx = r * 0.72
    return (
        '<g transform="translate({cx} {cy}) rotate({p})">'
        '<ellipse rx="{rx:.1f}" ry="{r}" fill="{isi}"/>'
        '<path d="M0,{nr:.1f} C {k1:.1f},{k2:.1f} {k1:.1f},-{k2:.1f} 0,-{nr:.1f}" '
        'stroke="{krem}" stroke-width="{sw:.1f}" fill="none" stroke-linecap="round" '
        'opacity="0.85"/>'
        '</g>'
    ).format(cx=cx, cy=cy, p=putar, rx=rx, r=r, isi=isi,
             nr=r * 0.86, k1=r * 0.26, k2=r * 0.42, krem=krem, sw=max(2.0, r * 0.10))


def buat_svg(kode, gelap, terang, jml, label):
    W, H = 800, 500
    krem = '#F6E9D8'

    # posisi biji dibuat tetap agar hasilnya bisa diprediksi
    posisi = {
        2: [(330, 250, 92, -12), (470, 262, 74, 16)],
        3: [(300, 258, 84, -14), (410, 232, 98, 6), (516, 268, 70, 22)],
        4: [(280, 250, 74, -18), (378, 228, 92, 2), (476, 244, 86, 14), (566, 268, 64, 26)],
        5: [(262, 254, 66, -20), (352, 230, 84, -4), (446, 224, 96, 6),
            (540, 244, 80, 18), (620, 268, 60, 28)],
    }[jml]

    biji_svg = '\n    '.join(
        biji(x, y, r, p, gelap, krem) for x, y, r, p in posisi
    )

    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Ilustrasi kopi {label}">
  <defs>
    <linearGradient id="latar" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{krem}"/>
      <stop offset="55%" stop-color="{terang}" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="{terang}" stop-opacity="0.9"/>
    </linearGradient>
    <radialGradient id="sorot" cx="0.28" cy="0.2" r="0.85">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </radialGradient>
    <pattern id="garis" width="22" height="22" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">
      <line x1="0" y1="0" x2="0" y2="22" stroke="{gelap}" stroke-width="2" opacity="0.05"/>
    </pattern>
  </defs>

  <rect width="{W}" height="{H}" fill="url(#latar)"/>
  <rect width="{W}" height="{H}" fill="url(#garis)"/>
  <rect width="{W}" height="{H}" fill="url(#sorot)"/>

  <!-- lingkaran latar -->
  <circle cx="640" cy="120" r="150" fill="{gelap}" opacity="0.05"/>
  <circle cx="140" cy="420" r="120" fill="{gelap}" opacity="0.06"/>

  <!-- biji kopi -->
  <g>
    {biji_svg}
  </g>

  <!-- label sudut -->
  <g>
    <rect x="28" y="28" rx="7" width="{lw}" height="30" fill="{gelap}" opacity="0.90"/>
    <text x="{lx}" y="48" font-family="Segoe UI, Arial, sans-serif" font-size="14"
          font-weight="600" fill="#FBF5EC" text-anchor="middle" letter-spacing="1.2">{label}</text>
  </g>

  <!-- garis dasar -->
  <rect x="28" y="{by}" width="{bw}" height="3" rx="1.5" fill="{gelap}" opacity="0.18"/>
</svg>
'''.format(W=W, H=H, krem=krem, terang=terang, gelap=gelap,
             biji_svg=biji_svg, label=label,
             lw=len(label) * 9 + 34, lx=28 + (len(label) * 9 + 34) / 2,
             by=H - 46, bw=W - 56)


for kode, gelap, terang, jml, label in VARIAN:
    isi = buat_svg(kode, gelap, terang, jml, label)
    path = os.path.join(OUT, 'kopi-%s.svg' % kode)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(isi)
    print('%-22s %5.1f KB' % ('kopi-%s.svg' % kode, len(isi.encode()) / 1024))
