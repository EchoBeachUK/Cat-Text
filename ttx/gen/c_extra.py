"""Showbiz 160-165, BASIC corner 450-455, art gallery 650-656, puzzles 460"""
import random
from ttx import *

def banner(s, t, paper, ink, sub=None, subink=W):
    s.titlebar(t, paper, ink, sub, subink)

def chart(P, num, title, paper, ink, items, tune, links, sub):
    p = P.page(num, tune=tune, **P.FAST(*links))
    rng = random.Random(num)
    for k in range(0, len(items), 10):
        s = p.sub()
        banner(s, title, paper, ink, sub)
        for i, (a, b) in enumerate(items[k:k + 10]):
            pos = k + i + 1
            r = 4 + i * 2 - (0 if True else 0)
            mv = rng.choice([UP, UP, DOWN, DOWN, 0x2D, STAR])
            s.text(4 + i * 1 + (i // 5), 1, '%2d' % pos, Y)
            s.put(4 + i + (i // 5), 4, mv, {UP: G, DOWN: R, 0x2D: W, STAR: Y}[mv])
            s.text(4 + i + (i // 5), 6, a[:12], W)
            s.text(4 + i + (i // 5), 19, b[:13], C)
        s.text(21, 1, '{y}' + chr(STAR) + '{w} new  {g}' + chr(UP) + '{w} up  {r}' + chr(DOWN) + '{w} down', W)

def make(P):
    p = P.page(160, tune='Prime Time', **P.FAST(('Index', 100), ('Pop', 161), ('Games', 162), ('Films', 163)))
    s = p.sub()
    s.fill(1, 4, M)
    s.big(1, 1, 'SHOWBIZ', Y, M, scale=1)
    s.text(3, 1, 'Stars, charts and gossip', W, M)
    s.image(1, 24, ["..Y..", ".YYY.", "YYYYY", ".YYY.", "Y...Y"] , {'Y': W})
    items = [('Pop chart top 20', 161), ('Computer games chart', 162), ('Cinema reviews', 163), ('Book chart', 164),
             ('Star gossip', 165), ('TV guide', 400), ('Jukebox', 610)]
    for i, (t, n) in enumerate(items):
        s.text(6 + i * 2, 2, t, W if i % 2 == 0 else C); s.text(6 + i * 2, 2 + len(t), '.' * (25 - len(t)), M); s.text(6 + i * 2, 28, str(n), Y)
    pop = [('The Velvet Foxes', 'Neon Rain'), ('Kitty Starr', 'Heartbeat Radio'), ('Moonlight Express', 'Run Tonight'),
           ('Dee and the Daisies', 'Paper Planes'), ('Captain Sunshine', 'Holiday Fever'), ('The Lamplighters', 'Cold Hands'),
           ('Rosa Montero', 'Summer Rain'), ('Static Kids', 'Video Love'), ('Big Ron Band', 'Rock the Pier'), ('Jade Avenue', 'Silver'),
           ('The Hummingbirds', 'Telephone'), ('Max Volume', 'Turbo Heart'), ('Tilly Lane', 'Sunday Girl'), ('Echo Echo', 'Echo'),
           ('The Tin Robots', 'Beep Beep'), ('Saffron', 'Dancing Shoes'), ('Night Shift', 'Midnight Bus'), ('Polka Dot', 'Spotty'),
           ('Grey Parrots', 'Pieces of Eight'), ('Cosmo', 'Satellite')]
    chart(P, 161, 'POP 20', B, Y, pop, 'Arcade Rush', [('Showbiz', 160), ('Games', 162), ('Jukebox', 610), ('Index', 100)], 'THIS WEEK')
    games = [('Galaxy Garage', 'Mycat'), ('Pixel Raiders', 'CATFAX'), ('Moon Miner', 'Bytewise'), ('Haunted Hamper', 'Spooksoft'),
             ('Turbo Tortoise', 'Shellware'), ('Wizard Wally', 'Mycat'), ('Jungle Jam', 'Vinesoft'), ('Robo Rescue', 'Cogworks'),
             ('Castle Crumble', 'Brickbyte'), ('Space Hamster', 'Wheelies'), ('Penguin Panic', 'Iceberg'), ('Toad Road', 'CATFAX'),
             ('Dungeon Dash', 'Keymaster'), ('Fruit Bandit', 'Arcadia'), ('Lunar Lolly', 'Sweetcode'), ('Bat & Brick', 'CATFAX'),
             ('Snowball Fight', 'Frostbyte'), ('Treasure Trawl', 'Seadog'), ('Clockwork Kev', 'Tick Tock'), ('Pogo Pete', 'Bouncy')]
    chart(P, 162, 'GAMES 20', G, K, games, 'Arcade Rush', [('Showbiz', 160), ('Pop', 161), ('Arcade', 500), ('Index', 100)], 'COMPUTER')
    books = [('The Silent Pier', 'J. Marlowe'), ('Cooking for Cats', 'P. Whiskers'), ('Mill Street Diary', 'A. Holt'),
             ('Moon Over Saltby', 'R. Ellery'), ('BASIC in a Week', 'D. Byte'), ('The Lost Clock', 'S. Ashworth'),
             ('Garden Year', 'A. Dunmore'), ('Rocket Rabbit', 'Kit Cat'), ('Mystery Train', 'E. Pike'), ('Sea Shanties', 'C. Gull')]
    chart(P, 164, 'BOOKS', W, R, books, 'Test Card', [('Showbiz', 160), ('Films', 163), ('Gossip', 165), ('Index', 100)], 'BESTSELLERS')

    p = P.page(163, tune='Night Owl', **P.FAST(('Showbiz', 160), ('Books', 164), ('TV', 400), ('Index', 100)))
    reviews = [('STARSHIP DAWN', 4, 'Laser battles and a lovable robot. The special effects will knock your socks off.'),
               ('THE GHOST OF GULL ROCK', 3, 'Spooky fun for older children. Bring a cushion to hide behind.'),
               ('HOLIDAY ON ICE', 2, 'A skating comedy that slips up too often. Good songs though.'),
               ('DETECTIVE DOG', 5, 'A beagle solves the crime of the century. Best family film of the year.')]
    for i in range(0, 4, 2):
        s = p.sub()
        banner(s, 'CINEMA', K, Y, 'NEW FILMS')
        s.titlebar('CINEMA', K, Y)
        r = 4
        for t, st, txt in reviews[i:i + 2]:
            s.text(r, 1, t, Y); s.text(r, 26, '*' * st, R); r += 1
            r = s.wrap(r, 1, txt, 30, W) + 2
    p = P.page(165, tune='Prime Time', **P.FAST(('Showbiz', 160), ('Pop', 161), ('Soaps', 411), ('Index', 100)))
    gossip = ['Kitty Starr has bought a castle in Scotland. She says it is "mostly for the cats".',
              'Harbour Lights actress Molly Bright is to marry the drummer from The Velvet Foxes in the spring.',
              'Quiz host Gerry Spinner\'s famous wheel has been sent away for repairs after a wobble.',
              'Captain Sunshine will spend Christmas on a desert island. His mum is not pleased.']
    for k in range(0, 4, 2):
        s = p.sub()
        banner(s, 'GOSSIP', M, W, 'STAR NEWS')
        r = 4
        for g in gossip[k:k + 2]:
            s.put(r, 1, STAR, Y); r = s.wrap(r, 3, g, 28, W if r < 9 else C) + 2

    # 450 BASIC corner
    p = P.page(450, tune='Space Dust', **P.FAST(('Index', 100), ('Lesson 1', 451), ('Sci-Tech', 185), ('Games', 500)))
    s = p.sub()
    s.fill(1, 4, W); s.big(1, 1, 'CODE CLUB', B, W); s.text(4, 1, 'Learn to program your computer', K, W)
    lessons = [(451, 'PRINT and GOTO', ['10 PRINT "HELLO CATFAX"', '20 GOTO 10'], 'This fills the screen with greetings. Press BREAK to stop it!'),
               (452, 'Counting with FOR', ['10 FOR N=1 TO 10', '20 PRINT N, N*N', '30 NEXT N'], 'Prints the numbers 1 to 10 and their squares.'),
               (453, 'Making noises', ['10 FOR N=0 TO 20', '20 BEEP 0.1,N', '30 NEXT N'], 'Plays a rising scale. Try changing the 0.1 to 0.5.'),
               (454, 'Colours', ['10 FOR C=0 TO 7', '20 BORDER C', '30 PAUSE 25', '40 NEXT C'], 'Flashes the border through all eight colours.'),
               (455, 'Guess the number', ['10 LET N=INT (RND*100)+1', '20 INPUT "GUESS ";G', '30 IF G<N THEN PRINT "HIGHER"',
                                          '40 IF G>N THEN PRINT "LOWER"', '50 IF G<>N THEN GOTO 20', '60 PRINT "WELL DONE!"'],
                'Your very own game in six lines!')]
    for i, (n, t, code, txt) in enumerate(lessons):
        s.text(6 + i * 2, 2, 'Lesson %d: %s' % (i + 1, t), W if i % 2 == 0 else C); s.text(6 + i * 2, 28, str(n), Y)
    s.text(19, 1, 'Type the listings in BASIC,', G); s.text(20, 1, 'then RUN them!', G)
    for i, (n, t, code, txt) in enumerate(lessons):
        nxt = lessons[(i + 1) % len(lessons)][0]
        p = P.page(n, tune='Space Dust', **P.FAST(('Code', 450), ('Next', nxt), ('Sci-Tech', 185), ('Index', 100)))
        s = p.sub()
        s.titlebar('LESSON %d' % (i + 1), W, B)
        s.text(4, 1, t.upper(), Y)
        s.fill(6, 6 + len(code) + 1, W, 1, 30)
        for k, line in enumerate(code):
            s.text(7 + k, 2, line[:28], K, W)
        r = s.wrap(8 + len(code) + 1, 1, txt, 30, C)

    # 460 puzzles
    p = P.page(460, tune='Lucky Dip', **P.FAST(('Fun', 170), ('Quiz', 171), ('Riddles', 173), ('Index', 100)))
    puzzles = [('ANAGRAMS', [('TAC FAX', 'CATFAX'), ('LEVAR TV', 'TRAVEL'), ('THREE AW', 'WEATHER'), ('MAGES', 'GAMES')]),
               ('MISSING NUMBERS', [('2, 4, 6, ?, 10', '8'), ('1, 3, 9, 27, ?', '81'), ('5, 10, 20, 40, ?', '80'), ('1, 1, 2, 3, 5, ?', '8')]),
               ('ODD ONE OUT', [('Cat, Dog, Car, Cow', 'Car'), ('Red, Blue, Tuesday', 'Tuesday'), ('2, 4, 7, 8', '7'), ('Oak, Ash, Rose, Elm', 'Rose')])]
    for t, qs in puzzles:
        s = p.sub()
        banner(s, 'PUZZLES', C, B, t)
        r = 5
        for q, a in qs:
            s.text(r, 1, q, W); s.text(r + 1, 3, 'Answer:', G); s.conceal(r + 1, 11, a, K); r += 3
        s.fill(21, 21, B); s.center(21, 'X reveals the answers', Y, B)

    # 650 art gallery
    p = P.page(650, tune='Test Card', **P.FAST(('Index', 100), ('Gallery', 651), ('Kids', 800), ('Jukebox', 610)))
    s = p.sub()
    s.fill(1, 22, K)
    s.titlebar('GALLERY', M, Y)
    s.text(4, 1, 'Pictures made from blocks', C)
    arts = [(651, 'LIGHTHOUSE'), (652, 'STEAM TRAIN'), (653, 'CASTLE'), (654, 'SEASIDE'), (655, 'NIGHT CITY'), (656, 'CAT NAP')]
    for i, (n, t) in enumerate(arts):
        s.text(6 + i * 2, 2, t, W if i % 2 == 0 else C); s.text(6 + i * 2, 2 + len(t), '.' * (25 - len(t)), M); s.text(6 + i * 2, 28, str(n), Y)
    pics = gallery()
    for i, (n, t) in enumerate(arts):
        nxt = arts[(i + 1) % len(arts)][0]
        p = P.page(n, tune=['Night Owl', 'Racing Line', 'Minefield', 'Island Hopper', 'Late Late', 'Hearts Desire'][i],
                   **P.FAST(('Gallery', 650), ('Next', nxt), ('Kids', 800), ('Index', 100)))
        s = p.sub()
        pics[i](s)
        s.fill(22, 22, K); s.text(22, 1, t, Y); s.text(22, 20, 'by Kit', C)

def gallery():
    def lighthouse(s):
        s.fill(1, 14, B); s.fill(15, 21, B)
        art = []
        for y in range(63):
            row = ''
            for x in range(64):
                ch = '.'
                if y < 42 and 3 <= x - 30 + (0) <= 8 and 6 <= y:
                    pass
                cx = 32; half = 3 + y // 12
                if 8 <= y < 44 and abs(x - cx) <= half:
                    ch = 'R' if (y // 6) % 2 == 0 else 'W'
                if 2 <= y < 8 and abs(x - cx) <= 3: ch = 'Y'
                if y < 8 and 4 <= y and abs(x - cx) > 3 and abs(x - cx) < 30 and abs((y - 5) * 6) < abs(x - cx) and (x < cx) == ((x // 1) % 1 == 0): ch = 'L' if x < cx and y in (4, 5, 6) and x > 6 else ch
                if y >= 44 and (x < 20 + (y - 44) // 2 or x > 44 - (y - 44)): ch = 'G' if y < 52 else ch
                if y >= 52: ch = 'C' if (x + y) % 5 else 'W'
                if y >= 44 and y < 52 and 20 <= x <= 44: ch = 'K'
                row += ch
            art.append(row)
        s.image(1, 0, art, {'R': R, 'W': W, 'Y': Y, 'L': Y, 'G': G, 'C': C, 'K': K})
        for (r, c) in [(2, 3), (3, 26), (5, 8), (2, 18), (6, 29), (8, 2)]: s.put(r, c, 0x2A, W, B)
    def train(s):
        s.fill(1, 12, C); s.fill(13, 21, G)
        art = ["......WW.......................", ".....WWWW......................", "....WWW........................",
               "....KK.........................", "....KK....RRRRR.....YYYYYYYY...", "..KKKKKKKKRRRRR.....YYYYYYYY...",
               "..KKKKKKKKRRRRR.....YYYYYYYY...", "..KKKKKKKKRRRRRR....YYYYYYYY...", "RRKKKKKKKKRRRRRR.KK.YYYYYYYY...",
               "..K.KK..K.KK..K.....K..K..K....", ".KKK.KKK..KKK......KK..KK......", "WWWWWWWWWWWWWWWWWWWWWWWWWWWWWWW"]
        s.image(8, 0, [''.join(c + c for c in row) for row in art], {'W': W, 'K': K, 'R': R, 'Y': Y})
        s.image(2, 22, ["..YYY..", ".YYYYY.", "YYYYYYY", ".YYYYY.", "..YYY.."], {'Y': Y})
    def castle(s):
        s.fill(1, 21, B)
        art = []
        for y in range(54):
            row = ''
            for x in range(64):
                ch = '.'
                tower = (8 <= x <= 18) or (46 <= x <= 56)
                if tower and y >= 10: ch = 'W'
                if tower and 6 <= y < 10 and (x % 4) < 2: ch = 'W'
                if 18 < x < 46 and y >= 22: ch = 'W'
                if 18 < x < 46 and 18 <= y < 22 and (x % 4) < 2: ch = 'W'
                if 28 <= x <= 36 and y >= 38: ch = 'K'
                if tower and 18 <= y <= 22 and (x in (12, 13, 50, 51)): ch = 'Y'
                if 10 <= x <= 16 and y < 6 and x - 10 <= 2 * (5 - y): pass
                if x in (13, 51) and 0 <= y < 6: ch = 'R' if y < 3 else 'W'
                if y >= 50: ch = 'G'
                row += ch
            art.append(row)
        s.image(3, 0, art, {'W': W, 'K': K, 'Y': Y, 'R': R, 'G': G})
        for (r, c) in [(1, 3), (2, 27), (4, 21), (1, 14)]: s.put(r, c, STAR, Y, B)
    def seaside(s):
        s.fill(1, 9, C); s.fill(10, 15, B); s.fill(16, 21, Y)
        s.image(1, 2, ["..YYY..", ".YYYYY.", "YYYYYYY", ".YYYYY.", "..YYY.."], {'Y': Y})
        s.image(7, 10, ["....W.....", "....WW....", "....WWW...", "....W.....", "RRRRRRRRRR", ".RRRRRRRR."], {'W': W, 'R': R})
        s.image(13, 20, ["....R....", "...RRR...", "..RRRRR..", "RRRRRRRRR", "....K....", "....K....", "....K....", "....K...."], {'R': R, 'K': K})
        for c in range(0, 32, 3): s.put(10, c, 0x8C, W, B)
        s.image(17, 3, [".MMM.", "MMMMM", ".MMM."], {'M': M})
        s.image(2, 20, ["WW.WW......", "..W........", "......WW.WW", "........W.."], {'W': K})
    def city(s):
        s.fill(1, 21, B)
        rng = random.Random(655)
        x = 0
        while x < 32:
            w = rng.randint(3, 5); h = rng.randint(6, 16)
            for r in range(21 - h, 22):
                for c in range(x, min(32, x + w)):
                    lit = rng.random() < 0.35
                    s.put(r, c, 0xC0 | (rng.randint(1, 63) if lit else 0), Y, K)
            x += w + rng.randint(0, 1)
        s.image(2, 24, ["..WWW", ".WW..", "WW...", ".WW..", "..WWW"], {'W': W})
        for (r, c) in [(1, 3), (3, 10), (2, 17), (5, 6), (4, 14)]: s.put(r, c, 0x2E, W, B)
    def catnap(s):
        s.fill(1, 21, M)
        art = ["....................................", ".....#.......#......................", ".....##.....##......................",
               ".....#########......................", "....###########.....................", "....##.##.##.##.....................",
               "....###########.....................", "....############################....", "...##############################...",
               "...###############################..", "...###############################..", "...##############################...",
               "....############################....", ".....######################.#####..", "...........................######..",
               "............................####...."]
        s.pixels(6, 6, art, Y, M)
        s.text(4, 20, 'z', W, M); s.text(3, 22, 'Z', W, M); s.text(2, 24, 'Z', W, M)
        s.fill(16, 21, R); s.image(16, 0, ["RYRYRYRYRYRYRYRYRYRYRYRYRYRYRYRYRYRYRYRYRYRYRYRYRYRYRYRYRYRYRYRY"] * 3, {'R': R, 'Y': Y})
    return [lighthouse, train, castle, seaside, city, catnap]
