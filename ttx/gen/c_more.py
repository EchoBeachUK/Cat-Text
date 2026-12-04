"""Regional weather 209, proverbs 177, Christmas 179, story 820, bingo 777"""
import random
from ttx import *

def banner(s, t, paper, ink, sub=None, subink=W):
    s.titlebar(t, paper, ink, sub, subink)

def make(P):
    rng = random.Random(209)
    p = P.page(209, tune='Weatherfront', **P.FAST(('Weather', 200), ('Map', 201), ('Towns', 203), ('Index', 100)))
    regions = [('NORTH', 'Snow showers on the hills, sunny spells in the glens. Very cold.', -2, 4),
               ('NORTH EAST', 'Bright and breezy with a few showers near the coast.', 1, 6),
               ('NORTH WEST', 'Rain clearing by lunchtime, then sunshine and showers.', 3, 8),
               ('MIDLANDS', 'A frosty start, then dry and bright. Fog later.', 0, 7),
               ('EAST', 'Grey and drizzly, brightening up by the evening.', 2, 8),
               ('WALES', 'Heavy rain at first, gales on the coasts.', 4, 9),
               ('SOUTH WEST', 'Mild and damp with low cloud on the moors.', 6, 11),
               ('SOUTH EAST', 'Sunny and crisp. A fine day for a walk.', 1, 9)]
    for name, txt, lo, hi in regions:
        s = p.sub()
        s.titlebar('REGIONS', B, Y)
        s.dh(4, 1, name, C)
        r = s.wrap(7, 1, txt, 30, W) + 1
        s.text(r + 1, 1, 'Max', R); s.text(r + 1, 6, '%dC' % hi, Y)
        s.text(r + 2, 1, 'Min', C); s.text(r + 2, 6, '%dC' % lo, Y)
        s.text(r + 4, 1, 'Wind', G); s.text(r + 4, 6, rng.choice(['W 15mph', 'SW 25mph', 'NW 30mph', 'Light']), W)
        s.text(21, 1, 'Next region in 8 seconds', B)

    p = P.page(177, tune='Test Card', **P.FAST(('Fun', 170), ('Riddles', 173), ('History', 175), ('Index', 100)))
    sayings = [('A watched pot never boils.', 'Be patient!'), ('Many hands make light work.', 'Share the jobs.'),
               ('Every cloud has a silver lining.', 'Look on the bright side.'), ('The early bird catches the worm.', 'Get up and go.'),
               ('Don\'t count your chickens before they hatch.', 'Wait and see.'), ('When the cat\'s away the mice will play.', 'Mind the shop.'),
               ('Look before you leap.', 'Think first.'), ('Rome was not built in a day.', 'Big jobs take time.')]
    for a, b in sayings:
        s = p.sub()
        s.titlebar('SAYINGS', B, Y)
        s.fill(6, 13, B, 2, 29)
        s.wrap(8, 4, a, 24, Y, maxr=12)
        s.text(15, 4, 'Meaning:', C); s.conceal(16, 4, b, K)
        s.text(21, 1, 'X shows what it means', G)

    p = P.page(179, tune='Lucky Dip', **P.FAST(('Index', 100), ('Kids', 800), ('Recipes', 176), ('TV', 400)))
    s = p.sub()
    s.fill(1, 22, B)
    s.titlebar('CHRISTMAS', R, W)
    tree = []
    for y in range(36):
        w = (y % 12) + y // 3
        tree.append(''.join('G' if abs(x - 20) <= w // 1 and y > 0 else '.' for x in range(41)))
    tree = tree[:33] + ['..................RRRRR..................'] * 3
    s.image(4, 1, tree, {'G': G, 'R': R})
    rr = random.Random(5)
    for k in range(10): s.put(rr.randint(6, 13), rr.randint(5, 16), BALL, rr.choice([R, Y, M, C]))
    s.put(4, 11, STAR, Y, B)
    s.text(5, 22, 'ONLY', W, B); s.dh(6, 22, '21', Y, B); s.text(8, 22, 'SLEEPS', W, B); s.text(9, 22, 'TO GO!', W, B)
    s.text(12, 22, 'Shop', C, B); s.text(13, 22, 'early', C, B); s.text(14, 22, 'for', C, B); s.text(15, 22, 'stamps!', C, B)
    s.text(18, 22, 'Last', M, B); s.text(19, 22, 'post', M, B); s.text(20, 22, '19 Dec', M, B)
    for k in range(14): s.put(rr.randint(3, 21), rr.choice([0, 1, 19, 20, 30, 31]), 0x2A, W, B)

    # 820 story serial
    chapters = ['Kit the cat lived above a television shop in Saltby. Every night, when the shop was dark, the tellies glowed with teletext pages.',
                'One night Kit pressed the buttons with a paw. 1, 0, 0. The screen filled with colours and a tiny voice said: "Hello, Kit!"',
                'It was Pixel, a little block-shaped creature who lived inside page 100. "I am lost," said Pixel. "I need to get home to page 888."',
                'Kit typed 8, 8, 8, but the header numbers rolled and rolled. "The pages are jumbled!" cried Pixel. "We must find the colour keys."',
                'Red took them to the news. Green showed them the weather. Yellow led to the TV guide, and Cyan to a game full of falling blocks.',
                'At last Kit found page 888. Pixel waved goodbye and hopped inside. "Visit any time," said Pixel. "Just type my number!" THE END']
    p = P.page(820, tune='Kids Club', **P.FAST(('Kids', 800), ('Jokes', 801), ('Draw', 804), ('Index', 100)))
    for i, ch in enumerate(chapters):
        s = p.sub()
        s.titlebar('STORY', M, Y); s.text(2, 15, 'KIT AND PIXEL', W, M)
        s.text(4, 1, 'Chapter %d' % (i + 1), C)
        r = s.wrap(6, 1, ch, 30, W)
        s.pixels(16, 2, ["#......#", "##....##", "########", "#.##.#.#", "########", "##.##.##", ".######."], Y)
        s.pixels(17, 24, ["######", "#.##.#", "######", "#....#", "######"], C)

    # 777 bingo / lucky numbers
    p = P.page(777, tune='Lucky Dip', **P.FAST(('Index', 100), ('Games', 500), ('Quiz', 171), ('Fun', 170)))
    rr = random.Random(777)
    for k in range(3):
        s = p.sub()
        s.titlebar('LUCKY 7', Y, R)
        s.text(4, 1, 'Tonight\'s CATFAX bingo numbers', C)
        nums = sorted(rr.sample(range(1, 91), 12))
        for i, n in enumerate(nums):
            r = 7 + (i // 4) * 3; c = 2 + (i % 4) * 7
            s.fill(r, r + 1, [R, B, G, M][i % 4], c, c + 4)
            s.dh(r, c + 1, '%2d' % n, Y, [R, B, G, M][i % 4])
        s.text(17, 1, 'Full house? Shout BINGO and', W); s.text(18, 1, 'tell the cat.', W)
        s.text(20, 1, 'Game %d of 3' % (k + 1), Y)
