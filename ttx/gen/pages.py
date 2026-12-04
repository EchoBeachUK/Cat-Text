"""CATFAX page content."""
import os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ttx import *

PAGES = []
CAROUSEL = []
TUNE = {}

class Page:
    def __init__(self, num, tune=None, game=0, flags=0, links=(0, 0, 0, 0), labels=None):
        self.num = num; self.tune_name = tune; self.game = game; self.flags = flags
        self.links = list(links) + [0] * (4 - len(links)); self.labels = labels
        self.subs = []; self.share = None
        PAGES.append(self)
    @property
    def tune(self):
        if self.tune_name is None: return 0
        if self.tune_name == 'silence': return 255
        return TUNE[self.tune_name]
    def sub(self):
        s = Screen(); self.subs.append(s)
        if self.labels: s.fastext(self.labels)
        return s
    def finish(self):
        for s in self.subs:
            tt = getattr(s, 'title', None)
            if not tt: continue
            paper, acc, end = tt
            if end <= 20 and all(s.ch[1][c] == 32 and s.paper[1][c] == paper for c in range(21, 28)):
                s.text(1, 21, ' CATFAX ', K if acc in (W, Y, C, G) else W, acc)
            if all(s.ch[3][c] == 32 and s.paper[3][c] == K for c in range(32)):
                for c in range(32): s.put(3, c, 0x83, acc, K)
        n = len(self.subs)
        cr = getattr(self, 'counter_row', 1)
        if n > 1:
            for i, s in enumerate(self.subs):
                t = '%d/%d' % (i + 1, n)
                if s.ch[1][31] == 32 or True:
                    pp = s.paper[cr][31]
                    s.text(cr, 32 - len(t), t, K if pp in (W, Y, C, G) else W, pp)

def page(num, tune=None, game=0, flags=0, links=(100, 0, 0, 0), labels=('Index', '', '', '')):
    return Page(num, tune, game, flags, links, labels)

FAST = lambda *pairs: dict(links=[p[1] for p in pairs], labels=[p[0] for p in pairs])

def banner(s, text, ink, paper, row=1, logo_ink=None, sub=None, sub_ink=W):
    """Standard section banner: big 3x5 text over rows row..row+1 on paper colour."""
    if row == 1:
        s.titlebar(text, paper, ink, sub, sub_ink); return
    s.fill(row, row + 1, paper)
    s.big(row, 1, text, ink, paper)
    if sub:
        s.text(row + 1, 31 - len(sub), sub, sub_ink, paper)

import content
def build(tune_ids):
    TUNE.update(tune_ids)
    PAGES.clear(); CAROUSEL.clear()
    random.seed(1987)
    content.make_all(sys.modules[__name__])
    for p in PAGES: p.finish()
    seen = set()
    for p in PAGES:
        assert p.num not in seen, p.num
        seen.add(p.num)
    return PAGES

if __name__ == '__main__':
    import music
    tunes = music.build_all()
    pl = build({n: i + 1 for i, (n, _) in enumerate(tunes)})
    os.makedirs(os.path.join(HERE, '..', 'build', 'preview'), exist_ok=True)
    only = sys.argv[1:]
    for p in pl:
        if only and str(p.num) not in only: continue
        for i, s in enumerate(p.subs):
            preview(s.encode(), os.path.join(HERE, '..', 'build', 'preview', 'p%d_%d.png' % (p.num, i + 1)))
    print(len(pl), 'pages', sum(len(p.subs) for p in pl), 'subpages')
