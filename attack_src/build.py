"""Efekty ataków i umiejętności klas -> assets17.js i assets18.js (umiejętności od poziomu, arkusze extra_*) (źródła: attack_src/src, grafiki użytkownika).

Każda klatka jest wyśrodkowana na punkcie, w którym gra ją rysuje i wokół którego ją obraca
(grot strzały, środek kuli, środek wybuchu, środek okręgu cięcia). Skala: HR pikseli na piksel świata.
Klucze (z przedrostkiem k_): fb0-3 pociski maga, fe0-3 ich wybuchy, ar0-3 strzały, ah0-1 trafienia strzał, av strzała Salwy, ab błysk Salwy,
sl0-3 cięcia, wh wir, nv nowa, hs / hw / hi trafienia (miecz, wir, lód), fz lód pod nogami, mt / mi / mc / mo meteor.
assets18.js: sm/sr/sc/sf uderzenie w ziemię, sh/sx/st/so cios tarczą i gwiazdki, lb/li/lr/lf piorun, pa/ps/pc/pf zatruta strzała i chmura, rf/rd/rs/ro deszcz strzał.
Użycie: python3 attack_src/build.py   (potrzebne: pillow, numpy, scipy)
"""
import base64, io, json, os
import numpy as np
from PIL import Image
from scipy import ndimage as nd

HERE = os.path.dirname(os.path.abspath(__file__)); SRC = HERE + '/src/'
HR = 4
OUT = {}


def key(im):
    """Wycina magentę: RGBA float 0..1, brzegi odczyszczone z różu."""
    a = np.asarray(im.convert('RGB')).astype(np.float32) / 255
    m = np.minimum(a[..., 0], a[..., 2]) - a[..., 1]
    hard = m > .72; near = nd.binary_dilation(hard, iterations=3)
    al = np.ones(m.shape, np.float32)
    al[near] = np.clip(1 - (m[near] - .12) / .6, 0, 1); al[hard] = 0
    rgb = np.clip((a - (1 - al[..., None]) * np.array([1, 0, 1], np.float32)) / np.maximum(al[..., None], .05), 0, 1)
    return np.dstack([rgb, al])


class Sheet:
    """Arkusz pocięty na komórki; element wystający za komórkę zostaje w całości przy swojej klatce."""
    def __init__(s, name, rows, cols, cuty=None):
        s.A = key(Image.open(SRC + name + '.webp')); H, W = s.A.shape[:2]
        s.rows, s.cols, s.ch, s.cw = rows, cols, H / rows, W / cols
        s.lab, n = nd.label(s.A[..., 3] > .3, np.ones((3, 3)))
        idx = np.arange(1, n + 1); s.size = np.r_[0, nd.sum(s.lab > 0, s.lab, idx)]
        c = np.array(nd.center_of_mass(s.lab > 0, s.lab, idx)); s.box = [None] + nd.find_objects(s.lab)
        s.own = np.full(n + 1, -1)
        s.own[1:] = (c[:, 0] > cuty if cuty else np.clip(c[:, 0] // s.ch, 0, rows - 1)) * cols + np.clip(c[:, 1] // s.cw, 0, cols - 1)
        near = nd.distance_transform_edt(s.lab == 0, return_distances=True, return_indices=True)
        s.cellmap = np.where(near[0] < 4, s.own[s.lab[tuple(near[1])]], -1)
        for i in range(1, n + 1):
            b = s.box[i]
            if b[1].stop - b[1].start > s.cw * 1.15 or b[0].stop - b[0].start > s.ch * 1.15: print('  UWAGA zlany element', name, b)

    def comps(s, r, c): return [i for i in np.where(s.own == r * s.cols + c)[0] if i]

    def big(s, r, c):
        """x0, y0, x1, y1 największego elementu klatki."""
        b = s.box[max(s.comps(r, c), key=lambda i: s.size[i])]; return b[1].start, b[0].start, b[1].stop, b[0].stop

    def allbox(s, r, c):
        B = [s.box[i] for i in s.comps(r, c) if s.size[i] > 6]
        if not B: x, y = int((c + .5) * s.cw), int((r + .5) * s.ch); return x, y, x + 1, y + 1
        return min(b[1].start for b in B), min(b[0].start for b in B), max(b[1].stop for b in B), max(b[0].stop for b in B)

    def org(s, r, c): return c * s.cw, r * s.ch

    def cut(s, k, r, anch, ppw, cols=None, colors=255):
        """anch: punkt (x, y) na arkuszu dla każdej klatki; ppw: piksele arkusza na piksel świata."""
        cols = list(range(s.cols)) if cols is None else cols
        half = [0, 0]
        for (rr, c), (ax, ay) in zip([(r, c) if s.rows > 2 else divmod(c, s.cols) for c in cols], anch):
            x0, y0, x1, y1 = s.allbox(rr, c)
            half = [max(half[0], ax - x0, x1 - ax), max(half[1], ay - y0, y1 - ay)]
        hw, hh = int(half[0]) + 4, int(half[1]) + 4; w, h = [max(2, round(2 * q * HR / ppw / 2) * 2) for q in (hw, hh)]
        fr = []
        for (rr, c), (ax, ay) in zip([(r, c) if s.rows > 2 else divmod(c, s.cols) for c in cols], anch):
            P = 300; x, y = round(ax) - hw, round(ay) - hh
            own = np.pad(s.cellmap == rr * s.cols + c, P)[y + P:y + P + 2 * hh, x + P:x + P + 2 * hw]
            g = np.pad(s.A, ((P, P), (P, P), (0, 0)))[y + P:y + P + 2 * hh, x + P:x + P + 2 * hw].copy()
            g[..., 3] *= own; p = np.dstack([g[..., :3] * g[..., 3:], g[..., 3]])
            q = np.dstack([np.asarray(Image.fromarray(p[..., i].astype(np.float32), 'F').resize((w, h), Image.LANCZOS)) for i in range(4)])
            al = np.clip(q[..., 3], 0, 1); rgb = np.clip(q[..., :3] / np.maximum(al, 1e-3)[..., None], 0, 1); al[al < .04] = 0
            fr.append(Image.fromarray((np.dstack([rgb * (al > 0)[..., None], al]) * 255 + .5).astype(np.uint8), 'RGBA'))
        st = Image.new('RGBA', (w * len(fr), h))
        for i, f in enumerate(fr): st.paste(f, (i * w, 0))
        b = io.BytesIO(); st.quantize(colors, method=Image.FASTOCTREE).save(b, 'PNG', optimize=True)
        OUT['k_' + k] = dict(u='data:image/png;base64,' + base64.b64encode(b.getvalue()).decode(), w=w, h=h, n=len(fr), hr=HR)
        print(k, f'{w}x{h}', 'świat %.0fx%.0f' % (w / HR, h / HR), len(b.getvalue()) // 1024, 'KB')

    def mid(s, r, c):
        x0, y0, x1, y1 = s.big(r, c); return (x0 + x1) / 2, (y0 + y1) / 2

    def same(s, r, c0, p):
        """Punkt p klatki c0 przeniesiony w to samo miejsce każdej komórki rzędu."""
        return [(p[0] + (c - c0) * s.cw, p[1]) for c in range(s.cols)]


# pociski maga: środek kuli = prawa krawędź minus promień
S = Sheet('mage_bolts', 4, 6)
for r, rad in enumerate((26, 40, 42, 48)):
    S.cut(f'fb{r}', r, [(S.big(r, c)[2] - rad, S.mid(r, c)[1]) for c in range(6)], 7.2)
S = Sheet('mage_hits', 4, 6)
for r in range(4): S.cut(f'fe{r}', r, S.same(r, 2, S.mid(r, 2)), 5)

# strzały: 4 px przed grotem jest punkt trafienia
S = Sheet('archer_arrows', 4, 6)
for r in range(4): S.cut(f'ar{r}', r, [(S.big(r, c)[2] - 18, S.mid(r, c)[1]) for c in range(6)], 9)
S = Sheet('archer_hits', 4, 6)
for r in (0, 1): S.cut(f'ah{r}', r, S.same(r, 2, S.mid(r, 2)), 8)
S.cut('av', 2, [(S.big(2, c)[2] - 18, S.mid(2, 2)[1]) for c in range(6)], 7.5)
x0, y0, x1, y1 = S.allbox(3, 2); S.cut('ab', 3, S.same(3, 2, (x0, y0 + (y1 - y0) * .62)), 6)

# cięcia: środek okręgu z dopasowania do zewnętrznej (prawej) krawędzi najszerszej klatki
S = Sheet('warrior_slashes', 4, 6)
for r in range(4):
    x0, y0, x1, y1 = S.big(r, 2); m = S.cellmap == r * 6 + 2; Y = np.arange(y0 + 8, y1 - 8); X = np.array([np.where(m[y])[0].max() for y in Y])
    q = np.linalg.lstsq(np.c_[2 * X, 2 * Y, np.ones(len(X))], X ** 2 + Y ** 2, rcond=None)[0]; R = np.sqrt(q[2] + q[0] ** 2 + q[1] ** 2)
    print('  łuk', r, 'promień %.0f' % R); S.cut(f'sl{r}', r, S.same(r, 2, (q[0], q[1])), R / 27)

S = Sheet('warrior_whirl', 2, 3)
B = [S.allbox(*divmod(c, 3)) for c in range(6)]; M = [((b[0] + b[2]) / 2, (b[1] + b[3]) / 2) for b in B]; M[0] = (M[1][0] - S.cw, M[1][1])
S.cut('wh', 0, M, (B[2][2] - B[2][0]) / 88, cols=range(6))
S = Sheet('mage_nova', 2, 3, 460)  # dolny rząd wchodzi wyżej niż połowa arkusza
B = [S.big(*divmod(c, 3)) for c in range(6)]; M = [((b[0] + b[2]) / 2, (b[1] + b[3]) / 2) for b in B]
for c in (4, 5): M[c] = (M[3][0] + (c - 3) * S.cw, M[3][1])
S.cut('nv', 0, M, (B[3][2] - B[3][0]) / 138, cols=range(6))

S = Sheet('hits', 4, 6)
for r, k, p in ((0, 'hs', 8), (1, 'hw', 7.5), (2, 'hi', 8)): S.cut(k, r, S.same(r, 2, S.mid(r, 2)), p)
S.cut('fz', 3, [S.mid(3, c) for c in range(6)], 7)

# meteor: skała w lewym dolnym rogu, wybuch i krater stoją na ziemi
S = Sheet('meteor', 4, 6)
S.cut('mt', 0, [(S.big(0, c)[0] + 48, S.big(0, c)[3] - 48) for c in range(6)], 5.5)
x0, y0, x1, y1 = S.big(1, 2); S.cut('mi', 1, S.same(1, 2, ((x0 + x1) / 2, y1 - 22)), 5.5)
for r, k in ((2, 'mc'), (3, 'mo')): S.cut(k, r, [((S.big(r, c)[0] + S.big(r, c)[2]) / 2, S.big(r, c)[3] - 36) for c in range(6)], 7)

open(HERE + '/../assets17.js', 'w').write('Object.assign(window.ASSETS,' + json.dumps(OUT, separators=(',', ':')) + ');\n')
print('assets17.js', os.path.getsize(HERE + '/../assets17.js'), 'B')
# ---------- umiejętności od poziomu (assets18.js) ----------
FIRST = len(OUT)
def bottom(s, r, c, up):
    """Środek dolnej części największego elementu klatki (punkt na ziemi)."""
    x0, y0, x1, y1 = s.big(r, c); ys, xs = np.where(s.cellmap[y1 - 24:y1, x0:x1] == r * s.cols + c); return x0 + xs.mean(), y1 - up
def rowbox(s, r, c): x0, y0, x1, y1 = s.big(r, c); return x1 - x0, y1 - y0

S = Sheet('extra_ground_slam', 4, 6)
S.cut('sm', 0, S.same(0, 2, bottom(S, 0, 2, 20)), rowbox(S, 0, 2)[0] / 56)
B = [S.allbox(1, c) for c in range(6)]
S.cut('sr', 1, [((b[0] + b[2]) / 2, (b[1] + b[3]) / 2) for b in B], (B[3][2] - B[3][0]) / 120)
S.cut('sc', 2, S.same(2, 0, S.mid(2, 0)), rowbox(S, 2, 0)[0] / 72)
S.cut('sf', 3, S.same(3, 0, S.mid(3, 0)), rowbox(S, 2, 0)[0] / 72)
S = Sheet('extra_shield_bash', 4, 6)
x0, y0, x1, y1 = S.big(0, 0); wd = x1 - x0
S.cut('sh', 0, [(S.big(0, c)[2] - wd / 2, S.mid(0, c)[1]) for c in range(6)], wd / 17)
S.cut('sx', 1, S.same(1, 2, S.mid(1, 2)), rowbox(S, 1, 2)[0] / 46)
m = S.allbox(2, 0); M = ((m[0] + m[2]) / 2, (m[1] + m[3]) / 2)
S.cut('st', 2, S.same(2, 0, M), (m[2] - m[0]) / 22)
m = S.allbox(3, 0); S.cut('so', 3, S.same(3, 0, ((m[0] + m[2]) / 2, (m[1] + m[3]) / 2)), (m[2] - m[0]) / 22)
S = Sheet('extra_lightning', 4, 6)
ph = rowbox(S, 0, 2)[1] / 100
S.cut('lb', 0, [bottom(S, 0, c, 6) for c in range(6)], ph)
S.cut('li', 1, S.same(1, 2, bottom(S, 1, 2, 16)), rowbox(S, 1, 2)[0] / 44)
pw = rowbox(S, 2, 0)[0] / 28
S.cut('lr', 2, [S.mid(2, c) for c in range(6)], pw)
S.cut('lf', 3, S.same(3, 0, S.mid(3, 0)), pw)
S = Sheet('extra_poison_arrow', 4, 6)
S.cut('pa', 0, [(S.big(0, c)[2] - 18, S.mid(0, c)[1]) for c in range(6)], 8)
S.cut('ps', 1, S.same(1, 2, S.mid(1, 2)), rowbox(S, 1, 2)[0] / 38)
pw = rowbox(S, 2, 0)[0] / 56
S.cut('pc', 2, [S.mid(2, c) for c in range(6)], pw)
S.cut('pf', 3, S.same(3, 0, S.mid(3, 0)), pw)
S = Sheet('extra_arrow_rain', 4, 6)
b = [S.allbox(0, c) for c in range(6)]; x0, y0, x1, y1 = S.big(0, 0)
S.cut('rf', 0, [(c * S.cw + (b[0][0] + b[0][2]) / 2, (b[0][1] + b[0][3]) / 2) for c in range(6)], (b[0][3] - b[0][1]) / 30)
S.cut('rd', 1, S.same(1, 2, bottom(S, 1, 2, 24)), rowbox(S, 1, 2)[0] / 34)
m = S.allbox(2, 0); A = ((m[0] + m[2]) / 2, m[3] - 14); k = (m[3] - m[1]) / 24
S.cut('rs', 2, S.same(2, 0, A), k)
m = S.allbox(3, 0); S.cut('ro', 3, S.same(3, 0, ((m[0] + m[2]) / 2, m[3] - 14)), k)

EXTRA = {k: OUT.pop(k) for k in list(OUT)[FIRST:]}
open(HERE + '/../assets18.js', 'w').write('Object.assign(window.ASSETS,' + json.dumps(EXTRA, separators=(',', ':')) + ');\n')
print('assets18.js', os.path.getsize(HERE + '/../assets18.js'), 'B')
if os.environ.get('PREVIEW'): OUT.update(EXTRA); OUT = {k: OUT[k] for k in EXTRA}
if os.environ.get('PREVIEW'):
    rows = [Image.open(io.BytesIO(base64.b64decode(v['u'].split(',')[1]))).convert('RGBA') for v in OUT.values()]
    W = 1500; ims = [r.resize((min(W, r.width), round(r.height * min(1, W / r.width)))) for r in rows]
    cv = Image.new('RGBA', (W * 2 + 20, sum(i.height for i in ims) // 2 + 400), (70, 74, 84, 255)); x = y = 0
    for i, v in zip(ims, OUT.values()):
        if y + i.height > cv.height: x, y = W + 20, 0
        cv.alpha_composite(i, (x, y)); fw = i.width / v['n']
        for j in range(v['n']): cv.paste((255, 0, 0, 255), (int(x + fw * (j + .5)), y + i.height // 2, int(x + fw * (j + .5)) + 3, y + i.height // 2 + 3))
        y += i.height + 4
    cv.convert('RGB').save(os.environ['PREVIEW'])
