"""Portale klas i ołtarze przy bramie bossa -> assets16.js (źródła: portal_src/src, grafiki użytkownika).

Portale: sama rama (pt_<klasa>_d w lochu, _c w mieście) i maska otworu (…_m); wir kręci się w grze (vx_<klasa>).
Ołtarze: al_<motyw>, 19 klatek: 0 pusty, 1-6 trochę, 7-12 więcej, 13-18 pełny (pętle po 6 klatek).
Użycie: python3 portal_src/build.py   (potrzebne: pillow, numpy, scipy)
"""
import base64, io, json, os
import numpy as np
from PIL import Image
from scipy import ndimage as nd

HERE = os.path.dirname(os.path.abspath(__file__)); SRC = HERE + '/src/'
HR = 4  # piksele grafiki na piksel świata


def key(im, it=3):
    """Wycina magentę: RGBA float 0..1, brzegi odczyszczone z różu."""
    a = np.asarray(im.convert('RGB')).astype(np.float32) / 255
    m = np.minimum(a[..., 0], a[..., 2]) - a[..., 1]
    hard = m > .72
    near = nd.binary_dilation(hard, iterations=it)
    al = np.ones(m.shape, np.float32)
    al[near] = np.clip(1 - (m[near] - .12) / .6, 0, 1)
    al[hard] = 0
    bg = np.array([1, 0, 1], np.float32)
    rgb = np.clip((a - (1 - al[..., None]) * bg) / np.maximum(al[..., None], .05), 0, 1)
    return np.dstack([rgb, al]), hard


def pm(a):
    return np.dstack([a[..., :3] * a[..., 3:], a[..., 3]])


def resize(a, w, h):
    """Skalowanie na kolorach przemnożonych przez alfę."""
    p = pm(a)
    c = [np.asarray(Image.fromarray(p[..., i].astype(np.float32), 'F').resize((w, h), Image.LANCZOS if w < a.shape[1] else Image.BICUBIC)) for i in range(4)]
    al = np.clip(c[3], 0, 1)
    return np.dstack([np.clip(np.dstack(c[:3]) / np.maximum(al, 1e-3)[..., None], 0, 1), al])


def over(b, t):
    al = t[..., 3:] + b[..., 3:] * (1 - t[..., 3:])
    return np.dstack([(t[..., :3] * t[..., 3:] + b[..., :3] * b[..., 3:] * (1 - t[..., 3:])) / np.maximum(al, 1e-3), al])


def bbox(al, t=.3):
    y, x = np.where(al > t); return x.min(), y.min(), x.max() + 1, y.max() + 1


def img(a):
    a = a.copy(); a[a[..., 3] < .03] = 0
    return Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8), 'RGBA')


OUT = {}


def put(k, frames, colors=0):
    w, h = frames[0].size
    s = Image.new('RGBA', (w * len(frames), h))
    for i, f in enumerate(frames): s.paste(f, (i * w, 0))
    if colors: s = s.quantize(colors, method=Image.FASTOCTREE)
    b = io.BytesIO(); s.save(b, 'PNG', optimize=True)
    OUT[k] = dict(u='data:image/png;base64,' + base64.b64encode(b.getvalue()).decode(), w=w, h=h, n=len(frames), hr=HR)
    print(k, w, h, len(frames), len(b.getvalue()) // 1024, 'KB')


# ---------- portale ----------
PORTAL_H = dict(warrior=(37, 36), mage=(42, 38), archer=(38, 40))
for cls, (hd, hc) in PORTAL_H.items():
    im = Image.open(SRC + f'portal_{cls}.webp').convert('RGB'); W, H = im.size
    A, hard = key(im)
    # podział na lewy (loch) i prawy (miasto): najszersza pusta przerwa w okolicy środka
    empty = (A[..., 3] < .3).all(0); lab, n = nd.label(empty)
    gaps = [np.where(lab == i)[0] for i in range(1, n + 1)]
    gaps = [g for g in gaps if W * .3 < g.mean() < W * .7]
    cut = int(max(gaps, key=len).mean())
    for suf, x0, x1, hh in (('d', 0, cut, hd), ('c', cut, W, hc)):
        a, hd2 = A[:, x0:x1], hard[:, x0:x1]
        lb, _ = nd.label(hd2); edge = set(np.unique(np.r_[lb[0], lb[-1], lb[:, 0], lb[:, -1]]))
        sz = nd.sum(hd2, lb, range(lb.max() + 1)); sz[[e for e in edge]] = 0
        hole = nd.binary_fill_holes(nd.binary_dilation(lb == int(np.argmax(sz)), iterations=6))
        bx = bbox(a[..., 3]); a = a[bx[1]:bx[3], bx[0]:bx[2]]; hole = hole[bx[1]:bx[3], bx[0]:bx[2]]
        h = hh * HR; w = round(a.shape[1] * h / a.shape[0])
        r = resize(a, w, h)
        m = np.asarray(Image.fromarray((hole * 255).astype(np.uint8)).resize((w, h), Image.BOX)) / 255.
        put(f'pt_{cls}_{suf}', [img(r)])
        put(f'pt_{cls}_{suf}m', [img(np.dstack([np.ones((h, w, 3)), m]))])

# ---------- wiry: okrągła tekstura, gra ją obraca, ściska do otworu i przycina maską ----------
RAMP = dict(warrior=['#1c0503', '#5a1206', '#b83408', '#f47a14', '#ffc23a', '#fff4c0'],
            mage=['#0a0830', '#26187a', '#4a34d2', '#4478f4', '#74d8ff', '#f2fdff'],
            archer=['#03180c', '#0a4420', '#128a3a', '#3ccc4a', '#aaf05a', '#f8ffd0'])
N = 176; yy, xx = np.mgrid[:N, :N]; dx, dy = (xx - N / 2 + .5) / (N / 2), (yy - N / 2 + .5) / (N / 2)
r = np.hypot(dx, dy); th = np.arctan2(dy, dx)
for ci, (cls, ramp) in enumerate(RAMP.items()):
    rng = np.random.default_rng(5 + ci)

    def noise(sc):
        """Szum zawinięty po kącie, skręcony spiralnie."""
        g = rng.random((16, sc)); g = np.concatenate([g, g[:, :1]], 1)
        t = (th + 3.6 * np.log(r + .12)) / (2 * np.pi) % 1
        return nd.map_coordinates(g, [np.clip(r * 11, 0, 15), t * sc], order=1, mode='nearest')
    arms = .5 + .5 * np.sin(3 * (th + 3.1 * np.log(r + .1)))
    v = .42 * arms ** 1.6 + .36 * noise(9) + .22 * noise(23)
    v = v * (.35 + .8 * np.exp(-((r - .55) / .33) ** 2)) + .55 * np.exp(-(r / .1) ** 2)
    v = np.clip((v - .14) / .74, 0, 1)
    cols = np.array([[int(c[i:i + 2], 16) for i in (1, 3, 5)] for c in ramp]) / 255
    q = np.round(v * 15) / 15 * (len(cols) - 1)   # 16 stopni jasności: wygląd pikselowy
    i0 = np.minimum(q.astype(int), len(cols) - 2); f = (q - i0)[..., None]
    rgb = cols[i0] * (1 - f) + cols[i0 + 1] * f
    for _ in range(46):
        R, T = rng.uniform(.2, .97), rng.uniform(0, 6.28); x, y = int((R * np.cos(T) + 1) * N / 2), int((R * np.sin(T) + 1) * N / 2)
        s = 2 if rng.random() < .3 else 1; rgb[y:y + s, x:x + s] = cols[-1]
    put(f'vx_{cls}', [img(np.dstack([rgb, np.clip((1 - r) * N / 3, 0, 1)]))], 64)

# ---------- ołtarze ----------
# motyw: (arkusz pustych, kolumna, arkusz animacji, wiersz, szerokość misy albo wysokość w świecie, cięcie y, kotwica y, skale 1/3 i 2/3)
ALT = dict(
    fire=('altars_empty_1', 0, 'altars_loop_1', 0, 21), crypt=('altars_empty_1', 1, 'altars_loop_1', 1, 21),
    spider=('altars_empty_1', 2, 'altars_loop_1', 2, 14), sewer=('altars_empty_2', 0, 'altars_loop_2', 0, 20),
    ruins=('altars_empty_2', 1, 'altars_loop_2', 1, 18), ice=('altars_empty_2', 2, 'altars_loop_2', 2, 18),
    # drugi ołtarz w lochach, które żądają dwóch różnych ofiar
    sewer2=('altars_empty_3', 0, 'altars_loop_3', 0, 19), ruins2=('altars_empty_3', 1, 'altars_loop_3', 1, 20),
    ice2=('altars_empty_3', 2, 'altars_loop_3', 2, 20))
STEP = dict(fire=((.62, .6), (.84, .84)), sewer=((.62, .6), (.84, .84)), crypt=((.6, .42), (.84, .72)),
            spider=((.42, 1), (.7, 1)), ruins=((.38, .38), (.68, .68)), ice=((.42, .4), (.72, .7)),
            sewer2=((.62, .6), (.84, .84)), ruins2=((.6, .55), (.84, .8)), ice2=((.6, .55), (.84, .8)))
ROWS = ['fire', 'crypt', 'spider', 'sewer2', 'ruins2', 'ice2', 'sewer', 'ruins', 'ice']   # kolejność w arkuszach ofiar i promieni
LIQ, HEAP = ('fire', 'sewer', 'sewer2'), ('crypt', 'ruins2', 'ice2')
C = 256


def sheet(name):
    return key(Image.open(SRC + name + '.webp'), 1)[0]


def cell(S, r_, c):
    return S[r_ * C:(r_ + 1) * C, c * C:(c + 1) * C]


def fit(E, F, scales):
    """Dopasowuje pusty ołtarz do klatek: wspólny dół, skala i przesunięcie szukane po dolnej części."""
    med = np.median(np.stack(F), 0); pmed = pm(med); best = None; by0 = bbox(med[..., 3])[3]

    def place(s, ox, by):
        w, h = round(E.shape[1] * s), round(E.shape[0] * s); o = np.zeros((C, C, 4), np.float32); r_ = resize(E, w, h)
        x, y = round(ox - w / 2), by - h
        ya, xa = max(0, y), max(0, x); o[ya:min(C, y + h), xa:min(C, x + w)] = r_[ya - y:C - y, xa - x:C - x]
        return o
    tries = [(s, 128, by0) for s in scales]; st = (scales[1] - scales[0]) / 2
    for step in (0, 1):
        if step: tries = [(best[1] + d, ox, by) for d in (-st, 0, st) for ox in (126, 127, 128, 129, 130) for by in (by0 - 1, by0, by0 + 1)]
        for s, ox, by in tries:
            o = place(s, ox, by); y0 = by0 - int(E.shape[0] * s * .45)
            d = np.abs(pm(o)[y0:by0] - pmed[y0:by0]).mean() / (o[y0:by0, :, 3].mean() + pmed[y0:by0, :, 3].mean())
            if best is None or d < best[0]: best = (d, s, ox, by, o)
    return best


ACT = sheet('altars_active')
for th_, (es, ec, ls, lr, ww) in ALT.items():
    E, _ = key(Image.open(SRC + es + '.webp')); cw = E.shape[1] // 3; E = E[:, ec * cw:(ec + 1) * cw]
    b = bbox(E[..., 3]); E = E[b[1]:b[3], b[0]:b[2]]
    L, _ = key(Image.open(SRC + ls + '.webp'), 1); F = [L[lr * C:(lr + 1) * C, i * C:(i + 1) * C] for i in range(6)]
    if th_ == 'spider':   # jasna nić przepalała się w świetle gry
        for f in F: f[..., :3] *= np.where((f[..., 2] > .5) & (f[..., 2] > f[..., 1]), .8, 1)[..., None]
    d, s, ox, by, base = fit(E, F, np.arange(.16, .40, .008))
    bb = bbox(base[..., 3]); bw, bh = bb[2] - bb[0], bb[3] - bb[1]
    print(th_, 'skala %.3f x %d y %d błąd %.3f' % (s, ox, by, d), bb)
    # ofiara = różnica pełny - pusty, bez zacieków i spadających drobin
    rim = {'fire': .30, 'sewer': .30, 'crypt': .29, 'ruins': .16, 'ice': .22, 'spider': .72, 'sewer2': .30, 'ruins2': .24, 'ice2': .24}[th_]
    anc = {'fire': .19, 'sewer': .17, 'crypt': .24, 'ruins': .155, 'ice': .2, 'spider': .5, 'sewer2': .19, 'ruins2': .17, 'ice2': .17}[th_]
    ycut, ya = int(bb[1] + bh * rim), bb[1] + bh * anc; cx = (bb[0] + bb[2]) / 2
    mids = [[], []]
    for f in F:
        df = np.abs(pm(f) - pm(base)).max(-1) > .16; df[ycut:] = False
        if th_ in LIQ + HEAP:   # tylko wnętrze misy (i kopczyk nad nią)
            ry = bh * (.155 if th_ in LIQ else .16); e = ((np.mgrid[:C, :C][1] - cx) / (bw * .43)) ** 2 + ((np.mgrid[:C, :C][0] - (bb[1] + bh * .165)) / ry) ** 2 < 1
            if th_ in HEAP: e |= np.mgrid[:C, :C][0] < bb[1] + bh * .16
            df &= e
        else:   # drzewko i płomień: w obrębie misy tylko środek, bez obrzeża
            wn = {'ruins': .1, 'ice': .27, 'spider': .5}[th_]; Y_, X_ = np.mgrid[:C, :C]
            df &= (np.abs(X_ - cx) < bw * wn) | (Y_ < bb[1] - 1)
            if th_ == 'ice': df &= (f[..., 2] > .55) & (f[..., 1] > .3)
        df = nd.binary_closing(df, iterations=2); lb, n = nd.label(df)
        if n: sz = nd.sum(df, lb, range(1, n + 1)); df = np.isin(lb, [i + 1 for i, z in enumerate(sz) if z > 60])
        ov = f.copy(); ov[..., 3] *= df
        for k, (sx, sy) in enumerate(STEP[th_]):
            M = pm(ov); out = [nd.affine_transform(M[..., c], [1 / sy, 1 / sx], [ya - ya / sy, cx - cx / sx], order=1) for c in range(4)]
            al = np.clip(out[3], 0, 1); mids[k].append(over(base, np.dstack([np.clip(np.dstack(out[:3]) / np.maximum(al, 1e-3)[..., None], 0, 1), al])))
    if th_ == 'crypt':   # w animacji cokół ma dziury po magencie: dół bierzemy z pustego ołtarza, z animacji tylko monety
        for i, f in enumerate(F):
            t = f.copy(); gold = (f[..., 0] > .45) & (f[..., 0] - f[..., 2] > .3) & (f[..., 1] > .25); gold[:ycut] = True; t[..., 3] *= gold; F[i] = over(base, t)
    ALL = [base] + mids[0] + mids[1] + F
    x0 = min(bbox(q[..., 3])[0] for q in ALL); x1 = max(bbox(q[..., 3])[2] for q in ALL); y0 = min(bbox(q[..., 3])[1] for q in ALL)
    half = int(max(cx - x0, x1 - cx)) + 3; X0, X1, Y0, Y1 = int(cx - half), int(cx + half), max(0, y0 - 2), bb[3]
    k = ww * HR / bw; w, h = round((X1 - X0) * k), round((Y1 - Y0) * k)
    put('al_' + th_, [img(resize(np.pad(q, ((0, 0), (40, 40), (0, 0)))[Y0:Y1, X0 + 40:X1 + 40], w, h)) for q in ALL], 255)
    # otwarta komnata: słup światła z arkusza altars_active; pod spód idzie pusty ołtarz, żeby zakryć dziury po magencie
    G = [cell(ACT, ROWS.index(th_), i) for i in range(6)]; d, s, ox, by, base = fit(E, G, np.arange(.10, .30, .008))
    bb = bbox(base[..., 3]); bw, cx = bb[2] - bb[0], (bb[0] + bb[2]) / 2; print('   promień: skala %.3f błąd %.3f' % (s, d))
    lit = [over(base, g) for g in G]; half = int(max(max(cx - bbox(q[..., 3])[0], bbox(q[..., 3])[2] - cx) for q in lit)) + 2
    X0, X1 = int(cx - half), int(cx + half); k = ww * HR / bw; w, h = round((X1 - X0) * k), round(bb[3] * k)
    put('ax_' + th_, [img(resize(np.pad(q, ((0, 0), (40, 40), (0, 0)))[:bb[3], X0 + 40:X1 + 40], w, h)) for q in lit], 255)

# ---------- ofiary: ikona (pętla 6 klatek), błysk podniesienia (4 klatki) i gwiazda składania (2 klatki) ----------
LOOP, PICK, DEP = sheet('offerings_loop'), sheet('offerings_pickup'), sheet('offerings_deposit')
for i, th_ in enumerate(ROWS):
    put('of_' + th_, [img(resize(cell(LOOP, i, c), 56, 56)) for c in range(6)], 255)
    put('op_' + th_, [img(resize(cell(PICK, i, c), 88, 88)) for c in range(2, 6)], 128)
    f0 = cell(DEP, i, 0); st = []
    for c in (3, 4):
        g = cell(DEP, i, c).copy(); g[..., 3] *= nd.binary_dilation(np.abs(pm(g) - pm(f0)).max(-1) > .2) & (g[..., 3] > .2); st.append(img(resize(g[50:210], 112, 70)))
    put('od_' + th_, st, 128)

open(HERE + '/../assets16.js', 'w').write('Object.assign(window.ASSETS,' + json.dumps(OUT, separators=(',', ':')) + ');\n')
print('assets16.js', os.path.getsize(HERE + '/../assets16.js') // 1024, 'KB')
