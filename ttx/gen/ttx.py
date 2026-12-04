"""CATFAX page model: 32x24 cells, Spectrum attributes, sextant graphics, double height."""
import json, os, re
from PIL import Image, ImageDraw

K, B, R, M, G, C, Y, W = range(8)
CODES = {'k': K, 'b': B, 'r': R, 'm': M, 'g': G, 'c': C, 'y': Y, 'w': W}
HERE = os.path.dirname(os.path.abspath(__file__))

# special glyph codes
UP, DOWN, LEFT, RIGHT, POUND, DEG, HEART, DIAM, CLUB, SPADE, BALL = range(1, 12)
ALIEN_A, ALIEN_B, SHIP, RACECAR, BOOM, FROG, CAR, SKIER, TREE, FLAG, BRICK, STAR, NOTE, XMARK, OMARK, MINE, CHOPPER, CATFACE, FISH, SOLID = range(12, 32)
SUBST = {'£': POUND, '°': DEG, '♥': HEART, '♦': DIAM, '♣': CLUB, '♠': SPADE, '♪': NOTE, '←': LEFT, '→': RIGHT, '↑': UP, '↓': DOWN, '☼': STAR, '█': 0x7F}

# 3x5 block font for sextant titles
F35 = {
'A': ["###", "#.#", "###", "#.#", "#.#"], 'B': ["##.", "#.#", "##.", "#.#", "##."], 'C': ["###", "#..", "#..", "#..", "###"],
'D': ["##.", "#.#", "#.#", "#.#", "##."], 'E': ["###", "#..", "##.", "#..", "###"], 'F': ["###", "#..", "##.", "#..", "#.."],
'G': ["###", "#..", "#.#", "#.#", "###"], 'H': ["#.#", "#.#", "###", "#.#", "#.#"], 'I': ["###", ".#.", ".#.", ".#.", "###"],
'J': ["..#", "..#", "..#", "#.#", "###"], 'K': ["#.#", "#.#", "##.", "#.#", "#.#"], 'L': ["#..", "#..", "#..", "#..", "###"],
'M': ["#...#", "##.##", "#.#.#", "#...#", "#...#"], 'N': ["#..#", "##.#", "#.##", "#..#", "#..#"], 'O': ["###", "#.#", "#.#", "#.#", "###"],
'P': ["###", "#.#", "###", "#..", "#.."], 'Q': ["###", "#.#", "#.#", "###", "..#"], 'R': ["##.", "#.#", "##.", "#.#", "#.#"],
'S': ["###", "#..", "###", "..#", "###"], 'T': ["###", ".#.", ".#.", ".#.", ".#."], 'U': ["#.#", "#.#", "#.#", "#.#", "###"],
'V': ["#.#", "#.#", "#.#", "#.#", ".#."], 'W': ["#...#", "#...#", "#.#.#", "##.##", "#...#"], 'X': ["#.#", "#.#", ".#.", "#.#", "#.#"],
'Y': ["#.#", "#.#", "###", ".#.", ".#."], 'Z': ["###", "..#", ".#.", "#..", "###"], ' ': ["...", "...", "...", "...", "..."],
'0': ["###", "#.#", "#.#", "#.#", "###"], '1': [".#.", "##.", ".#.", ".#.", "###"], '2': ["###", "..#", "###", "#..", "###"],
'3': ["###", "..#", ".##", "..#", "###"], '4': ["#.#", "#.#", "###", "..#", "..#"], '5': ["###", "#..", "###", "..#", "###"],
'6': ["###", "#..", "###", "#.#", "###"], '7': ["###", "..#", "..#", ".#.", ".#."], '8': ["###", "#.#", "###", "#.#", "###"],
'9': ["###", "#.#", "###", "..#", "###"], '!': [".#.", ".#.", ".#.", "...", ".#."], '?': ["###", "..#", ".##", "...", ".#."],
'-': ["...", "...", "###", "...", "..."], '.': ["...", "...", "...", "...", ".#."], "'": [".#.", ".#.", "...", "...", "..."],
'&': [".#.", "#.#", ".#.", "#.#", ".##"], '+': ["...", ".#.", "###", ".#.", "..."], ':': ["...", ".#.", "...", ".#.", "..."],
'/': ["..#", "..#", ".#.", "#..", "#.."], '£': [".##", "#..", "##.", "#..", "###"],
}
_font8 = None
def font8():
    global _font8
    if _font8 is None:
        d = open(os.path.join(HERE, '..', 'build', 'font.bin'), 'rb').read()
        _font8 = [d[i*8:i*8+8] for i in range(256)]
    return _font8


class Screen:
    def __init__(self):
        self.ch = [[32]*32 for _ in range(24)]
        self.ink = [[W]*32 for _ in range(24)]
        self.paper = [[K]*32 for _ in range(24)]
        self.flash = [[0]*32 for _ in range(24)]
        self.conc = [[0]*32 for _ in range(24)]
        self.rowf = [0]*24

    def put(self, r, c, ch, ink=None, paper=None, flash=None):
        if 0 <= r < 24 and 0 <= c < 32:
            self.ch[r][c] = ch
            if ink is not None: self.ink[r][c] = ink
            if paper is not None: self.paper[r][c] = paper
            if flash is not None: self.flash[r][c] = flash

    ACCENT = {B: C, R: Y, M: Y, G: W, C: B, Y: R, W: B, K: Y}
    def titlebar(self, t, paper, ink, sub=None, subink=W):
        """Teletext-style title band: accent edge, big text, sub-title; finish() adds label + rule."""
        acc = self.ACCENT.get(paper, W)
        if acc == ink: acc = W if ink != W else Y
        w = self.bigwidth(t)
        c0 = 2 if w + 2 <= 31 else 1
        self.fill(1, 2, paper)
        if c0 == 2:
            self.put(1, 0, 0xBF, acc, paper); self.put(2, 0, 0xBF, acc, paper)
        self.big(1, c0, t, ink, paper)
        if sub: self.text(2, 31 - len(sub), sub, subink, paper)
        self.title = (paper, acc, c0 + w)

    def fill(self, r0, r1, paper, c0=0, c1=31, ink=None, ch=32):
        for r in range(r0, r1+1):
            for c in range(c0, c1+1):
                self.put(r, c, ch, ink if ink is not None else (W if paper != W else K), paper)

    def text(self, r, c, s, ink=W, paper=None, flash=0):
        """Inline ink codes: {y} etc. {F} toggles flash."""
        i = 0
        while i < len(s):
            if s[i] == '{':
                j = s.index('}', i)
                code = s[i+1:j]
                if code == 'F': flash ^= 1
                elif code.startswith('P'): paper = CODES[code[1]]
                else: ink = CODES[code]
                i = j+1; continue
            ch = s[i]
            o = SUBST.get(ch, ord(ch) if ord(ch) < 128 else 63)
            self.put(r, c, o, ink, paper, flash)
            c += 1; i += 1
        return c

    def center(self, r, s, ink=W, paper=None, c0=0, c1=31):
        plain = re.sub(r'\{[^}]*\}', '', s)
        c = c0 + (c1 - c0 + 1 - len(plain)) // 2
        return self.text(r, c, s, ink, paper)

    def dh(self, r, c, s, ink=W, paper=None):
        self.text(r, c, s, ink, paper)
        self.text(r+1, c, s, ink, paper)
        self.rowf[r] = 1; self.rowf[r+1] = 2

    def dh_center(self, r, s, ink=W, paper=None):
        plain = re.sub(r'\{[^}]*\}', '', s)
        self.dh(r, (32-len(plain))//2, s, ink, paper)

    def conceal(self, r, c, s, paper=K):
        for i, ch in enumerate(s):
            self.put(r, c+i, SUBST.get(ch, ord(ch)), paper, paper)
            if 0 <= r < 24 and 0 <= c+i < 32: self.conc[r][c+i] = 1

    def wrap(self, r, c, s, width=None, ink=W, maxr=21):
        width = width or (32 - c)
        words = s.split(); line = ''
        for w in words:
            if len(line) + len(w) + (1 if line else 0) > width:
                self.text(r, c, line, ink); r += 1; line = w
            else:
                line = (line + ' ' + w) if line else w
        if line: self.text(r, c, line, ink); r += 1
        if r > maxr + 1: raise ValueError('wrap overflow: ' + s[:40])
        return r

    # --- sextant graphics -------------------------------------------------
    def pixels(self, r, c, bitmap, ink, paper=None, sep=False, ox=0, oy=0):
        """bitmap: list of strings ('#' set). Drawn in sextant pixels at cell (r,c) + pixel offset."""
        cells = {}
        for y, line in enumerate(bitmap):
            for x, chv in enumerate(line):
                if chv in '#X@':
                    px, py = x + ox, y + oy
                    key = (r + py // 3, c + px // 2)
                    bit = (py % 3) * 2 + (px % 2)
                    cells[key] = cells.get(key, 0) | (1 << bit)
        for (rr, cc), bits in cells.items():
            if 0 <= rr < 24 and 0 <= cc < 32:
                old = self.ch[rr][cc]
                base = 0xC0 if sep else 0x80
                prev = old - base if base <= old < base + 64 else 0
                self.put(rr, cc, base | prev | bits, ink, paper)
        return cells

    def big(self, r, c, s, ink, paper=None, scale=1, font='35', gap=1, sep=False):
        rows = 5 if font == '35' else 8
        bm = [''] * (rows * scale)
        for ch in s.upper() if font == '35' else s:
            if font == '35':
                g = F35.get(ch, F35[' '])
                w = len(g[0])
            else:
                f = font8()[SUBST.get(ch, ord(ch))]
                g = ['{:08b}'.format(b).replace('1', '#').replace('0', '.') for b in f]
                w = 8; g = [x for x in g]
            for y in range(rows):
                line = ''.join(px * scale for px in g[y][:w]) + '.' * (gap * scale if font == '35' else 0)
                for k in range(scale):
                    bm[y*scale+k] += line
        if paper is not None:
            h = (len(bm) + 2) // 3
            wcells = (len(bm[0]) + 1) // 2
            self.fill(r, r + h - 1, paper, c, min(31, c + wcells - 1), ink=ink)
        self.pixels(r, c, bm, ink, paper, sep)
        return (len(bm[0]) + 1) // 2

    def bigwidth(self, s, scale=1, font='35'):
        if font == '35':
            return (sum(len(F35.get(c, F35[' '])[0]) + 1 for c in s.upper()) * scale + 1) // 2
        return (len(s) * 8 * scale + 1) // 2

    def image(self, r, c, art, pal, bg='.', sep=False):
        """Colour pixel art. art: strings, pal: char -> colour. bg char = transparent (keeps paper)."""
        hpx = len(art); wpx = max(len(a) for a in art)
        for cr in range((hpx + 2) // 3):
            for cc in range((wpx + 1) // 2):
                rr, col = r + cr, c + cc
                if not (0 <= rr < 24 and 0 <= col < 32): continue
                px = []
                for k in range(6):
                    x = cc*2 + k % 2; y = cr*3 + k // 2
                    v = art[y][x] if y < hpx and x < len(art[y]) else bg
                    px.append(None if v == bg else pal[v])
                paper = self.paper[rr][col]
                counts = {}
                for v in px:
                    if v is not None and v != paper: counts[v] = counts.get(v, 0) + 1
                if not counts:
                    if any(v is not None for v in px):
                        self.put(rr, col, 32)
                    continue
                cols = sorted(counts, key=lambda v: -counts[v])
                if len(cols) >= 2 and sum(1 for v in px if v is None) == 0 and paper not in px:
                    # no background in cell: second colour becomes paper
                    ink, paper = cols[0], cols[1]
                else:
                    ink = cols[0]
                bits = 0
                for k, v in enumerate(px):
                    if v == ink: bits |= 1 << k
                if bits == 63:
                    self.put(rr, col, 32, W if ink != W else K, ink)
                else:
                    self.put(rr, col, (0xC0 if sep else 0x80) | bits, ink, paper)

    def fastext(self, labels, r=23):
        cols = [R, G, Y, C]
        self.fill(r, r, K)
        for i, lab in enumerate(labels):
            if lab: self.text(r, i*8, lab[:7], cols[i])

    # --- encode -----------------------------------------------------------
    def encode(self):
        out = bytearray()
        for r in range(24):
            out += bytes(self.ch[r])
        for r in range(24):
            for c in range(32):
                ink, paper = self.ink[r][c], self.paper[r][c]
                if not self.conc[r][c] and ink == paper:
                    ink = W if paper not in (W, Y, C) else K
                if not self.conc[r][c] and self.ch[r][c] == 32 and paper == K:
                    ink = W
                out.append(0x40 | (self.flash[r][c] << 7) | (paper << 3) | ink)
        out += bytes(self.rowf)
        return bytes(out)


PAL = [(0, 0, 0), (0, 0, 255), (255, 0, 0), (255, 0, 255), (0, 255, 0), (0, 255, 255), (255, 255, 0), (255, 255, 255)]

def preview(data, path, header=None):
    f = font8()
    img = Image.new('RGB', (256, 192))
    px = img.load()
    for r in range(24):
        flag = data[1536 + r]
        for c in range(32):
            ch = data[r*32 + c]; a = data[768 + r*32 + c]
            g = f[ch]
            for y in range(8):
                gy = y if flag == 0 else (y // 2 if flag == 1 else 4 + y // 2)
                b = g[gy]
                for x in range(8):
                    on = b >> (7 - x) & 1
                    px[c*8 + x, r*8 + y] = PAL[a & 7] if on else PAL[(a >> 3) & 7]
    img.resize((512, 384), Image.NEAREST).save(path)


def uk_map(width_px, height_px):
    """Rasterise UK + Ireland outline into a bitmap of '#'/'.' strings."""
    polys = []
    for cc in ('GBR', 'IRL'):
        d = json.load(open(os.path.join(HERE, '..', 'dl', cc + '.json')))
        g = d['features'][0]['geometry']
        coords = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
        for poly in coords:
            polys.append(poly[0])
    lon0, lon1, lat0, lat1 = -10.6, 2.0, 49.8, 59.0
    S = 8
    im = Image.new('1', (width_px * S, height_px * S), 0)
    dr = ImageDraw.Draw(im)
    for p in polys:
        pts = [((x - lon0) / (lon1 - lon0) * width_px * S, (lat1 - y) / (lat1 - lat0) * height_px * S) for x, y in p]
        dr.polygon(pts, fill=1)
    im = im.convert('L').resize((width_px, height_px), Image.BOX)
    out = []
    for y in range(height_px):
        out.append(''.join('#' if im.getpixel((x, y)) > 90 else '.' for x in range(width_px)))
    return out
