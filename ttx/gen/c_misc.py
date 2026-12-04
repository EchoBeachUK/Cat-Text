"""About 600-601, jukebox 610-634, small ads 700-704, kids 800-805, test card 898-899"""
import random
from ttx import *
from content import logo, CAT_HEAD

def banner(s, t, paper, ink, sub=None, subink=W):
    s.titlebar(t, paper, ink, sub, subink)

def make(P):
    rng = random.Random(600)
    # 600 about
    p = P.page(600, tune='CATFAX Theme', **P.FAST(('Index', 100), ('Help', 601), ('Jukebox', 610), ('Games', 500)))
    p.counter_row = 6
    s = p.sub()
    logo(s)
    s.dh(6, 2, 'ABOUT CATFAX', Y)
    r = s.wrap(9, 1, 'CATFAX is a pretend teletext service from 1987, running on a ZX Spectrum 128.', 30, W) + 1
    r = s.wrap(r, 1, 'It holds over 150 pages, 24 original tunes and 14 games, all squeezed into 128K.', 30, C) + 1
    s.fill(17, 19, B)
    s.center(17, 'Written by Steve Broad', Y, B)
    s.center(18, 'for', W, B)
    s.center(19, 'MYCAT SOFTWARE', C, B)
    s.text(21, 1, 'All names and pages invented.', G)
    s = p.sub()
    logo(s)
    s.dh(6, 2, 'CREDITS', Y)
    lines = [('Idea & design', 'Steve Broad'), ('Publisher', 'Mycat Software'), ('Music', 'AY-3-8912, 3 voices'),
             ('Graphics', 'Teletext mosaics'), ('Clock', 'Starts at 5pm'), ('Year', '1987 (in spirit)')]
    for i, (a, b) in enumerate(lines):
        s.text(9 + i * 2, 1, a, C); s.text(9 + i * 2, 15, b, W)
    s.text(21, 1, 'Thanks for watching!', M)

    # 601 help
    p = P.page(601, tune='CATFAX Theme', **P.FAST(('Index', 100), ('About', 600), ('A-Z', 199), ('Games', 500)))
    s = p.sub()
    banner(s, 'HOW TO USE', G, K)
    keys = [('0-9', 'Type a 3-digit page'), ('R G Y C', 'Coloured Fastext links'), ('I', 'Jump to index page 100'),
            ('H', 'Hold the page'), ('N', 'Next subpage'), ('X', 'Reveal hidden answers'), ('S', 'Sound on or off'),
            ('SPACE', 'Start a game'), ('Q A O P', 'Move in games')]
    for i, (k, t) in enumerate(keys):
        s.text(4 + i * 2, 1, k, Y); s.text(4 + i * 2, 10, t, W)
    s.text(22, 1, 'The header rolls while it looks', C)

    # 610 jukebox index + 611.. tune pages
    import music
    names = [n for n, _ in music.TUNES] if music.TUNES else [n for n, _ in music.build_all()]
    p = P.page(610, tune='Test Card', **P.FAST(('Index', 100), ('First', 611), ('Radio', 420), ('Games', 500)))
    for k in range(0, len(names), 12):
        s = p.sub()
        banner(s, 'JUKEBOX', M, Y, '24 TUNES')
        for i, n in enumerate(names[k:k + 12]):
            r = 4 + i * 1 + i // 4
            s.put(r, 1, NOTE, [Y, C, G, W][i % 4])
            s.text(r, 3, n, W if i % 2 == 0 else C); s.text(r, 3 + len(n), '.' * (24 - len(n)), M); s.text(r, 28, str(611 + k + i), Y)
        s.text(21, 1, 'Each page plays its own tune', G)
    TEMPL = []
    for i, n in enumerate(names):
        num = 611 + i
        nxt = 611 + (i + 1) % len(names); prv = 611 + (i - 1) % len(names)
        p = P.page(num, tune=n, **P.FAST(('Jukebox', 610), ('Prev', prv), ('Next', nxt), ('Index', 100)))
        if i >= 5:
            p.share = TEMPL[i % 5]; continue
        TEMPL.append(p)
        s = p.sub()
        pal = [(B, Y), (M, W), (R, Y), (G, K), (C, B)][i % 5]
        s.fill(1, 22, pal[0])
        s.fill(2, 4, K, 2, 29)
        s.text(3, 4, 'NOW PLAYING', C, K)
        s.text(3, 20, 'TRACK   ', Y, K)
        s.dh(7, 1, ' ' * 30, pal[1], pal[0])
        # equaliser bars
        bars = []
        h = [rng.randint(3, 12) for _ in range(14)]
        for y in range(12):
            bars.append(''.join(('###.' if 12 - y <= h[x] else '....') for x in range(14)))
        s.pixels(11, 2, bars, pal[1], pal[0])
        s.text(16, 2, ''.join(chr(0x18) if q % 3 == 0 else ' ' for q in range(0)), W, pal[0])
        s.fill(17, 19, pal[0])
        s.text(18, 2, 'Original tune for CATFAX', W if pal[0] != C else B, pal[0])
        s.text(19, 2, 'AY-3-8912 sound chip', W if pal[0] != C else B, pal[0])
        s.text(21, 2, 'S = sound on/off', Y if pal[0] != Y else B, pal[0])

    # 700 small ads
    p = P.page(700, tune='Hearts Desire', **P.FAST(('Index', 100), ('For sale', 701), ('Hearts', 702), ('Pen pals', 703)))
    s = p.sub()
    s.fill(1, 4, Y); s.big(1, 1, 'SMALL ADS', R, Y); s.text(4, 1, 'Buy, sell, swap and meet!', B, Y)
    items = [('For sale', 701), ('Lonely hearts', 702), ('Pen pals', 703), ('Lost and found', 704)]
    for i, (t, n) in enumerate(items):
        s.text(7 + i * 2, 2, t, W); s.text(7 + i * 2, 2 + len(t), '.' * (25 - len(t)), Y); s.text(7 + i * 2, 28, str(n), Y)
    s.text(17, 1, 'Ads cost 10p a word. Ring the', C); s.text(18, 1, 'CATFAX ads desk any weekday.', C)
    ads = {
     701: ('FOR SALE', [('128K computer', 'With tape deck, two joysticks and 40 games. Hardly used. £95.'),
                        ('Bike', 'Racing bike, 10 gears, red, needs new bell. £30 ono.'),
                        ('Budgie cage', 'Large, with mirror and bell. Budgie not included. £5.'),
                        ('Tent', 'Four-berth frame tent. Slight smell of sausages. £40.'),
                        ('Records', '200 LPs, mostly brass bands. Offers.'),
                        ('Typewriter', 'Manual. The letter E sticks. £8.')]),
     702: ('HEARTS', [('BOX 101', 'Cheerful lady, 54, likes ballroom dancing and crosswords, seeks gentleman with own teeth.'),
                      ('BOX 102', 'Computer fan, 28, seeks player two. Must know the difference between Q and A.'),
                      ('BOX 103', 'Retired lighthouse keeper seeks company. Good at waiting.'),
                      ('BOX 104', 'Lady, 39, loves cats, walks and teletext. Write soon!')]),
     703: ('PEN PALS', [('Ingrid, 12', 'Sweden. Likes ponies and pop music.'), ('Marco, 14', 'Italy. Football mad, collects stamps.'),
                        ('Yuki, 13', 'Japan. Plays the piano and computer games.'), ('Tom, 11', 'Wales. Has a pet rat called Gerald.'),
                        ('Ama, 15', 'Ghana. Wants to be an astronaut.')]),
     704: ('LOST', [('LOST', 'Ginger cat, answers to Biscuit, last seen on church roof.'), ('FOUND', 'One glove, red, on the No 12 bus.'),
                    ('LOST', 'Town hall clock. Large. Reward.'), ('FOUND', 'A parrot that says CATFAX over and over.')]),
    }
    for n, (t, lst) in ads.items():
        p = P.page(n, tune='Hearts Desire', **P.FAST(('Ads', 700), ('Next', 701 + (n - 700) % 4), ('Index', 100), ('Fun', 170)))
        for k in range(0, len(lst), 3):
            s = p.sub()
            banner(s, t, Y, R)
            r = 4
            for a, b in lst[k:k + 3]:
                s.text(r, 1, a, Y); r += 1
                r = s.wrap(r, 2, b, 29, W if n != 702 else C) + 1

    # 800 kids club
    p = P.page(800, tune='Kids Club', **P.FAST(('Index', 100), ('Jokes', 801), ('Birthday', 802), ('Games', 500)))
    s = p.sub()
    s.fill(1, 22, B)
    s.fill(1, 4, Y); s.big(1, 1, 'KIDS CLUB', R, Y); s.text(4, 1, 'With Kit the CATFAX cat', B, Y)
    s.pixels(6, 20, CAT_HEAD, Y, B, oy=0)
    s.pixels(10, 20, ["...######..", "..########.", ".##########", ".##########", "..########.", "..##....##."], Y, B)
    items = [('Kit\'s jokes', 801), ('Birthdays', 802), ('Animal facts', 803), ('Draw it!', 804), ('Riddles', 173), ('Games', 500)]
    for i, (t, n) in enumerate(items):
        s.text(6 + i * 2, 1, t, W, B); s.text(6 + i * 2, 1 + len(t), '.' * (14 - len(t)), C, B); s.text(6 + i * 2, 15, str(n), Y, B)
    s.text(20, 1, 'Send your drawings to Kit!', G, B)
    p = P.page(801, tune='Kids Club', **P.FAST(('Kids', 800), ('Birthday', 802), ('Jokes', 172), ('Index', 100)))
    kj = [('Why did the cat sit on the computer?', 'To keep an eye on the mouse!'), ('What is a cat\'s favourite button?', 'Paws!'),
          ('What do cats eat for breakfast?', 'Mice Krispies!'), ('What do you call a pile of kittens?', 'A meow-ntain!')]
    for k in range(0, 4, 2):
        s = p.sub()
        banner(s, 'KIT JOKES', Y, R)
        r = 5
        for q, a in kj[k:k + 2]:
            s.put(r, 1, CATFACE, Y); r = s.wrap(r, 3, q, 28, C)
            s.conceal(r + 1, 3, a, K); r += 4
        s.text(21, 1, 'Press X for the answers', M)
    p = P.page(802, tune='Kids Club', **P.FAST(('Kids', 800), ('Facts', 803), ('Draw', 804), ('Index', 100)))
    s = p.sub()
    banner(s, 'BIRTHDAYS', M, Y)
    bd = ['Happy 7th birthday Lucy from Mum, Dad and Rex the dog', 'Happy 10th to Darren, love Nan and Grandad',
          'Many happy returns Jasmine, 9 today!', 'Happy birthday Sam (8) from all at Lowbridge Cubs']
    r = 4
    for b in bd:
        s.put(r, 1, HEART, R); r = s.wrap(r, 3, b, 28, W) + 1
    s.image(17, 10, ["....Y.Y.Y.....", "....R.R.R.....", "..WWWWWWWWW...", "..WMWMWMWMW...", "..WWWWWWWWW...", "MMMMMMMMMMMMM."], {'Y': Y, 'R': R, 'W': W, 'M': M})
    p = P.page(803, tune='Kids Club', **P.FAST(('Kids', 800), ('Draw', 804), ('Pets', 178), ('Index', 100)))
    facts = ['A snail can sleep for three years.', 'Cats have five toes on their front paws but four at the back.',
             'An octopus has three hearts.', 'A group of owls is called a parliament.', 'Hedgehogs can eat 200 beetles in a night.',
             'Penguins cannot fly but can swim very fast.']
    for k in range(0, 6, 3):
        s = p.sub()
        banner(s, 'ANIMALS', G, K, 'AMAZING FACTS')
        r = 5
        for f in facts[k:k + 3]:
            s.put(r, 1, STAR, Y); r = s.wrap(r, 3, f, 28, W) + 2
    # 804 draw it: mosaic art gallery
    p = P.page(804, tune='Kids Club', **P.FAST(('Kids', 800), ('Jokes', 801), ('Games', 500), ('Index', 100)))
    pics = [('A HOUSE', ["......RR......", ".....RRRR.....", "....RRRRRR....", "...RRRRRRRR...", "..RRRRRRRRRR..", "...WWWWWWWW...",
                         "...WCCWWCCW...", "...WCCWWCCW...", "...WWWYYWWW...", "...WWWYYWWW...", "GGGGGGGGGGGGGG"]),
            ('A ROCKET', [".....W.....", "....WWW....", "....WRW....", "...WWWWW...", "...WWCWW...", "...WWWWW...", "..RWWWWWR..",
                          ".RR.WWW.RR.", "....YYY....", "....RYR....", ".....Y....."]),
            ('A FISH', ["............", "..CCCCC..C..", ".CCKCCCCCC..", "CCCCCCCCCCC.", ".CCCCCCCCC..", "..CCCCC..C.."])]
    for t, art in pics:
        s = p.sub()
        banner(s, 'DRAW IT', C, B, 'BY KIT')
        s.image(5, 9, [''.join(ch + ch for ch in row) for row in art], {'R': R, 'W': W, 'C': C, 'Y': Y, 'G': G, 'K': K})
        s.text(19, 1, 'Kit drew ' + t.lower() + '!', Y)
        s.text(20, 1, 'Can you draw one in blocks?', C)

    # 898 test card
    p = P.page(898, tune='Test Card', **P.FAST(('Index', 100), ('Engineer', 899), ('Jukebox', 610), ('About', 600)))
    s = p.sub()
    cols = [W, Y, C, G, M, R, B, K]
    for i, c in enumerate(cols):
        s.fill(1, 13, c, i * 4, i * 4 + 3)
    s.fill(14, 15, K)
    for x in range(32):
        s.put(14, x, 0x80 | (0x15 if x % 2 else 0x2A), W)
        s.put(15, x, 32, W, [B, M, R, Y, G, C, W, K][x // 4])
    s.fill(16, 22, K)
    s.fill(17, 21, W, 8, 23)
    s.dh(18, 10, 'CATFAX', B, W); s.text(20, 9, ' TEST CARD 1 ', R, W)
    s.text(6, 10, ' CATFAX 1987 ', K, W)
    # 899 engineering page: char set
    p = P.page(899, **P.FAST(('Index', 100), ('Test', 898), ('', 0), ('', 0)))
    s = p.sub()
    s.fill(1, 1, B); s.text(1, 1, 'ENGINEERING TEST PAGE', Y, B)
    for i in range(256):
        if i < 32 or i >= 128:
            r = 3 + (i if i < 32 else i - 96) // 32 * 2
        else:
            r = 3 + (i // 32) * 2
        s.put(3 + (i // 32) * 2, i % 32, i, [W, C, Y, G, M, R, C, W][i // 32])
    s.text(19, 1, 'Mosaics: contiguous & separated', C)
    s.dh(20, 1, 'Double height CATFAX', Y)
