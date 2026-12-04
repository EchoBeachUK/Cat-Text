"""Pages filled in at run time: 181 Today, 640 Music, 641 music facts, 642 music quiz, 515 quiz machine"""
from ttx import *

def banner(s, t, paper, ink, sub=None, subink=W):
    s.titlebar(t, paper, ink, sub, subink)

def make(P):
    p = P.page(181, tune='Hearts Desire', **P.FAST(('Index', 100), ('History', 175), ('Xmas', 179), ('Stars', 180)))
    s = p.sub()
    banner(s, 'TODAY', B, Y, 'YOUR DAY', C)
    s.dh(4, 0, ' ' * 32, Y)
    s.text(7, 1, 'Year', C); s.text(7, 12, 'Day', C)
    s.text(9, 1, 'Star sign', C); s.text(10, 1, 'Birthstone', C); s.text(11, 1, 'Season', C)
    s.text(12, 1, 'Sunrise', C); s.text(12, 16, 'Sunset', C)
    s.text(14, 1, 'Christmas', R)
    s.fill(16, 16, M); s.text(16, 1, 'THIS MONTH', W, M)
    s.fill(17, 19, B, 0, 31)
    s.text(21, 1, 'Set the date when CATFAX starts', G)

    p = P.page(640, tune='Prime Time', **P.FAST(('Index', 100), ('Jukebox', 610), ('Facts', 641), ('Quiz', 642)))
    s = p.sub()
    s.fill(1, 3, M)
    s.big(1, 1, 'MUSIC', Y, M)
    s.text(1, 22, 'POP', W, M); s.text(2, 22, 'ROCK', C, M); s.text(3, 22, 'CLASSIC', G, M)
    for i in range(14): s.put(3, 1 + i, NOTE, [Y, W, C, G][i % 4], M)
    items = [('Jukebox: 24 tunes', 610), ('Pop 20 chart', 161), ('Random music facts', 641), ('Music quiz', 642),
             ('Radio guide', 420), ('Quiz machine', 515), ('Star gossip', 165)]
    for i, (t, n) in enumerate(items):
        r = 6 + i * 2
        s.put(r, 1, NOTE, [Y, C, G, M, W, Y, C][i])
        s.text(r, 3, t, W if i % 2 == 0 else C); s.text(r, 3 + len(t), '.' * (25 - len(t)), B); s.text(r, 28, str(n), Y)
    s.text(21, 1, 'Turn up your telly!', G)

    p = P.page(641, tune='Card Sharp', game=15, **P.FAST(('Music', 640), ('Quiz', 642), ('Jukebox', 610), ('Index', 100)))
    s = p.sub()
    banner(s, 'MUSIC FACTS', W, M, None)
    s.text(4, 1, 'Did you know...?', Y)
    s.fill(7, 11, B, 1, 30)
    for i in range(16): s.put(13, i * 2, NOTE, [Y, C][i % 2])
    s.text(16, 1, 'A new fact every time you call', W)
    s.text(17, 1, 'up this page.', W)
    s.text(19, 1, 'Press SPACE for another fact', G)

    for num, gid, title, tune, col, links in ((515, 16, 'QUIZ MACHINE', 'Lucky Dip', C, (('Quiz', 170), ('Games', 500), ('Music', 642), ('Index', 100))),
                                              (642, 17, 'MUSIC QUIZ', 'Kick Off', M, (('Music', 640), ('Facts', 641), ('Quiz', 515), ('Index', 100)))):
        p = P.page(num, tune=tune, game=gid, **P.FAST(*links))
        s = p.sub()
        s.fill(1, 1, col)
        s.text(1, 1, title, K if col in (W, Y, C, G) else W, col)
        s.text(1, 24, 'CATFAX', K if col in (W, Y, C, G) else Y, col)
        s.text(2, 20, 'SCORE', Y); s.text(2, 26, '00000', Y)
        s.text(5, 1, 'Ten questions picked at random', W)
        s.text(6, 1, 'from the CATFAX quiz drawer.', W)
        s.text(9, 1, 'Press 1, 2 or 3 to answer.', C)
        s.center(12, ' PRESS SPACE TO PLAY ', Y)
        s.text(21, 1, '1 2 3 answer. A new mix each go!', G)
