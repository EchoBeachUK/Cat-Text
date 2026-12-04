"""Last batch: 140 cat facts, 141 word of the day, 210 sky at night, 211 tides, 470 computer club,
830 knock knock, 840 times tables, 860 space facts"""
import random
from ttx import *

def banner(s, t, paper, ink, sub=None, subink=W):
    s.titlebar(t, paper, ink, sub, subink)

def make(P):
    p = P.page(140, tune='Kids Club', **P.FAST(('Pets', 178), ('Kids', 800), ('Fun', 170), ('Index', 100)))
    facts = ['A cat sleeps for about 15 hours every day. Lucky thing!',
             'Cats have five toes on their front paws but only four on the back ones.',
             'A group of kittens is called a kindle.',
             'Cats can jump up to six times their own length.',
             'A cat\'s nose print is as unique as a person\'s fingerprint.',
             'Cats spend a third of their waking hours washing themselves.']
    for i, f in enumerate(facts):
        s = p.sub()
        banner(s, 'CAT FACTS', Y, R)
        s.put(5, 2, CATFACE, Y); s.text(5, 4, 'Fact number %d' % (i + 1), C)
        s.fill(8, 14, B, 1, 30)
        s.wrap(9, 3, f, 26, W, maxr=13)
        s.text(17, 2, 'From the CATFAX cat, aged 9', M)
        s.text(21, 1, 'More cat facts in a moment...', G)

    p = P.page(141, tune='Late Late', **P.FAST(('Sayings', 177), ('Quiz', 171), ('Kids', 800), ('Index', 100)))
    words = [('GADZOOKS', 'An old cry of surprise.'), ('BAMBOOZLE', 'To trick or confuse someone.'),
             ('FLUMMOXED', 'Totally puzzled.'), ('KERFUFFLE', 'A fuss or a commotion.'),
             ('SKEDADDLE', 'To run away quickly.'), ('WHIPPERSNAPPER', 'A cheeky young person.')]
    for w, m in words:
        s = p.sub()
        banner(s, 'WORD', M, W, 'OF THE DAY', Y)
        s.dh_center(6, w, Y)
        s.center(10, 'What does it mean?', C)
        s.fill(12, 14, B, 2, 29)
        s.conceal(13, 4, m, B)
        s.text(17, 2, 'Use it today and impress', W); s.text(18, 2, 'your friends!', W)
        s.text(21, 1, 'Press X to reveal the meaning', G)

    p = P.page(210, tune='Night Owl', **P.FAST(('Weather', 200), ('Space', 860), ('Sci-Tech', 185), ('Index', 100)))
    s = p.sub()
    s.fill(1, 22, B)
    banner(s, 'SKY AT NIGHT', W, B)
    rr = random.Random(210)
    for k in range(30): s.put(rr.randint(3, 13), rr.randint(0, 31), rr.choice([0x2E, 0x2A, 0x2B]), rr.choice([W, W, Y, C]), B)
    plough = [(6, 4), (7, 8), (8, 12), (10, 15), (12, 14), (13, 19), (11, 21)]
    for r, c in plough: s.put(r, c, STAR, Y, B)
    s.text(15, 2, 'THE PLOUGH', Y, B)
    s.text(16, 2, 'Look north after dark.', W, B)
    s.text(18, 2, 'Moon: first quarter', C, B)
    s.text(19, 2, 'Sunset 15.53  Sunrise 07.59', C, B)
    s.text(21, 2, 'Wrap up warm, stargazers!', M, B)

    p = P.page(211, tune='Island Hopper', **P.FAST(('Weather', 200), ('Coast', 206), ('Travel', 250), ('Index', 100)))
    s = p.sub()
    banner(s, 'TIDES', C, B, 'HIGH WATER', K)
    s.text(4, 1, 'PORT          MORNING   EVENING', C)
    ports = ['Saltby', 'Gullhaven', 'Port Mallow', 'Crabsea', 'Westerly Bay', 'Puffin Point', 'Kelp Harbour',
             'Old Anchor', 'Sandwick', 'Ferrymouth']
    rr = random.Random(211)
    for i, n in enumerate(ports):
        h = rr.randint(0, 11); m = rr.randint(0, 59)
        s.text(6 + i, 1, n, W if i % 2 == 0 else Y)
        s.text(6 + i, 15, '%02d.%02d' % (h, m), G)
        s.text(6 + i, 25, '%02d.%02d' % (h + 12, (m + 25) % 60), G)
    s.text(19, 1, 'Never swim alone in the sea!', R)

    p = P.page(470, tune='Arcade Rush', **P.FAST(('BASIC', 450), ('Games', 500), ('Sci-Tech', 185), ('Index', 100)))
    tips = [('SAVE OFTEN', 'Always SAVE your program to tape before you RUN it. A crash can lose hours of typing!'),
            ('CLEAR THE SCREEN', 'Type CLS to wipe the screen. BORDER 0 makes the border black for a smart look.'),
            ('MAKE A BEEP', 'BEEP 1,0 plays middle C for a second. Try BEEP .1,12 for a quick high note.'),
            ('RANDOM NUMBERS', 'RND gives a number from 0 to 1. INT (RND*6)+1 rolls a dice for your game.'),
            ('USE COLOUR', 'INK 2: PAPER 6 gives red writing on yellow. BRIGHT 1 makes it glow!')]
    for t, x in tips:
        s = p.sub()
        banner(s, 'COMPUTER', B, Y, 'CLUB TIPS', C)
        s.dh(5, 1, t, G)
        s.wrap(8, 1, x, 30, W, maxr=14)
        s.fill(17, 19, B, 1, 30)
        s.text(18, 3, 'Send your tips to CATFAX!', Y, B)

    p = P.page(830, tune='Kids Club', **P.FAST(('Kids', 800), ('Jokes', 172), ('Riddles', 173), ('Index', 100)))
    jokes = [('Lettuce.', 'Lettuce in, it\'s cold out here!'), ('Cow says.', 'No, a cow says moo!'),
             ('Boo.', 'Don\'t cry, it\'s only a joke!'), ('Atch.', 'Bless you!'),
             ('Interrupting cat.', 'Meow!'), ('Olive.', 'Olive you too!')]
    for a, b in jokes:
        s = p.sub()
        banner(s, 'KNOCK KNOCK', W, R)
        s.text(5, 2, 'Knock knock!', Y); s.text(7, 4, 'Who\'s there?', C)
        s.text(9, 2, a, Y); s.text(11, 4, a.rstrip('.') + ' who?', C)
        s.fill(13, 16, M, 1, 30)
        s.conceal(14, 3, b[:27], M)
        s.text(21, 1, 'Press X for the punchline', G)

    p = P.page(840, tune='Hedgehog Hop', **P.FAST(('Kids', 800), ('Quiz', 171), ('Story', 820), ('Index', 100)))
    for a, b in [(2, 3), (4, 5), (6, 7), (8, 9), (10, 11), (12, 0)]:
        s = p.sub()
        banner(s, 'TIMES TABLES', K, Y)
        for col, n in ((1, a), (17, b)):
            if not n: continue
            s.text(5, col, '%d TIMES' % n, C)
            for i in range(1, 13):
                s.text(6 + i, col, '%2d x %2d =' % (i, n), W); s.text(6 + i, col + 11, '%3d' % (i * n), Y)
        if not b:
            s.text(7, 17, 'Learn them all', M); s.text(8, 17, 'and you will be', M); s.text(9, 17, 'a maths star!', M)
            s.put(11, 22, STAR, Y)

    p = P.page(860, tune='Space Dust', **P.FAST(('Sky', 210), ('Sci-Tech', 185), ('Comet', 186), ('Index', 100)))
    facts = [('THE MOON', 'The Moon is about 240,000 miles away. A car would take six months to drive there.'),
             ('THE SUN', 'The Sun is so big that a million Earths could fit inside it.'),
             ('MARS', 'Mars looks red because its dusty ground is full of rust.'),
             ('SATURN', 'Saturn is so light that it would float in a giant bath of water.')]
    for t, x in facts:
        s = p.sub()
        s.fill(1, 22, K)
        banner(s, 'SPACE', B, W, 'FACT FILE', Y)
        rr = random.Random(t)
        for k in range(20): s.put(rr.randint(4, 21), rr.randint(0, 31), 0x2E, W)
        s.dh(5, 2, t, Y)
        s.fill(9, 15, B, 1, 30)
        s.wrap(10, 3, x, 26, W, maxr=14)
