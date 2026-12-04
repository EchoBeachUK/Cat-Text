"""Sport 130-139"""
import random
from ttx import *

TEAMS = ['Ashby Rovers', 'Port Wexley', 'Saltby Town', 'Ravensby Utd', 'Kettering Vale', 'Thornfield', 'Eastholme City',
         'Middlecombe', 'Lowbridge Ath', 'Harbourside', 'Ashworth Albion', 'Sandmouth', 'Glenmoran', 'Dunmore FC',
         'Kestrel Bay', 'Northgate Utd']

def banner(s, t, paper=G, ink=Y, sub=None):
    s.titlebar(t, paper, ink, sub, W if paper != W else B)

def make(P):
    rng = random.Random(130)
    p = P.page(130, tune='Kick Off', **P.FAST(('Index', 100), ('Results', 131), ('Table', 132), ('Racing', 134)))
    s = p.sub()
    s.fill(1, 4, G)
    s.big(1, 1, 'SPORT', Y, G, scale=2)
    s.text(4, 22, 'SATURDAY', W, G)
    items = [('Football results', 131), ('League table', 132), ('Cricket', 133), ('Racing cards', 134), ('Snooker', 135),
             ('Tennis', 136), ('Rugby', 137), ('Golf', 138), ('Motor racing', 139)]
    for i, (t, n) in enumerate(items):
        r = 6 + i * 1 + (i // 3)
        s.text(r, 2, t, W if i % 2 == 0 else C); s.text(r, 2 + len(t), '.' * (25 - len(t)), G); s.text(r, 28, str(n), Y)
    s.image(18, 1, ["..WWW...", ".WKWWW..", "WWWKWWW.", "WKWWWKW.", ".WWWKW..", "..WWW..."], {'W': W, 'K': K})
    s.text(18, 8, 'Live scores from 3pm', G); s.text(19, 8, 'Final scores 4.50pm', G)
    s.text(21, 1, 'Racing on page 134', M)

    # 131 results
    p = P.page(131, tune='Kick Off', **P.FAST(('Sport', 130), ('Table', 132), ('Racing', 134), ('Index', 100)))
    t = TEAMS[:]; rng.shuffle(t)
    for k in range(2):
        s = p.sub()
        banner(s, 'RESULTS', G, Y, 'DIVISION %d' % (k + 1))
        for i in range(4):
            a, b = t[(i * 2 + k * 8) % 16], t[(i * 2 + 1 + k * 8) % 16]
            ga, gb = rng.choice([0, 0, 1, 1, 1, 2, 2, 3, 4]), rng.choice([0, 1, 1, 2, 2, 3])
            r = 4 + i * 4
            s.text(r, 1, a, W); s.text(r, 17, '%d' % ga, Y)
            s.text(r + 1, 1, b, W); s.text(r + 1, 17, '%d' % gb, Y)
            scorers = []
            for _ in range(ga): scorers.append(rng.choice(['Pike', 'Dunmore', 'Ellery', 'Shah', 'Holt', 'Mason', 'Okafor', 'Reid']) + ' %d' % rng.randint(3, 89))
            txt = ''
            for sc in scorers:
                if len(txt) + len(sc.split()[0]) + 1 <= 13: txt += (',' if txt else '') + sc.split()[0]
            s.text(r, 19, txt, C)
            s.text(r + 2, 3, 'Att: %d' % rng.randint(2000, 31000), B)
        s.text(21, 1, 'FT = full time. More on 132', G)

    # 132 table
    p = P.page(132, tune='Kick Off', **P.FAST(('Sport', 130), ('Results', 131), ('Cricket', 133), ('Index', 100)))
    rows = []
    for tm in TEAMS:
        w, d, l = rng.randint(2, 11), rng.randint(1, 6), rng.randint(1, 9)
        rows.append((w * 3 + d, tm, w + d + l, w, d, l))
    rows.sort(reverse=True)
    for k in range(2):
        s = p.sub()
        banner(s, 'TABLE', G, Y, 'DIVISION 1')
        s.text(3, 1, '   Team          P  W  D  L Pt', C)
        for i, (pts, tm, pl, w, d, l) in enumerate(rows[k * 8:k * 8 + 8]):
            pos = k * 8 + i + 1
            col = Y if pos <= 2 else (R if pos >= 15 else W)
            s.text(5 + i * 2, 1, '%2d %-13s%3d%3d%3d%3d%3d' % (pos, tm[:13], pl, w, d, l, pts), col)
        s.text(21, 1, 'Top 2 promoted, bottom 2 down', G)

    # 133 cricket
    p = P.page(133, tune='Kick Off', **P.FAST(('Sport', 130), ('Tennis', 136), ('Golf', 138), ('Index', 100)))
    s = p.sub()
    banner(s, 'CRICKET', W, G, 'TEST - DAY 2')
    s.text(4, 1, 'ENGLAND XI 1st innings', Y)
    bats = [('Ashton', 'c Rao b Patel', 64), ('Fairbrother', 'lbw b Kumar', 12), ('Greenwood', 'not out', 103),
            ('Hale', 'b Singh', 7), ('Mortimer', 'c & b Rao', 41), ('Penrose', 'not out', 18)]
    for i, (n, how, rr) in enumerate(bats):
        s.text(6 + i, 1, n, W); s.text(6 + i, 13, how[:14], C); s.text(6 + i, 28, '%3d' % rr, Y)
    s.text(13, 1, 'Extras', W); s.text(13, 28, ' 14', Y)
    s.text(14, 1, 'TOTAL (4 wkts, 92 overs)', G); s.text(14, 28, '259', Y)
    s.text(16, 1, 'Bowling: Patel 1-48, Kumar 1-52', W)
    s.text(17, 1, 'Singh 1-61, Rao 1-39', W)
    s.text(19, 1, 'Greenwood reached his century', C); s.text(20, 1, 'with a six into the pavilion.', C)

    # 134 racing (3 subpages)
    p = P.page(134, tune='Kick Off', **P.FAST(('Sport', 130), ('Results', 131), ('Snooker', 135), ('Index', 100)))
    horses = ['Biscuit Tin', 'Midnight Kipper', 'Lucky Teapot', 'Galloping Gran', 'Sir Trotalot', 'Pickled Onion', 'Silver Kettle',
              'Rainy Tuesday', 'Mister Muddle', 'Dancing Nora', 'Copper Penny', 'Thunderbiscuit', 'Hasty Pudding', 'Jumble Sale',
              'Bramble Jam', 'Cosmic Carrot', 'Wellington Boot', 'Fruit Scone']
    for k, (course, time) in enumerate([('ASHBY', '2.30'), ('ASHBY', '3.05'), ('SALTBY', '3.40')]):
        s = p.sub()
        banner(s, 'RACING', M, W, course + ' ' + time)
        s.text(4, 1, 'No Horse             Jockey Odds', C)
        hs = horses[k * 6:k * 6 + 6]
        for i, h in enumerate(hs):
            s.text(6 + i * 2, 1, '%2d' % (i + 1), Y); s.text(6 + i * 2, 4, h, W)
            s.text(6 + i * 2, 20, rng.choice(['Shaw', 'Byrne', 'Quinn', 'Moss', 'Doyle', 'Lane']), G)
            s.text(6 + i * 2, 27, rng.choice(['2-1', '5-2', '7-2', '4-1', '6-1', '9-1', '12-1', '20-1', 'Evs']), Y)
        s.text(19, 1, 'Going: good to soft', M); s.text(20, 1, 'CATFAX tip: ' + hs[rng.randint(0, 5)], Y)

    # 135 snooker
    p = P.page(135, tune='Ticker Tape', **P.FAST(('Sport', 130), ('Rugby', 137), ('Tennis', 136), ('Index', 100)))
    s = p.sub()
    banner(s, 'SNOOKER', G, W, 'MASTERS')
    s.fill(4, 12, G, 2, 29)
    s.text(5, 4, 'QUARTER FINALS', Y, G)
    matches = [('T. Bellamy', 5, 'R. O\'Hare', 3), ('D. Carver', 2, 'J. Wilde', 5), ('S. Prentice', 5, 'M. Tully', 4)]
    for i, (a, x, b, y) in enumerate(matches):
        s.text(7 + i * 2, 4, '%-12s%d-%d %s' % (a, x, y, b)[:24], W, G)
    s.text(14, 1, 'Highest break so far:', C); s.text(15, 1, '141 by Danny Carver', Y)
    s.image(17, 4, ["...R.R.R...", "..R.R.R.R..", "...R.R.R...", "....R.R....", ".....R.....", "...........", "W....Y..K.."], {'R': R, 'W': W, 'Y': Y, 'K': B})

    # 136 tennis
    p = P.page(136, tune='Kick Off', **P.FAST(('Sport', 130), ('Golf', 138), ('Cricket', 133), ('Index', 100)))
    s = p.sub()
    banner(s, 'TENNIS', Y, B, 'INDOOR OPEN')
    res = [('Kowalski', 'Andersen', '6-4 7-6'), ('Laurent', 'Brook', '3-6 6-2 6-1'), ('Moreno', 'Haig', '7-5 6-3'),
           ('Fischer', 'Tanaka', '6-7 6-4 7-5')]
    for i, (a, b, sc) in enumerate(res):
        s.text(4 + i * 3, 1, a + ' bt ' + b, W); s.text(5 + i * 3, 3, sc, Y)
    s.text(17, 1, 'Final on Sunday at 2pm', G)
    s.text(18, 1, 'Live on TELE 2 from 1.45pm', C)

    # 137 rugby
    p = P.page(137, tune='Kick Off', **P.FAST(('Sport', 130), ('Results', 131), ('Golf', 138), ('Index', 100)))
    s = p.sub()
    banner(s, 'RUGBY', R, W, 'LEAGUE & UNION')
    games = [('Ravensby', 24, 'Glenmoran', 10), ('Dunmore', 13, 'Northgate', 13), ('Kestrel Bay', 6, 'Ashworth', 31),
             ('Saltby', 18, 'Eastholme', 21), ('Port Wexley', 9, 'Thornfield', 3)]
    for i, (a, x, b, y) in enumerate(games):
        s.text(4 + i * 2, 1, '%-12s %2d  %2d %s' % (a, x, y, b), W if i % 2 == 0 else C)
    s.text(16, 1, 'Ashworth scored five tries in a', Y); s.text(17, 1, 'thrilling second half.', Y)

    # 138 golf
    p = P.page(138, **P.FAST(('Sport', 130), ('Tennis', 136), ('Motor', 139), ('Index', 100)))
    s = p.sub()
    banner(s, 'GOLF', W, G, 'DESERT CLASSIC')
    s.fill(3, 21, G)
    s.text(4, 1, 'Leaders after round 3', Y, G)
    lb = [('B. Holloway', -12), ('J. Lindqvist', -11), ('C. Ortega', -9), ('P. McAllister', -9), ('S. Nakamura', -8),
          ('R. Ferreira', -7), ('A. Dunmore', -6)]
    for i, (n, sc) in enumerate(lb):
        s.text(6 + i * 2, 2, '%d' % (i + 1), Y, G); s.text(6 + i * 2, 5, n, W, G); s.text(6 + i * 2, 24, '%d' % sc, R if sc < -10 else K, G)

    # 139 motor racing
    p = P.page(139, tune='Racing Line', **P.FAST(('Sport', 130), ('Rally', 513), ('Golf', 138), ('Index', 100)))
    s = p.sub()
    banner(s, 'MOTORS', K, Y, 'GRAND PRIX')
    s.titlebar('MOTORS', Y, R); s.text(2, 22, 'GRAND PRIX', K, Y)
    rs = [('Vasquez', 'Arrowsmith', '1:32:04'), ('Lindgren', 'Falcon', '+4.2s'), ('Moretti', 'Vulcan', '+11.8s'),
          ('Okafor', 'Arrowsmith', '+19.0s'), ('Becker', 'Comet', '+1 lap'), ('Hughes', 'Falcon', '+1 lap')]
    for i, (d, t, tm) in enumerate(rs):
        s.text(4 + i * 2, 1, '%d' % (i + 1), Y); s.text(4 + i * 2, 3, d, W); s.text(4 + i * 2, 13, t, C); s.text(4 + i * 2, 24, tm, G)
    s.text(17, 1, 'Fastest lap: Vasquez 1:31.7', M)
    s.text(19, 1, 'Fancy a go? Play RALLY RACER', Y); s.text(20, 1, 'on page 513!', Y)
