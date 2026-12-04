"""Game pages 500-514"""
from ttx import *

GAMES = [  # page, id, title, tune, colour, blurb
    (501, 1, 'WORMFAX', 'Worm Waltz', G, 'QAOP steer. Eat stars, not tail'),
    (502, 2, 'BAT & BRICK', 'Brick Boogie', C, 'O P move the bat. Clear the wall'),
    (503, 3, 'PIXEL RAIDERS', 'Invader Stomp', M, 'O P move, SPACE fires at raiders'),
    (504, 4, 'TOAD ROAD', 'Hedgehog Hop', G, 'QAOP hop the toad to the pond'),
    (505, 5, 'SNOWLINE SLALOM', 'Snowline', W, 'O P steer. Dodge flags and trees'),
    (506, 6, 'HIGHER OR LOWER', 'Card Sharp', R, 'Q higher, A lower. Clear 5 cards'),
    (507, 7, 'COLOUR CODE', None, Y, 'Watch, then repeat with R G Y C'),
    (508, 8, 'MINEFIELD', 'Minefield', R, 'QAOP move, SPACE dig, M flag'),
    (509, 9, 'NOUGHTS & CROSSES', 'Lucky Dip', C, 'QAOP move, SPACE places your X'),
    (510, 10, 'BLOCK DROP', 'Block Party', Y, 'O P move, Q turn, A drop faster'),
    (511, 11, 'REACTION TEST', 'Space Dust', G, 'SPACE the moment it turns green'),
    (512, 12, 'CHOPPER CAVE', 'Chopper Cave', Y, 'Hold SPACE climbs, release drops'),
    (513, 13, 'RALLY RACER', 'Racing Line', R, 'O P steer. Stay on the road!'),
    (514, 14, 'FISH SUPPER', 'Kids Club', C, 'O P move cat. Fish yes, mines no'),
]

def frame(s, title, col, hud=True):
    s.fill(1, 1, col)
    s.text(1, 1, title, K if col in (W, Y, C, G) else W, col)
    s.text(1, 24, 'CATFAX', K if col in (W, Y, C, G) else Y, col)
    if hud:
        s.text(2, 3, 'LIVES', C); s.text(2, 9, '3', C)
        s.text(2, 20, 'SCORE', Y); s.text(2, 26, '00000', Y)

def press(s, r=12, ink=Y, paper=None):
    s.center(r, ' PRESS SPACE TO PLAY ', ink, paper)

def make(P):
    # ------------------------------------------------------------ 500 index
    p = P.page(500, tune='Arcade Rush', **P.FAST(('Index', 100), ('Worm', 501), ('Blocks', 510), ('Quiz', 170)))
    s = p.sub()
    s.fill(1, 4, M)
    s.big(1, 1, 'CATFAX', Y, M, scale=1)
    s.big(1, 14, 'ARCADE', W, M)
    s.text(3, 1, 'Fourteen games on your telly', C, M)
    s.text(4, 1, 'Type the page number to play!', W, M)
    for i, (num, gid, title, tune, col, blurb) in enumerate(GAMES):
        r = 6 + i
        s.text(r, 2, title, col if col != W else C)
        s.text(r, 2 + len(title), '.' * (26 - len(title)), B)
        s.text(r, 28, '%d' % num, Y)
        s.put(r, 0, [STAR, ALIEN_A, FROG, SKIER, HEART, MINE, XMARK, 0x9F, BALL, CHOPPER, RACECAR, FISH, BRICK, SHIP][i], [Y, M, G, W, R, R, C, Y, G, Y, R, C, M, C][i])
    s.text(21, 0, ' All games: SPACE starts, digits', G)
    s.text(22, 0, ' or I leave. S switches sound.', G)

    for k, (num, gid, title, tune, col, blurb) in enumerate(GAMES):
        prev = GAMES[k - 1][0] if k > 0 else 500
        nxt = GAMES[k + 1][0] if k + 1 < len(GAMES) else 500
        if gid == 7:
            p = P.Page(num, 'silence', gid, 0, (0, 0, 0, 0), ('Red', 'Green', 'Yellow', 'Cyan'))
        else:
            p = P.page(num, tune=tune, game=gid, **P.FAST(('Games', 500), ('Prev', prev), ('Next', nxt), ('Index', 100)))
        s = p.sub()
        GAME_DRAW[gid](s, title, col)
        s.fill(22, 22, K)
        s.text(22, 0, blurb[:32], C)

def g_worm(s, t, col):
    frame(s, t, col)
    s.fill(3, 3, K, ink=G, ch=SOLID); s.fill(21, 21, K, ink=G, ch=SOLID)
    s.fill(3, 21, K, 0, 0, ink=G, ch=SOLID); s.fill(3, 21, K, 31, 31, ink=G, ch=SOLID)
    s.big(6, 6, 'WORMFAX', G)
    for i in range(6): s.put(10, 10 + i, SOLID, G)
    s.put(10, 16, SOLID, Y); s.put(10, 20, STAR, R)
    press(s, 14)
    s.center(16, 'Each star makes you longer', W)

def g_brick(s, t, col):
    frame(s, t, col)
    s.fill(3, 3, K, ink=B, ch=SOLID)
    s.fill(3, 21, K, 0, 0, ink=B, ch=SOLID); s.fill(3, 21, K, 31, 31, ink=B, ch=SOLID)
    for r, c in zip(range(5, 10), (R, M, Y, G, C)):
        for x in range(1, 31): s.put(r, x, BRICK, c)
    s.put(19, 15, BALL, W)
    for x in range(13, 18): s.put(20, x, 0x83, C)
    press(s, 13)

def g_raiders(s, t, col):
    frame(s, t, col)
    for r, c in zip(range(4), (R, M, Y, G)):
        for i in range(8): s.put(5 + 2 * r, 2 + 3 * i, ALIEN_A + (i & 1), c)
    s.put(20, 15, SHIP, C)
    press(s, 15)

def g_toad(s, t, col):
    frame(s, t, col)
    s.fill(3, 3, K); s.center(3, 'Get home to the pond!', C)
    s.fill(4, 5, G, ink=Y); s.text(4, 0, '~~~~ HOME POND ~~~~~ HOME POND ~', B, G)
    s.fill(10, 10, G); s.fill(15, 15, G)
    for x in range(0, 32, 2): s.put(10, x, TREE, Y, G)
    s.put(15, 15, FROG, Y, G)
    for r in list(range(6, 10)) + list(range(11, 15)):
        for x in range(32): s.put(r, x, 0x8C if (x % 4 == 0 and r in (7, 12)) else 32, W, K)
    s.fill(16, 21, K)
    press(s, 18)
    s.center(20, 'Mind the traffic!', R)

def g_slalom(s, t, col):
    frame(s, t, col)
    s.fill(3, 21, B)
    mountain = ["................................................................",
                "......#...........................##.............#.............",
                ".....###.........#...............####...........###............",
                "....#####.......###.............######.........#####...........",
                "...#######.....#####...........########.......#######..........",
                "..#########...#######.........##########.....#########.........",
                ".###########.#########.......############...###########........",
                "######################.....##############.##############.......",
                "########################.################################......"]
    s.pixels(3, 0, mountain, W, B)
    s.fill(7, 21, W, 8, 23, ink=K)
    for r in range(7, 22, 2):
        s.put(r, 3 + (r % 4), TREE, G, B); s.put(r, 27 + (r % 3), TREE, G, B)
    s.put(7, 15, SKIER, B, W)
    s.put(13, 11, FLAG, R, W); s.put(13, 16, FLAG, R, W); s.put(18, 20, TREE, G, W)
    s.center(10, 'PRESS SPACE', R, W, 8, 23); s.center(11, 'TO PLAY', R, W, 8, 23)

def g_hilo(s, t, col):
    frame(s, t, col, hud=False)
    s.text(2, 20, 'SCORE', Y); s.text(2, 26, '00000', Y)
    for i in range(5):
        c0 = 1 + 6 * i
        s.fill(5, 10, B, c0, c0 + 4, ink=C, ch=0xD9)
    s.fill(5, 10, W, 1, 5, ink=R)
    s.text(5, 1, ' 7', R, W); s.put(7, 3, HEART, R, W); s.put(8, 3, HEART, R, W); s.text(10, 4, ' 7', R, W)
    press(s, 13)
    s.center(16, 'Q = HIGHER     A = LOWER', C)
    s.center(18, 'Aces low. Equal cards win.', W)

def g_simon(s, t, col):
    frame(s, t, col, hud=False)
    s.text(2, 20, 'SCORE', Y); s.text(2, 26, '00000', Y)
    for (r, c, colr) in ((5, 3, R), (5, 18, G), (12, 3, Y), (12, 18, C)):
        s.fill(r, r + 5, K, c, c + 10, ink=colr, ch=0xFF)
    s.text(8, 6, ' R KEY ', R); s.text(8, 21, ' G KEY ', G); s.text(15, 6, ' Y KEY ', Y); s.text(15, 21, ' C KEY ', C)
    press(s, 19)

def g_mines(s, t, col):
    frame(s, t, col, hud=False)
    s.text(2, 18, 'CLEARED', Y); s.text(2, 26, '00000', Y)
    s.fill(6, 17, B, 8, 23, ink=C, ch=0xD9)
    s.fill(5, 5, K, 7, 24, ink=R, ch=0x8C); s.fill(18, 18, K, 7, 24, ink=R, ch=0x8C)
    s.fill(5, 18, K, 7, 7, ink=R, ch=0x95); s.fill(5, 18, K, 24, 24, ink=R, ch=0xAA)
    s.text(4, 8, '24 MINES ARE HIDDEN', R)
    press(s, 20)

def g_xo(s, t, col):
    frame(s, t, col, hud=False)
    s.fill(8, 8, W, 8, 24); s.fill(12, 12, W, 8, 24)
    s.fill(5, 15, W, 13, 13); s.fill(5, 15, W, 19, 19)
    s.text(3, 1, 'You are X. Beat the computer!', C)
    s.text(20, 0, ' YOU 00 CATFAX 00 DRAWS 00', W)
    press(s, 17)

def g_blocks(s, t, col):
    frame(s, t, col, hud=False)
    s.fill(3, 21, K, 10, 10, ink=B, ch=SOLID); s.fill(3, 21, K, 21, 21, ink=B, ch=SOLID)
    s.fill(21, 21, K, 10, 21, ink=B, ch=SOLID)
    s.text(5, 24, 'SCORE', Y); s.text(6, 25, '00000', Y)
    s.text(9, 24, 'LINES', C); s.text(10, 25, '00000', C)
    s.text(13, 23, 'O P move', W); s.text(14, 23, 'Q turn', W); s.text(15, 23, 'A drop', W)
    pieces = [(4, 1, C, [(0, 0), (0, 1), (0, 2), (0, 3)]), (7, 2, Y, [(0, 0), (0, 1), (1, 0), (1, 1)]), (11, 1, M, [(0, 1), (1, 0), (1, 1), (1, 2)]), (15, 2, G, [(0, 1), (0, 2), (1, 0), (1, 1)])]
    for r, c, colr, cells in pieces:
        for dy, dx in cells: s.put(r + dy, c + dx, 32, K, colr)
    s.fill(18, 20, R, 11, 20); s.fill(17, 17, M, 11, 13); s.fill(17, 17, C, 15, 20)
    s.text(10, 11, ' PRESS   ', Y); s.text(11, 11, ' SPACE   ', Y)

def g_react(s, t, col):
    frame(s, t, col, hud=False)
    s.fill(6, 16, Y, 4, 27); s.fill(7, 15, R, 5, 26)
    s.text(10, 7, 'PRESS SPACE...', W, R); s.text(11, 7, 'PRESS SPACE...', W, R)
    s.rowf[10] = 1; s.rowf[11] = 2
    s.text(18, 9, 'BEST TIME', C); s.text(18, 20, '9999 ms', Y)
    s.center(20, 'Under 250 ms is ace!', G)

def g_chopper(s, t, col):
    frame(s, t, col)
    s.fill(3, 4, K, ink=G, ch=SOLID); s.fill(21, 21, K, ink=G, ch=SOLID)
    s.fill(3, 21, K, 0, 7, ink=G, ch=SOLID); s.fill(3, 21, K, 30, 31, ink=G, ch=SOLID)
    s.fill(5, 20, K, 8, 29)
    s.fill(5, 7, K, 8, 29, ink=G, ch=SOLID); s.fill(18, 20, K, 8, 29, ink=G, ch=SOLID)
    s.put(12, 8, CHOPPER, Y)
    s.center(12, 'PRESS SPACE', Y, None, 8, 29)

def g_rally(s, t, col):
    frame(s, t, col)
    s.fill(3, 21, G, 0, 7, ink=Y, ch=0xD9); s.fill(3, 21, G, 24, 31, ink=Y, ch=0xD9)
    s.fill(3, 3, K, 8, 23, ink=W, ch=0xB3); s.fill(20, 21, K, 8, 23, ink=W, ch=0x8C)
    s.fill(4, 19, G, 8, 23, ink=Y, ch=0xD9)
    s.fill(4, 19, K, 11, 20)
    s.put(19, 15, RACECAR, Y); s.put(8, 13, RACECAR, R); s.put(13, 18, RACECAR, C)
    s.text(11, 11, '  PRESS ', Y); s.text(12, 11, '  SPACE ', Y)

def g_fish(s, t, col):
    frame(s, t, col)
    s.fill(3, 21, K, 0, 0, ink=B, ch=SOLID); s.fill(3, 21, K, 31, 31, ink=B, ch=SOLID)
    s.fill(3, 3, K, ink=B, ch=SOLID); s.fill(21, 21, B, 0, 31, ink=C, ch=0xD9)
    s.put(8, 6, FISH, C); s.put(11, 20, FISH, C); s.put(6, 14, MINE, R)
    s.put(20, 15, CATFACE, Y)
    press(s, 14)
    s.center(16, 'Three missed fish and no tea!', W)

GAME_DRAW = {1: g_worm, 2: g_brick, 3: g_raiders, 4: g_toad, 5: g_slalom, 6: g_hilo, 7: g_simon, 8: g_mines,
             9: g_xo, 10: g_blocks, 11: g_react, 12: g_chopper, 13: g_rally, 14: g_fish}
