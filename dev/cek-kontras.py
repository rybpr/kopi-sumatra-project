# -*- coding: utf-8 -*-
"""Hitung rasio kontras WCAG untuk pasangan warna tema kopi."""


def lum(hexwarna):
    h = hexwarna.lstrip('#')
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = f(r), f(g), f(b)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def kontras(a, b):
    l1, l2 = sorted((lum(a), lum(b)), reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


BG = '#faf5ee'
CARD = '#fffcf8'
SURFACE = '#f2e7da'

PASANGAN = [
    ('teks utama di latar', '#2b211a', BG, 4.5),
    ('teks utama di kartu', '#2b211a', CARD, 4.5),
    ('teks redup di kartu', '#6e5d4e', CARD, 4.5),
    ('teks redup di latar', '#6e5d4e', BG, 4.5),
    ('teks redup di permukaan', '#6e5d4e', SURFACE, 4.5),
    ('tautan cokelat di kartu', '#7a5233', CARD, 4.5),
    ('tautan cokelat di latar', '#7a5233', BG, 4.5),
    ('tombol: teks di atas cokelat', '#fdf8f2', '#7a5233', 4.5),
    ('tombol hover', '#fdf8f2', '#63412a', 4.5),
    ('pil cokelat: teks', '#5c3d26', '#f3e6d7', 4.5),
    ('pil karamel: teks', '#7a5535', '#f9eedd', 4.5),
    ('pil peringatan: teks', '#8a5a12', '#fdf3e3', 4.5),
    ('alert ok: teks', '#4a5a2e', '#eff2e6', 4.5),
    ('alert galat: teks', '#8f3020', '#fbefec', 4.5),
    ('footer: teks', '#e8ded4', '#2a1d15', 4.5),
    ('footer: sub', '#b3a294', '#2a1d15', 4.5),
    ('footer: tautan', '#e3d2c1', '#2a1d15', 4.5),
    ('badge keranjang', '#ffffff', '#7a5233', 4.5),
]

print('%-32s %7s %6s %s' % ('pasangan', 'rasio', 'target', 'hasil'))
print('-' * 60)
gagal = 0
for nama, fg, bg, target in PASANGAN:
    r = kontras(fg, bg)
    ok = r >= target
    if not ok:
        gagal += 1
    print('%-32s %6.2f:1 %6.1f  %s' % (nama, r, target, 'OK' if ok else 'GAGAL'))

print('-' * 60)
print('gagal: %d dari %d' % (gagal, len(PASANGAN)))
