"""Main index, news, finance, about pages."""
import random
from ttx import *

def idx(s, r, c, label, num, ink=W, numink=Y, width=16, dot='.'):
    lab = label[:width - 4]
    s.text(r, c, lab, ink)
    s.text(r, c + len(lab), dot * (width - 4 - len(lab)), ink if dot == '.' else B)
    s.text(r, c + width - 3, '%3d' % num, numink)

CAT_HEAD = [
    "#.........#.",
    "##.......##.",
    "###.....###.",
    "###########.",
    "##.##.##.##.",
    "##.##.##.##.",
    "###########.",
    "####.#.####.",
    ".#########..",
    "..#######...",
]

def logo(s, row=1, paper=B):
    s.fill(row, row + 3, paper)
    s.pixels(row, 1, CAT_HEAD, Y, paper, ox=0, oy=1)
    s.big(row, 8, 'CATFAX', Y, paper, scale=2)

def make_all(P):
    import c_news, c_weather, c_tv, c_holiday, c_sport, c_fun, c_games, c_misc, c_extra, c_more, c_last, c_dyn
    # ------------------------------------------------------------- 100 index
    p = P.page(100, tune='CATFAX Theme', **P.FAST(('News', 101), ('Weather', 200), ('TV', 400), ('Games', 500)))
    s = p.sub()
    logo(s)
    s.text(5, 0, ' The world at your paw-tips', C)
    s.text(5, 28, '1987', B)
    rows = [('NEWS', 101, 'WEATHER', 200), ('NEWSFLASH', 150, 'TRAVEL', 250), ('FINANCE', 120, 'HOLIDAYS', 300),
            ('SPORT', 130, 'TV GUIDE', 400), ('SHOWBIZ', 160, 'RADIO', 420), ('TODAY', 181, 'GAMES', 500),
            ('QUIZ & JOKES', 170, 'MUSIC', 640), ('HOROSCOPES', 180, 'SMALL ADS', 700), ('SCI-TECH', 185, 'KIDS CLUB', 800),
            ('IN VISION', 190, 'ABOUT CATFAX', 600), ('A-Z INDEX', 199, 'TEST CARD', 898)]
    for i, (a, an, b, bn) in enumerate(rows):
        idx(s, 7 + i, 0, a, an, W if i % 2 == 0 else C, width=15)
        idx(s, 7 + i, 16, b, bn, W if i % 2 == 0 else C)
    s.fill(19, 20, Y)
    s.center(19, 'NEW! PLAY WORMFAX ON PAGE 501', R, Y)
    s.center(20, 'and 13 more games from p500', B, Y)
    s.text(21, 0, ' Press 3 digits to choose a page', G)
    s.text(22, 0, ' R G Y C keys for coloured links', M)
    for m in (c_news, c_weather, c_tv, c_holiday, c_sport, c_fun, c_games, c_misc, c_extra, c_more, c_last, c_dyn):
        m.make(P)
