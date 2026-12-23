#!/usr/bin/env python3
"""Klatki ataku wojownika (podstawowy wygląd) -> assets15.js: h8a_w_<kierunek>, 4 klatki 206x128.

SE/SW: klatki 4-7 z arkusza bazowego (ATLAS.warrior w index.html), SW = odbicie.
S, N, NE: z klatki chodu wycinamy przedramię z mieczem i obracamy je w łokciu i nadgarstku; NW = odbicie NE.
Uruchom: python3 hero_src/build_attack.py [podgląd.png]
"""
import base64, io, json, math, os, re, sys
from PIL import Image, ImageChops, ImageDraw, ImageFilter

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
W, H, OX, SS = 206, 128, 19, 4          # OX: klatki chodu mają 168 px szerokości, środek zostaje ten sam


def read(name):
    with open(os.path.join(ROOT, name), encoding='utf8') as f:
        return f.read()


def png(b64):
    return Image.open(io.BytesIO(base64.b64decode(b64))).convert('RGBA')


ATLAS = png(re.search(r"const ATLAS=\{warrior:\{src:'data:image/png;base64,([^']+)'", read('index.html')).group(1))
A3 = read('assets3.js')


def walk(d, i=0):
    im = png(re.search(r'"h8_w_%s":\{"u":"data:image/png;base64,([^"]+)"' % d, A3).group(1))
    return im.crop((i * 168, 0, (i + 1) * 168, 128))


def poly(im, pts):
    m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).polygon(pts, fill=255)
    o = im.copy()
    o.putalpha(ImageChops.multiply(im.getchannel('A'), m))
    return o


def cut(im, pts):
    m = Image.new('L', im.size, 255)
    ImageDraw.Draw(m).polygon(pts, fill=0)
    o = im.copy()
    o.putalpha(ImageChops.multiply(im.getchannel('A'), m))
    return o


NE = walk('NE')
ELBOW, FIST, FA, SA = (95, 58), (105, 73), 56, -22
ARM = poly(NE, [(91, 65), (100, 57), (103, 58), (107, 67), (110, 69), (110, 76), (103, 79), (100, 76), (100, 71), (94, 68)])
SWORD = poly(NE, [(108, 62), (112, 62), (114, 67), (143, 56), (147, 56), (146, 61), (117, 75), (117, 81), (112, 80), (109, 71)])
_d = ImageDraw.Draw(SWORD)
_d.line([(98, 77), (111, 71)], fill=(58, 24, 30, 255), width=4)
_d.line([(98, 77), (111, 71)], fill=(120, 66, 40, 255), width=2)
SWORD.alpha_composite(poly(NE, [(92, 75), (98, 74), (99, 80), (93, 81)]))


def place(part, pivot, to, deg, sc=1.0):
    """Obraca część wokół pivot (deg zgodnie z ruchem wskazówek zegara na ekranie) i stawia pivot w punkcie to."""
    a = math.radians(deg)
    c, s = math.cos(a) / sc, math.sin(a) / sc
    big = part.resize((part.width * SS, part.height * SS), Image.NEAREST).convert('RGBa')
    tx, ty = to[0] * SS, to[1] * SS
    px, py = pivot[0] * SS, pivot[1] * SS
    m = (c, s, px - c * tx - s * ty, -s, c, py + s * tx - c * ty)
    out = big.transform((W * SS, H * SS), Image.AFFINE, m, Image.BILINEAR)
    return out.resize((W, H), Image.BOX).convert('RGBA')


def smear(c, r0, r1, a0, a1):
    """Smuga za ostrzem: jaśniejsza i szersza przy końcu ruchu (a1)."""
    im = Image.new('RGBA', (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    n = 40
    for i in range(n):
        k = (i + 1) / n
        a, b = (math.radians(a0 + (a1 - a0) * q) for q in (i / n, k))
        inner = r1 - (r1 - r0) * k
        pt = lambda r, t: ((c[0] + r * math.cos(t)) * SS, (c[1] + r * math.sin(t)) * SS)
        d.polygon([pt(inner, a), pt(r1, a), pt(r1, b), pt(inner, b)], fill=(214, 232, 246, int(190 * k)))
        d.polygon([pt(r1 - 2, a), pt(r1, a), pt(r1, b), pt(r1 - 2, b)], fill=(255, 255, 255, int(240 * k)))
    return im.resize((W, H), Image.BOX)


def lean(body, dx, dy, hip=74):
    """Wychylenie tułowia: przesunięcie rośnie od bioder w górę, stopy zostają na ziemi."""
    o = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for y in range(H):
        k = max(0, min(1, (hip - y) / 30))
        sx, sy = round(dx * k), round(dy * k)
        src = y - sy
        if 0 <= src < H:
            o.paste(body.crop((0, src, body.width, src + 1)), (OX + sx, y))
    return o


def frame(body, elbow, fa, sa, d=(0, 0), behind=False, arm=1.0, sm=None):
    e = (elbow[0] + OX + d[0], elbow[1] + d[1])
    ln = math.hypot(FIST[0] - ELBOW[0], FIST[1] - ELBOW[1]) * arm
    f = (e[0] + ln * math.cos(math.radians(fa)), e[1] + ln * math.sin(math.radians(fa)))
    o = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    b = lean(body, *d)
    if behind:
        o2 = o
    else:
        o2 = b
    if sm is not None:
        o2.alpha_composite(smear(f, 16, 42, sm, sa))
    o2.alpha_composite(place(SWORD, FIST, f, sa - SA))
    o2.alpha_composite(place(ARM, ELBOW, e, fa - FA, max(arm, .8)))
    if behind:
        o2.alpha_composite(b)
    return o2


def rig():
    s = cut(walk('S'), [(30, 55), (52, 55), (55, 58), (60, 59), (66, 62), (66, 66), (62, 70), (62, 84), (45, 84)])
    n = cut(walk('N'), [(109, 20), (130, 20), (130, 80), (102, 74), (100, 59), (107, 58), (110, 50)])
    ne = cut(NE, [(108, 54), (150, 50), (150, 84), (92, 84), (92, 74), (100, 73), (92, 66), (100, 57), (106, 58)])
    # odsłonięty bok kolczugi pod wyciętą dłonią
    under = Image.new('RGBA', ne.size, (0, 0, 0, 0))
    under.paste(NE.crop((80, 71, 92, 84)), (89, 71))
    under = poly(under, [(88, 70), (97, 70), (100, 84), (88, 84)])
    ImageDraw.Draw(under).line([(97, 70), (100, 84)], fill=(38, 26, 48, 255))
    under.alpha_composite(ne)
    ne = under
    E = (61, 57)
    S = [frame(s, E, -110, -125, (1, -1)),
         frame(s, E, 165, 160, (0, 0), sm=235),
         frame(s, E, 100, 88, (1, 3), sm=165),
         frame(s, E, 62, 42, (2, 3), sm=88)]
    E = (104, 55)
    N = [frame(n, E, 25, 38, (1, 1)),
         frame(n, E, -25, -28, (0, 0), behind=True, sm=38),
         frame(n, E, -58, -76, (0, -2), behind=True, arm=.8, sm=-24),
         frame(n, E, 20, -58, (0, 0))]
    E = (96, 58)
    Q = [frame(ne, E, -100, -140, (-2, 0)),
         frame(ne, E, -40, -52, (1, 0), sm=-135),
         frame(ne, E, 2, -8, (3, 1), sm=-62),
         frame(ne, E, 38, 30, (3, 2), sm=-10)]
    return S, N, Q


def flip(fs):
    return [f.transpose(Image.FLIP_LEFT_RIGHT) for f in fs]


def build():
    side = [ATLAS.crop((i * W, 0, (i + 1) * W, H)) for i in range(4, 8)]
    S, N, Q = rig()
    return {'S': S, 'SE': side, 'SW': flip(side), 'N': N, 'NE': Q, 'NW': flip(Q)}


if __name__ == '__main__':
    out, prev = {}, Image.new('RGBA', (W * 4, H * 6), (90, 90, 100, 255))
    for r, (k, fs) in enumerate(build().items()):
        sh = Image.new('RGBA', (W * 4, H), (0, 0, 0, 0))
        for i, f in enumerate(fs):
            sh.paste(f, (i * W, 0))
        prev.alpha_composite(sh, (0, r * H))
        b = io.BytesIO()
        sh.save(b, 'PNG', optimize=True)
        out['h8a_w_' + k] = {'u': 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode(), 'w': W, 'h': H, 'n': 4, 'hr': 4}
    with open(os.path.join(ROOT, 'assets15.js'), 'w') as f:
        f.write('window.ASSETS=Object.assign(window.ASSETS||{},' + json.dumps(out, separators=(',', ':')) + ');\n')
    if len(sys.argv) > 1:
        prev.resize((prev.width * 2, prev.height * 2), Image.NEAREST).save(sys.argv[1])
