"""TV listings 400-412, radio 420-421"""
import random
from ttx import *

CHANNELS = [('TELE 1', B, Y, 401), ('TELE 2', R, W, 402), ('KITE TV', C, B, 403), ('NOVA 4', M, Y, 404)]
POOLS = {
 'news': [('News and Weather', 'The latest national and local news.'), ('Six O\'Clock News', 'With the regional weather.'),
          ('Newsround Up', 'Headlines in two minutes.'), ('Late News', 'Followed by the weather forecast.')],
 'kids': [('Bramble Hedge', 'Mrs Mole loses her spectacles.'), ('Rocket Rabbit', 'Rocket visits the Moon cheese mine.'),
          ('The Clockwork Crew', 'Tinker builds a robot dog.'), ('Puzzle Pals', 'Riddles, rhymes and a magic box.'),
          ('Noggin\'s Workshop', 'How to make a pinhole camera.'), ('Wildlife Explorers', 'Badgers after dark.'),
          ('Captain Cardboard', 'A pirate adventure in a box.')],
 'quiz': [('Turn the Tiles', 'Word game with a top prize of a caravan.'), ('Brain Train', 'Quickfire general knowledge.'),
          ('Spin to Win', 'The wheel that pays the bills.'), ('Know Your Neighbour', 'Couples, secrets and a toaster.'),
          ('Top of the Class', 'Schools quiz: semi-final.')],
 'drama': [('Harbour Lights', 'Molly makes a big decision about the cafe.'), ('Coronet Close', 'A burst pipe at number 12.'),
           ('Doctor Fennick', 'A village vet with a secret past.'), ('The Night Constable', 'A stolen clock baffles the station.'),
           ('Mill Street', 'Twins return to the mill after 20 years.'), ('Lighthouse Keepers', 'A storm cuts the island off.')],
 'comedy': [('Two\'s Company', 'Ted takes up the trombone.'), ('Mind the Shop', 'A delivery of 400 garden gnomes.'),
            ('The Caravan Club', 'Rain stops play at the seaside.'), ('Hello Vicar', 'The church fete goes up in smoke.'),
            ('Flatmates', 'Kevin tries to cook dinner.')],
 'docs': [('Animal Kingdom', 'The secret life of the hedgehog.'), ('The Garden Hour', 'Winter pruning made easy.'),
          ('Wheels', 'Six family hatchbacks on test.'), ('Future Lab', 'Robots that can sweep the floor.'),
          ('The Antique Attic', 'A teapot worth a fortune?'), ('Holiday Hunters', 'Bargain breaks in the sun.'),
          ('Micro Live Wire', 'Home computers for beginners.')],
 'film': [('FILM: The Last Lighthouse', '(1958) Gripping drama on a lonely rock.'), ('FILM: Mars Patrol', '(1964) Rocket rangers save the day.'),
          ('FILM: Bicycle Summer', '(1971) Family fun in the Lake District.'), ('FILM: Night Train West', '(1949) Mystery on the sleeper.'),
          ('FILM: The Robot Who Sang', '(1980) Musical comedy.')],
 'sport': [('Sportsround', 'Football, racing and rugby results.'), ('Snooker Masters', 'Live from the Grand Hall.'),
           ('Darts Live', 'Quarter finals.'), ('Racing from Ashby', 'The 2.30 and 3.05.')],
 'music': [('Pop Parade', 'This week\'s top 20, live in the studio.'), ('The Late Jazz Club', 'Smooth sounds for a Friday.'),
           ('Brass in Concert', 'Ravensby Colliery Band.')],
}
SCHED = [
 [('1300', 'news'), ('1330', 'kids'), ('1400', 'docs'), ('1500', 'quiz'), ('1530', 'drama'), ('1630', 'kids'), ('1700', 'kids')],
 [('1745', 'news'), ('1800', 'quiz'), ('1830', 'comedy'), ('1900', 'drama'), ('2000', 'film'), ('2200', 'news'), ('2230', 'music')],
]

def listing(P, num, ch, paper, ink, day, rng, links):
    p = P.page(num, tune='Prime Time', **P.FAST(*links))
    for part in SCHED:
        s = p.sub()
        s.fill(1, 3, paper)
        s.big(1, 1, ch, ink, paper)
        s.text(1, 22, day, W, paper)
        s.text(2, 22, part[0][0] + '-' + str(int(part[-1][0]) + 100)[:4], C if paper != C else B, paper)
        r = 4
        used = set()
        for t, genre in part:
            if genre in ('kids', 'docs') and rng.random() < 0.3: genre = rng.choice(['comedy', 'quiz', 'docs'])
            opts = [x for x in POOLS[genre] if x[0] not in used] or POOLS[genre]
            title, desc = rng.choice(opts); used.add(title)
            if r > 20: break
            s.text(r, 0, t, Y)
            s.text(r, 5, title[:27], W)
            r += 1
            if r <= 20 and len(desc) <= 27:
                s.text(r, 5, desc, C); r += 1
            elif r <= 19:
                r = s.wrap(r, 5, desc, 27, C, maxr=20)
        s.fill(21, 22, K)
        if rng.random() < 0.5: s.text(21, 1, '{g}' + chr(0x18) + ' Stereo  {m}S Subtitles 888', G)
        else: s.text(21, 1, 'Film choice: page 410', M)

def make(P):
    rng = random.Random(400)
    # 400 index
    p = P.page(400, tune='Prime Time', **P.FAST(('Index', 100), ('Tele 1', 401), ('Films', 410), ('Radio', 420)))
    s = p.sub()
    s.fill(1, 4, R)
    s.big(1, 1, 'TV', Y, R, scale=2)
    s.big(1, 10, 'GUIDE', W, R)
    s.text(3, 10, 'FRIDAY 4 DECEMBER', Y, R)
    r = 6
    for i, (ch, paper, ink, n) in enumerate(CHANNELS):
        s.fill(r, r, paper)
        s.text(r, 1, ch, ink, paper)
        s.text(r, 12, 'Today', W if paper != C else B, paper); s.text(r, 18, str(n), Y if paper != Y else B, paper)
        s.text(r, 22, 'Sat', W if paper != C else B, paper); s.text(r, 26, str(n + 4), Y if paper != Y else B, paper)
        r += 2
    s.text(15, 1, 'Film choice', C); s.text(15, 13, '.' * 14, B); s.text(15, 28, '410', Y)
    s.text(16, 1, 'Soap news', C); s.text(16, 11, '.' * 16, B); s.text(16, 28, '411', Y)
    s.text(17, 1, 'TV top ten', C); s.text(17, 12, '.' * 15, B); s.text(17, 28, '412', Y)
    s.text(18, 1, 'Radio', C); s.text(18, 7, '.' * 20, B); s.text(18, 28, '420', Y)
    s.text(19, 1, 'Subtitles', C); s.text(19, 11, '.' * 16, B); s.text(19, 28, '888', Y)
    s.fill(21, 22, B); s.center(21, 'WIN A COLOUR TELLY! SEE P170', Y, B); s.center(22, 'Answer the CATFAX quiz', W, B)
    for i, (ch, paper, ink, n) in enumerate(CHANNELS):
        nxt = CHANNELS[(i + 1) % 4][3]
        listing(P, n, ch, paper, ink, 'TODAY', rng, [('TV', 400), ('Next', nxt), ('Sat', n + 4), ('Index', 100)])
        listing(P, n + 4, ch, paper, ink, 'SATURDAY', rng, [('TV', 400), ('Today', n), ('Films', 410), ('Index', 100)])

    # 410 films
    p = P.page(410, tune='Night Owl', **P.FAST(('TV', 400), ('Tele 1', 401), ('Soaps', 411), ('Index', 100)))
    films = [('The Last Lighthouse', 'TELE 1 8pm', 4, 'A keeper and his daughter face a winter storm on a lonely rock. Moody and beautiful.'),
             ('Mars Patrol', 'KITE TV 3pm', 3, 'Rocket rangers, cardboard aliens and a robot called Bolt. Gloriously silly fun.'),
             ('Bicycle Summer', 'NOVA 4 7pm', 4, 'Three children cycle around the lakes in search of a lost treasure map.'),
             ('Night Train West', 'TELE 2 11pm', 5, 'A diamond goes missing on the sleeper. Who is the man in the grey hat?')]
    for i in range(0, 4, 2):
        s = p.sub()
        s.titlebar('FILMS', M, Y); s.text(1, 18, 'CHOICE', W, M); s.text(2, 18, 'THIS WEEK', W, M)
        r = 4
        for t, when, stars, blurb in films[i:i + 2]:
            s.dh(r, 1, t, Y); r += 2
            s.text(r, 1, when, C); s.text(r, 20, '*' * stars, Y); r += 1
            r = s.wrap(r, 1, blurb, 30, W) + 1

    # 411 soap news
    p = P.page(411, tune='Hearts Desire', **P.FAST(('TV', 400), ('Films', 410), ('Top 10', 412), ('Index', 100)))
    soaps = [('HARBOUR LIGHTS', 'Molly finally tells Jack about the letter from Canada. Will the cafe close for good?'),
             ('CORONET CLOSE', 'Bert and Maureen\'s silver wedding party ends in a flood. Next door are not amused.'),
             ('MILL STREET', 'The twins discover who really owns the mill, and it is not who you think.')]
    s = p.sub()
    s.titlebar('SOAPS', M, W); s.text(2, 18, 'COMING UP', Y, M)
    r = 4
    for t, txt in soaps:
        s.text(r, 1, t, Y); r += 1
        r = s.wrap(r, 1, txt, 30, W) + 1
    s.text(21, 1, 'All times on page 400', C)

    # 412 TV top ten
    p = P.page(412, **P.FAST(('TV', 400), ('Films', 410), ('Soaps', 411), ('Index', 100)))
    s = p.sub()
    s.titlebar('TOP TEN', B, Y); s.text(2, 22, 'VIEWERS', W, B)
    shows = ['Harbour Lights', 'Coronet Close', 'Turn the Tiles', 'Doctor Fennick', 'Two\'s Company', 'Spin to Win',
             'Mill Street', 'The Night Constable', 'Mind the Shop', 'Animal Kingdom']
    for i, sh in enumerate(shows):
        mil = 18.4 - i * 1.3 - rng.random() * 0.4
        s.text(4 + i * 1 + i // 5, 1, '%2d' % (i + 1), Y); s.text(4 + i + i // 5, 5, sh, W); s.text(4 + i + i // 5, 25, '%4.1fm' % mil, C)
    s.text(21, 1, 'Millions of viewers last week', G)

    # 420 radio
    p = P.page(420, tune='Late Late', **P.FAST(('TV', 400), ('Radio 2', 421), ('Jukebox', 610), ('Index', 100)))
    stations = [('RADIO CAT FM', [('0600', 'Breakfast with Big Dave'), ('0900', 'The Morning Mixtape'), ('1200', 'Lunchtime Requests'),
                                  ('1600', 'Drivetime with Sue'), ('1900', 'Top 40 Countdown'), ('2200', 'Late Night Love Songs')]),
                ('MEOW 909', [('0700', 'Farming Today'), ('0900', 'Morning Story'), ('1300', 'The Afternoon Play'),
                              ('1700', 'PM Programme'), ('2000', 'Concert from Ravensby'), ('2300', 'Shipping Forecast')])]
    for name, progs in stations:
        if name == 'MEOW 909':
            p = P.page(421, tune='Late Late', **P.FAST(('TV', 400), ('Radio', 420), ('Jukebox', 610), ('Index', 100)))
        s = p.sub()
        s.titlebar('RADIO', G, K); s.text(1, 18, name, B, G); s.text(2, 18, 'TODAY', W, G)
        for i, (t, pr) in enumerate(progs):
            s.text(4 + i * 3, 1, t, Y); s.text(4 + i * 3, 6, pr, W)
            s.put(4 + i * 3 + 1, 6, NOTE, M)
        s.text(21, 1, 'Listen in stereo on FM', C)

    # 888 subtitles
    p = P.page(888, **P.FAST(('Index', 100), ('TV', 400), ('', 0), ('', 0)))
    s = p.sub()
    s.fill(19, 21, K)
    s.fill(19, 20, K, 4, 27)
    s.text(19, 4, 'SUBTITLES ARE SHOWN HERE', W, K)
    s.text(20, 4, 'WHEN THE PROGRAMME HAS THEM', Y, K)
