"""
Draws the two City Energy Partnerships source logos in tools/brand/:

    cep-logo-light.png   dark wordmark, for white and light backgrounds
    cep-logo-dark.png    white wordmark, for the footer and share card

A round teal mark holding a small city skyline under a gold sun, then the
two-line wordmark. 900 x 300, transparent. Replace these two files with a
designed logo whenever one exists, then run tools/make_brand.py.

    python3 tools/make_logo_source.py && python3 tools/make_brand.py
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
TEAL = (14, 110, 107)
TEAL_LT = (126, 214, 200)
INK = (15, 46, 58)
SUN = (245, 179, 53)
S = 3  # draw at 3x and scale down for clean edges

BOLD = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
MED = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'


def mark(d, ox, oy, r, ring):
    d.ellipse([ox - r, oy - r, ox + r, oy + r], fill=TEAL)
    if ring:
        d.ellipse([ox - r, oy - r, ox + r, oy + r], outline=TEAL_LT, width=4 * S)
    d.ellipse([ox + 0.30 * r, oy - 0.80 * r, ox + 0.60 * r, oy - 0.50 * r], fill=SUN)
    base = oy + 0.52 * r
    # (left, width, height) as fractions of r: a varied skyline, one tower with a spire
    blocks = [(-0.62, 0.20, 0.42), (-0.40, 0.22, 0.78), (-0.16, 0.20, 0.58), (0.06, 0.24, 1.02), (0.32, 0.20, 0.50)]
    for lx, w, h in blocks:
        d.rectangle([ox + lx * r, base - h * r, ox + (lx + w) * r, base], fill=(255, 255, 255))
    d.rectangle([ox + 0.17 * r, base - 1.18 * r, ox + 0.19 * r, base - 1.02 * r], fill=(255, 255, 255))
    d.rectangle([ox - 0.70 * r, base, ox + 0.70 * r, base + 0.06 * r], fill=(255, 255, 255))


def draw(word, accent, ring):
    W, H = 900 * S, 300 * S
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    mark(d, 150 * S, 150 * S, 118 * S, ring)
    big = ImageFont.truetype(BOLD, 78 * S)
    small = ImageFont.truetype(MED, 64 * S)
    d.text((300 * S, 62 * S), 'City Energy', font=big, fill=word)
    d.text((302 * S, 156 * S), 'Partnerships', font=small, fill=accent)
    return im.resize((900, 300), Image.LANCZOS)


if __name__ == '__main__':
    os.makedirs(os.path.join(HERE, 'brand'), exist_ok=True)
    draw(INK, TEAL, False).save(os.path.join(HERE, 'brand', 'cep-logo-light.png'))
    draw((255, 255, 255), TEAL_LT, True).save(os.path.join(HERE, 'brand', 'cep-logo-dark.png'))
    print('wrote tools/brand/cep-logo-light.png and cep-logo-dark.png')
