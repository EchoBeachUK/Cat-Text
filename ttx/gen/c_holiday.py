"""Holidays 300-309"""
import random
from ttx import *
from c_weather import PALM, ICONPAL

SUNBIG = ["....Y....Y....", ".....Y..Y.....", "..Y..YYYY..Y..", "....YYYYYY....", "...YYYYYYYY...", "YY.YYYYYYYY.YY",
          "...YYYYYYYY...", "....YYYYYY....", "..Y..YYYY..Y..", ".....Y..Y.....", "....Y....Y...."]
BIGPALM = ["......GGGG..GGG...", "....GGGGGGGGGGGGG.", "..GGG..GGGGG...GGG", ".GG...G.RG.GG....G", "G....G..R...GG....",
           "........R.....G...", "........RR........", ".........R........", ".........R........", ".........RR.......",
           "..........R.......", "..........R.......", "..........RR......", "...........R......", "YYYYYYYYYYYRYYYYYY"]

def make(P):
    p = P.page(300, tune='Island Hopper', **P.FAST(('Index', 100), ('Offers', 301), ('Late', 309), ('Weather', 204)))
    s = p.sub()
    s.fill(1, 22, B)
    s.fill(1, 2, Y)
    s.big(1, 1, 'HOLIDAYS', B, Y)
    s.image(1, 25, SUNBIG[2:8], {'Y': R})
    s.text(4, 1, 'Holidays full index...', C, B); s.text(4, 23, '301-309', Y, B)
    s.fill(6, 13, B, 13, 31)
    s.text(6, 14, 'WINTER SUN \'88', Y, B)
    dests = [('SPAIN', 'Costa Calida', 302), ('GREECE', 'Island hops', 303), ('CANARIES', 'Tenerife', 304),
             ('FLORIDA', 'Theme parks', 305), ('ALPS', 'Ski chalets', 307)]
    for i, (c, t, n) in enumerate(dests):
        s.text(7 + i, 14, c, W, B); s.text(7 + i, 14 + len(c), '.' * (14 - len(c)), C, B); s.text(7 + i, 28, str(n), Y, B)
    s.image(5, 0, BIGPALM, {'G': G, 'R': R, 'Y': Y})
    s.fill(14, 15, B)
    s.fill(16, 19, Y)
    s.image(16, 2, ["......W.........", ".....WWW........", "....WWWWW.......", "RRRRRRRRRRRRRRR.", ".RRRRRRRRRRRRR..", "CCCCCCCCCCCCCCCCC"], {'W': W, 'R': R, 'C': C})
    s.text(18, 14, 'Cruises.....308', B, Y)
    s.text(17, 14, 'Late deals...309', R, Y)
    s.fill(20, 22, B)
    s.text(20, 1, 'All prices per person in pounds', C, B)
    s.text(21, 1, 'Prices from {y}CATFAX TRAVEL{c} 0800', C, B)

    # 301 offers grid (flight deals)
    rng = random.Random(301)
    p = P.page(301, tune='Island Hopper', **P.FAST(('Holiday', 300), ('Spain', 302), ('Late', 309), ('Index', 100)))
    places = ['Faro', 'Alicante', 'Malaga', 'Canaries', 'Mahon', 'Palma', 'Greece', 'Italy', 'Malta', 'Barcelona', 'Cyprus',
              'Turkey', 'Florida', 'Tunisia', 'Madeira', 'Crete']
    for k in range(2):
        s = p.sub()
        s.fill(1, 22, C)
        s.titlebar('FLY AWAY', B, Y); s.text(2, 20, 'FLIGHTS', W, B)
        s.image(3, 0, BIGPALM, {'G': K, 'R': K, 'Y': B})
        s.fill(3, 20, W, 14, 31, ink=K)
        s.text(3, 15, 'from', B, W)
        for i, pl in enumerate(places[k * 8:k * 8 + 8]):
            r = 5 + i * 2
            s.text(r, 15, pl.upper(), K, W); s.text(r, 26, '£%3d' % rng.randint(49, 199), R, W)
        s.fill(21, 22, R)
        s.center(21, 'BOOK NOW: 0800 123 456', Y, R)
        s.center(22, 'Seats limited. Taxes extra.', W, R)

    # 302-307 destinations
    dests = [
        (302, 'SPAIN', 'Costa Calida', Y, R, [('Sea View Hotel', 7, 189), ('Playa Dorada', 14, 299), ('Villa Naranja', 7, 249)],
         'Golden beaches, tapas bars and 300 days of sunshine a year. Perfect for families.'),
        (303, 'GREECE', 'Island hopping', W, B, [('Kalimera Studios', 7, 219), ('Blue Door Taverna', 14, 329), ('Olive Grove Inn', 10, 279)],
         'White villages, blue domes and the warmest sea in Europe. Hop between three islands by ferry.'),
        (304, 'CANARIES', 'Tenerife', Y, B, [('Volcano View', 7, 259), ('Puerto Palms', 14, 389), ('Teide Lodge', 7, 239)],
         'Winter sun only four hours away. Black sand beaches and a volcano to climb.'),
        (305, 'FLORIDA', 'Theme parks', C, M, [('Orange Grove Motel', 14, 449), ('Space Coast Inn', 14, 499), ('Gator Lakes', 21, 599)],
         'Rollercoasters, rockets and real alligators. Fly-drive packages with a free hire car.'),
        (306, 'ITALY', 'Lakes & Rome', G, R, [('Lago Blu', 7, 299), ('Hotel Fontana', 7, 349), ('Villa Limone', 10, 399)],
         'Ice cream, lakes, mountains and ancient ruins. Free guided tour of Rome included.'),
        (307, 'ALPS', 'Ski chalets', W, B, [('Chalet Edelweiss', 7, 279), ('Hotel Schneeberg', 7, 319), ('Lodge des Pins', 14, 489)],
         'Snow guaranteed or your money back. Ski school and lift pass included. Report on 207.'),
    ]
    for i, (num, country, sub, ink, paper, hotels, blurb) in enumerate(dests):
        nxt = dests[(i + 1) % len(dests)][0]
        p = P.page(num, tune='Island Hopper' if num != 307 else 'Snowline', **P.FAST(('Holiday', 300), ('Next', nxt), ('Flights', 301), ('Index', 100)))
        s = p.sub()
        s.fill(1, 3, paper)
        s.big(1, 1, country, ink, paper)
        s.text(3, 1, sub, W if paper != W else B, paper)
        s.image(1, 25, SUNBIG[2:9] if num != 307 else ["......W......", ".....WWW.....", "....WWWWW....", "...WWWWWWW...", "..WWWWWWWWW..", ".WWWWWWWWWWW.", "WWWWWWWWWWWWW"], ICONPAL)
        r = s.wrap(5, 1, blurb, 30, C) + 1
        s.text(r, 1, 'Hotel', Y); s.text(r, 19, 'Nts', Y); s.text(r, 25, 'From', Y); r += 2
        for h, n, pr in hotels:
            s.text(r, 1, h, W); s.text(r, 19, '%3d' % n, W); s.text(r, 25, '£%d' % pr, G); r += 2
        s.fill(21, 22, paper)
        s.center(21, 'Departs from 8 local airports', ink, paper)
        s.center(22, 'Ring 0800 123 456', W if paper != W else B, paper)

    # 308 cruises
    p = P.page(308, tune='Island Hopper', **P.FAST(('Holiday', 300), ('Late', 309), ('Ferries', 254), ('Index', 100)))
    s = p.sub()
    s.fill(1, 22, B)
    s.titlebar('CRUISES', W, B)
    ship = ["..........W..........", ".........WWW.........", "......YYYYYYYYY......", "....WWWWWWWWWWWWW....",
            ".RRRRRRRRRRRRRRRRRRRR", "..RRRRRRRRRRRRRRRRRR.", "CCCCCCCCCCCCCCCCCCCCCC", "C.C.C.C.C.C.C.C.C.C.C."]
    s.image(4, 5, ship, {'W': W, 'Y': Y, 'R': R, 'C': C})
    trips = [('Med Explorer', '14 nts', '£699'), ('Norway Fjords', '10 nts', '£549'), ('Caribbean Gems', '14 nts', '£999'),
             ('Canary Isles', '7 nts', '£399')]
    for i, (n, d, pr) in enumerate(trips):
        r = 9 + i * 2
        s.text(r, 1, n, Y, B); s.text(r, 18, d, W, B); s.text(r, 26, pr, G, B)
    s.text(18, 1, 'All meals and entertainment', C, B); s.text(19, 1, 'included. Captain\'s cocktail', C, B); s.text(20, 1, 'party every Saturday.', C, B)

    # 309 late deals (3 subpages)
    p = P.page(309, tune='Island Hopper', **P.FAST(('Holiday', 300), ('Flights', 301), ('Weather', 204), ('Index', 100)))
    rng = random.Random(309)
    resorts = ['Benidorm', 'Salou', 'Kos', 'Rhodes', 'Ibiza', 'Majorca', 'Algarve', 'Malta', 'Lanzarote', 'Corfu', 'Crete',
               'Menorca', 'Cyprus', 'Tunisia', 'Madeira', 'Sorrento', 'Gran Canaria', 'Zante']
    for k in range(3):
        s = p.sub()
        s.titlebar('LATE DEALS', R, Y)
        s.text(3, 1, 'Date  Resort       Nts  Price', C)
        for i in range(6):
            r = 5 + i * 3
            res = resorts[(k * 6 + i) % len(resorts)]
            s.text(r, 1, '%02d Dec' % (5 + rng.randint(0, 20)), W); s.text(r, 8, res, Y); s.text(r, 22, '%2d' % rng.choice([7, 7, 14]), W)
            s.text(r, 26, '£%d' % rng.randint(99, 299), G)
            s.text(r + 1, 8, rng.choice(['Self catering', 'Half board', 'All inclusive', 'B & B', 'Room only']), M)
        s.text(22, 1, '{F}{r}HURRY!{F}{w} Prices go up at midnight', W)
