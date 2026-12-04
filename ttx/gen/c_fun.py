"""Quiz 170-174, history 175, recipes 176, pets 178, horoscopes 180, sci-tech 185-186, in vision 190, A-Z 199"""
import random
from ttx import *

def banner(s, t, paper, ink, sub=None, subink=W):
    s.titlebar(t, paper, ink, sub, subink)

QUIZ = [
 [('How many legs has a spider?', 'Eight'), ('What colour is a ruby?', 'Red'), ('Which planet is the Red Planet?', 'Mars'),
  ('How many sides has a hexagon?', 'Six')],
 [('What is frozen water called?', 'Ice'), ('Which bird lays the biggest egg?', 'Ostrich'), ('What do bees make?', 'Honey'),
  ('How many days in a leap year?', '366')],
 [('What is the capital of France?', 'Paris'), ('Which is the largest ocean?', 'Pacific'), ('What gas do plants breathe in?', 'Carbon dioxide'),
  ('How many minutes in a day?', '1,440')],
 [('Who wrote Romeo and Juliet?', 'Shakespeare'), ('What is 12 times 12?', '144'), ('Which metal is liquid at room temp?', 'Mercury'),
  ('What is a baby kangaroo called?', 'A joey')],
]
JOKES = [
 ('What do you call a cat that loves bowling?', 'An alley cat!'), ('Why did the computer go to the doctor?', 'It had a virus!'),
 ('What do you get if you cross a sheep with a kangaroo?', 'A woolly jumper!'), ('Why was the maths book sad?', 'It had too many problems.'),
 ('What is orange and sounds like a parrot?', 'A carrot!'), ('Why did the cow cross the road?', 'To get to the udder side.'),
 ('What do you call a fish with no eyes?', 'A fsh!'), ('How do you make a sausage roll?', 'Push it down a hill!'),
 ('What is a cat\'s favourite colour?', 'Purrple!'), ('Why can\'t a bicycle stand up?', 'It is two tyred.'),
 ('What do snowmen eat for lunch?', 'Iceberg-ers!'), ('What did the teletext say to the telly?', 'I have got your number!'),
]
RIDDLES = [
 ('The more you take, the more you leave behind. What am I?', 'Footsteps'),
 ('What has hands but cannot clap?', 'A clock'),
 ('What has a neck but no head?', 'A bottle'),
 ('What gets wetter the more it dries?', 'A towel'),
 ('I have keys but no locks, space but no room. What am I?', 'A keyboard'),
 ('What can you catch but not throw?', 'A cold'),
]
SIGNS = [('ARIES', 'Mar 21-Apr 19'), ('TAURUS', 'Apr 20-May 20'), ('GEMINI', 'May 21-Jun 20'), ('CANCER', 'Jun 21-Jul 22'),
         ('LEO', 'Jul 23-Aug 22'), ('VIRGO', 'Aug 23-Sep 22'), ('LIBRA', 'Sep 23-Oct 22'), ('SCORPIO', 'Oct 23-Nov 21'),
         ('SAGITTARIUS', 'Nov 22-Dec 21'), ('CAPRICORN', 'Dec 22-Jan 19'), ('AQUARIUS', 'Jan 20-Feb 18'), ('PISCES', 'Feb 19-Mar 20')]
FORTUNE_A = ['A surprise phone call', 'An old friend', 'A letter in a brown envelope', 'A plate of biscuits', 'A stranger in a woolly hat',
             'Your favourite song on the radio', 'A lost sock', 'A neighbour with a ladder', 'A cat on the windowsill', 'A free cup of tea',
             'A Saturday bus', 'A spare five pound note']
FORTUNE_B = ['brings good news on Tuesday.', 'will make you smile.', 'leads to an exciting plan.', 'is not what it seems.',
             'could change your weekend.', 'means a lucky week ahead.', 'reminds you of the past.', 'is worth waiting for.']
FORTUNE_C = ['Money: careful at the shops.', 'Love: say what you feel.', 'Work: your ideas shine.', 'Health: get some fresh air.',
             'Home: time for a tidy up.', 'Luck: try something new.']

def make(P):
    rng = random.Random(170)
    p = P.page(170, tune='Lucky Dip', **P.FAST(('Index', 100), ('Quiz', 171), ('Jokes', 172), ('Games', 500)))
    s = p.sub()
    s.fill(1, 5, M)
    s.big(1, 1, 'QUIZ', Y, M, scale=2)
    s.big(1, 17, 'JOKES', W, M)
    s.big(3, 17, '& FUN', C, M)
    items = [('Brain buster quiz', 171), ('Joke box', 172), ('Riddles', 173), ('December in history', 175), ('Recipes', 176),
             ('Pets corner', 178), ('Horoscopes', 180), ('Games arcade', 500)]
    for i, (t, n) in enumerate(items):
        r = 7 + i * 1
        s.text(r, 2, t, W if i % 2 == 0 else C); s.text(r, 2 + len(t), '.' * (25 - len(t)), M); s.text(r, 28, str(n), Y)
    s.fill(16, 19, B)
    s.center(16, 'HIDDEN ANSWERS!', Y, B)
    s.center(17, 'Press X to reveal the answers', W, B)
    s.center(18, 'on quiz and joke pages.', W, B)
    s.text(21, 1, 'WIN A COLOUR TELLY: get all 16', G); s.text(22, 1, 'quiz answers right!', G)

    p = P.page(171, tune='Lucky Dip', **P.FAST(('Fun', 170), ('Jokes', 172), ('Riddles', 173), ('Index', 100)))
    for k, qs in enumerate(QUIZ):
        s = p.sub()
        banner(s, 'QUIZ', B, Y, 'ROUND %d' % (k + 1))
        r = 4
        for i, (q, a) in enumerate(qs):
            s.text(r, 1, '%d.' % (k * 4 + i + 1), Y)
            r = s.wrap(r, 4, q, 27, W)
            s.text(r, 4, 'Answer:', C); s.conceal(r, 12, a, K)
            r += 2
        s.fill(21, 21, R); s.center(21, 'Press X to reveal the answers', Y, R)

    p = P.page(172, tune='Kids Club', **P.FAST(('Fun', 170), ('Quiz', 171), ('Riddles', 173), ('Index', 100)))
    for k in range(0, len(JOKES), 3):
        s = p.sub()
        banner(s, 'JOKE BOX', Y, R)
        r = 4
        for q, a in JOKES[k:k + 3]:
            r = s.wrap(r, 1, q, 30, C)
            s.put(r, 1, RIGHT, M); s.conceal(r, 3, a, K)
            r += 2
        s.fill(21, 21, M); s.center(21, 'X reveals the punchlines', W, M)

    p = P.page(173, tune='Kids Club', **P.FAST(('Fun', 170), ('Quiz', 171), ('Jokes', 172), ('Index', 100)))
    for k in range(0, len(RIDDLES), 3):
        s = p.sub()
        banner(s, 'RIDDLES', G, K)
        r = 4
        for q, a in RIDDLES[k:k + 3]:
            r = s.wrap(r, 1, q, 30, W)
            s.text(r, 1, '?', Y); s.conceal(r, 3, a, K)
            r += 2
        s.fill(21, 21, G); s.center(21, 'Stuck? Press X', K, G)

    # 175 December in history
    p = P.page(175, tune='Test Card', **P.FAST(('Fun', 170), ('Sci-Tech', 185), ('News', 101), ('Index', 100)))
    facts = [('4 Dec 1872', 'The ship Mary Celeste was found drifting in the Atlantic with nobody on board.'),
             ('4 Dec 1791', 'The Observer, the world\'s oldest Sunday newspaper, was first published.'),
             ('10 Dec 1901', 'The first Nobel Prizes were awarded in Stockholm.'),
             ('14 Dec 1911', 'Roald Amundsen\'s team became the first to reach the South Pole.'),
             ('16 Dec 1773', 'The Boston Tea Party: tea was tipped into the harbour.'),
             ('17 Dec 1903', 'The Wright brothers made the first powered aeroplane flight.'),
             ('21 Dec 1968', 'Apollo 8 launched, the first crewed mission to orbit the Moon.'),
             ('25 Dec 1066', 'William the Conqueror was crowned king in Westminster Abbey.')]
    for k in range(0, 8, 3):
        s = p.sub()
        banner(s, 'HISTORY', W, B, 'IN DECEMBER', Y)
        s.titlebar('HISTORY', W, B); s.text(2, 21, 'DECEMBER', R, W)
        r = 4
        for d, f in facts[k:k + 3]:
            s.text(r, 1, d, Y); r += 1
            r = s.wrap(r, 2, f, 29, W) + 1

    # 176 recipes
    p = P.page(176, tune='Kids Club', **P.FAST(('Fun', 170), ('Pets', 178), ('Garden', 208), ('Index', 100)))
    recipes = [('TOAD IN THE HOLE', ['8 sausages', '4oz plain flour', '2 eggs', 'Half pint milk'],
                'Brown the sausages in a hot tin. Whisk flour, eggs and milk, pour over and bake at 220C for 30 mins.'),
               ('CHOCOLATE KRISPIE CAKES', ['4oz cooking chocolate', '2oz rice crispies', 'Paper cases'],
                'Melt the chocolate, stir in the crispies, spoon into cases and chill for an hour. Lick the bowl.')]
    for t, ing, method in recipes:
        s = p.sub()
        banner(s, 'RECIPES', Y, M)
        s.text(4, 1, t, Y)
        r = 6
        for x in ing: s.put(r, 2, STAR, M); s.text(r, 4, x, W); r += 1
        r = s.wrap(r + 1, 1, method, 30, C)

    # 178 pets
    p = P.page(178, tune='Kids Club', **P.FAST(('Fun', 170), ('Kids', 800), ('Ads', 700), ('Index', 100)))
    pets = [('CATS', 'A cat sleeps for up to 16 hours a day. In winter, find it a warm spot away from draughts.'),
            ('DOGS', 'Wipe muddy paws after walks and check for grit from the gritted roads.'),
            ('RABBITS', 'Move hutches into the shed on frosty nights.'),
            ('GOLDFISH', 'Keep the tank away from radiators.')]
    s = p.sub()
    banner(s, 'PETS', C, B, 'WINTER CARE')
    r = 4
    for n, t in pets:
        s.put(r, 1, CATFACE if n == 'CATS' else HEART, Y); s.text(r, 3, n, Y); r += 1
        r = s.wrap(r, 1, t, 30, W) + 1

    # 180 horoscopes - 12 subpages
    p = P.page(180, tune='Hearts Desire', **P.FAST(('Fun', 170), ('Hearts', 702), ('Quiz', 171), ('Index', 100)))
    for i, (sg, dates) in enumerate(SIGNS):
        s = p.sub()
        s.fill(1, 3, B)
        s.big(1, 1, 'STARS', Y, B)
        s.text(3, 1, 'Your week ahead with Madame Mog', C, B)
        for k in range(12):
            s.put(1 + (k % 2), 20 + (k * 5) % 11, STAR, rng.choice([W, Y, C]), B)
        s.dh(5, 1, sg, Y)
        s.text(7, 31 - len(dates), dates, M)
        txt = rng.choice(FORTUNE_A) + ' ' + rng.choice(FORTUNE_B)
        r = s.wrap(8, 1, txt, 30, W) + 1
        r = s.wrap(r, 1, 'Lucky number %d. Lucky colour %s.' % (rng.randint(1, 49), rng.choice(['red', 'blue', 'green', 'yellow', 'purple'])), 30, C) + 1
        for c in rng.sample(FORTUNE_C, 3):
            s.text(r, 1, c, G); r += 1
        s.text(21, 1, 'Signs change every 8 seconds', B)

    # 185 sci-tech
    p = P.page(185, tune='Space Dust', **P.FAST(('Index', 100), ('Comet', 186), ('Computers', 187), ('History', 175)))
    s = p.sub()
    s.fill(1, 22, K)
    s.titlebar('SCI-TECH', B, C)
    starfield = random.Random(5)
    for k in range(25): s.put(starfield.randint(3, 20), starfield.randint(0, 31), 0x2E if k % 3 else 0x2A, starfield.choice([W, Y, C]))
    s.image(5, 3, ["...WWWW...", ".WWWWWWWW.", "WWW.WWWWWW", "WWWWWW.WWW", "WWWWWWWWWW", ".WWW.WWWW.", "...WWWW..."], {'W': W})
    s.image(4, 20, ["........Y", ".......YY", "....YYYY.", "..CCYYY..", ".CCCCY...", "CCCC.....", ".CC......"], {'Y': Y, 'C': C})
    items = [('Comet this week', 186), ('Home computer guide', 187), ('Space news', 188)]
    for i, (t, n) in enumerate(items):
        s.text(13 + i * 2, 2, t, W); s.text(13 + i * 2, 2 + len(t), '.' * (25 - len(t)), B); s.text(13 + i * 2, 28, str(n), Y)
    sci = [(186, 'COMET', 'Look east before dawn with binoculars. The comet shows a faint tail pointing away from the Sun. It last came by 142 years ago.'),
           (187, 'COMPUTERS', 'A 128K computer has room for a whole teletext service, fourteen games and two dozen tunes. Load from tape, then press play and wait.'),
           (188, 'SPACE', 'Two cosmonauts have now spent more than 200 days aboard their space station, a new record. They grow peas in a tiny greenhouse.')]
    for n, t, txt in sci:
        p = P.page(n, tune='Space Dust', **P.FAST(('Sci-Tech', 185), ('Comet', 186), ('Computers', 187), ('Index', 100)))
        s = p.sub()
        s.titlebar(t, B, C)
        r = s.wrap(5, 1, txt, 30, W)
        if n == 187:
            s.image(14, 6, ["KKKKKKKKKKKKKKKKKKKK", "KWKWKWKWKWKWKWKWKWKK", "KKKKKKKKKKKKKKKKKKKK", "KWKWKWKWKWKWKWKWKWKK",
                            "KKKKKKKKKKKKKKKKKKKK", "KKKKRRYYGGCCKKKKKKKK"], {'K': B, 'W': W, 'R': R, 'Y': Y, 'G': G, 'C': C})
        else:
            for k in range(20): s.put(starfield.randint(12, 21), starfield.randint(0, 31), 0x2E, starfield.choice([W, Y]))

    # 190 in vision (carousel)
    p = P.page(190, tune='Night Owl', flags=1, **P.FAST(('Index', 100), ('', 0), ('', 0), ('', 0)))
    s = p.sub()
    s.fill(1, 22, B)
    s.fill(2, 5, Y, 2, 29)
    s.dh(3, 11, 'IN VISION', B, Y)
    s.dh(8, 3, 'Pages from CATFAX', Y, B)
    s.text(11, 3, 'Sit back and enjoy a', W, B)
    s.text(12, 3, 'selection of pages with', W, B)
    s.text(13, 3, 'music, changing every few', W, B)
    s.text(14, 3, 'seconds.', W, B)
    s.text(17, 3, 'Type any page number to', C, B)
    s.text(18, 3, 'stop the carousel.', C, B)
    s.put(20, 3, NOTE, Y, B); s.put(20, 5, NOTE, Y, B); s.text(20, 7, 'Music: Night Owl', Y, B)
    P.CAROUSEL.extend([101, 201, 202, 309, 130, 401, 122, 204, 180, 300, 175, 410, 207, 134, 702, 898, 100])

    # 199 A-Z index
    p = P.page(199, **P.FAST(('Index', 100), ('News', 101), ('TV', 400), ('Games', 500)))
    entries = sorted([('About CATFAX', 600), ('Airports', 253), ('Arcade games', 500), ('Bat & Brick', 502), ('Block Drop', 510),
                      ('Chopper Cave', 512), ('City news', 125), ('Coast forecast', 206), ('Colour Code', 507), ('Comet', 186),
                      ('Cricket', 133), ('Cruises', 308), ('Exchange rates', 122), ('Ferries', 254), ('Films', 410),
                      ('Finance', 120), ('Fish Supper', 514), ('Football', 131), ('Gardening', 208), ('Gold', 123),
                      ('Golf', 138), ('Higher or Lower', 506), ('History', 175), ('Holidays', 300), ('Horoscopes', 180),
                      ('How to use', 601), ('In Vision', 190), ('Jokes', 172), ('Jukebox', 610), ('Kids Club', 800),
                      ('Late deals', 309), ('League table', 131 + 1), ('Lonely hearts', 702), ('Minefield', 508),
                      ('Mortgages', 124), ('Motor racing', 139), ('News', 101), ('Newsflash', 150), ('Noughts & X', 509),
                      ('Pen pals', 703), ('Pets', 178), ('Pixel Raiders', 503), ('Quiz', 171), ('Racing', 134),
                      ('Radio', 420), ('Rail', 252), ('Rally Racer', 513), ('Reaction Test', 511), ('Recipes', 176),
                      ('Riddles', 173), ('Roads', 251), ('Rugby', 137), ('Sci-Tech', 185), ('Shares', 121), ('Ski report', 207),
                      ('Slalom', 505), ('Small ads', 700), ('Snooker', 135), ('Sport', 130), ('Subtitles', 888),
                      ('Tennis', 136), ('Test card', 898), ('Toad Road', 504), ('Travel', 250), ('TV guide', 400),
                      ('Weather', 200), ('Wormfax', 501), ('World weather', 204), ('Cat facts', 140), ('Word of the day', 141), ('Sky at night', 210), ('Tides', 211), ('Computer club', 470), ('Knock knock', 830), ('Times tables', 840), ('Space facts', 860), ('Sayings', 177), ('Christmas', 179), ('Story', 820), ('Bingo', 777), ('Gallery', 650), ('BASIC lessons', 450), ('Showbiz', 160)])
    per = 17
    for k in range(0, len(entries), per * 1):
        s = p.sub()
        s.titlebar('A-Z INDEX', C, B)
        for i, (t, n) in enumerate(entries[k:k + per]):
            r = 4 + i
            s.text(r, 2, t, W if i % 2 == 0 else C); s.text(r, 2 + len(t), '.' * (25 - len(t)), B); s.text(r, 28, str(n), Y)
