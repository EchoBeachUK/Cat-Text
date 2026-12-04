"""Weather 200-208, travel 250-256"""
import random
from ttx import *

SUN = ["...#..#..", "#..###...#"[:9], ".#######.", "..#####..", "#.#####.#", "..#####..", ".#######.", "#...#...#", "...#....."]
SUN = ["..Y...Y..", "...YYY...", ".YYYYYYY.", "YYYYYYYYY", ".YYYYYYY.", "...YYY...", "..Y...Y.."]
CLOUD = ["...WWW....", ".WWWWWWW..", "WWWWWWWWWW", "WWWWWWWWWW", ".WWWWWWWW."]
RAIN = ["...WWW....", ".WWWWWWW..", "WWWWWWWWWW", ".WWWWWWWW.", "..........", ".C..C..C..", "C..C..C...", ".........."]
SNOW = ["...WWW....", ".WWWWWWW..", "WWWWWWWWWW", ".WWWWWWWW.", "..........", "W..W..W...", "..W..W..W.", ".........."]
SUNCLOUD = ["..Y.Y.....", "..YYY.....", ".YYYYWWW..", "YYYWWWWWWW", "..WWWWWWWW", "...WWWWWW."]
STORM = ["...WWW....", ".WWWWWWW..", "WWWWWWWWWW", ".WWWWWWWW.", "....YY....", "...YY.....", "....YY....", "...Y......"]
ICONPAL = {'Y': Y, 'W': W, 'C': C, 'B': B, 'R': R}
ICONS = {'sun': SUN, 'cloud': CLOUD, 'rain': RAIN, 'snow': SNOW, 'sunny int': SUNCLOUD, 'storm': STORM}

CAR = ["....RRRRR.....", "...RCCRCCR....", ".RRRRRRRRRRRR.", "RRRRRRRRRRRRRR", ".WW.......WW..", ".WW.......WW.."]
PALM = ["..GG.GGG..", ".GGGGGGGGG", "GG.GRG.GG.", "G...R...GG", "....R.....", "....RR....", ".....R....", ".....R....", ".....RR...", "YYYYYYYYYY"]

def wx_banner(s, title, paper=B, ink=Y, sub=None):
    s.fill(1, 2, paper)
    s.big(1, 1, title, ink, paper)
    if sub: s.text(2, 31 - len(sub), sub, W, paper)

def map_screen(s, temps, colours, labels, title, sep=True):
    """UK map at cols 12..28 rows 3..21 coloured in 3 bands"""
    m = uk_map(34, 57)
    art = []
    for y, line in enumerate(m):
        band = 0 if y < 22 else (1 if y < 40 else 2)
        art.append(''.join('0123'[band] if ch == '#' else '.' for ch in line))
    s.image(3, 12, art, {'0': colours[0], '1': colours[1], '2': colours[2]}, sep=sep)
    for (r, c, t) in temps:
        s.text(r, c, '%2d' % t, K, W)
    for (r, c, txt, col) in labels:
        s.text(r, c, txt, col)
    s.fill(1, 1, B)
    s.text(1, 0, title[:32], Y, B)

def make(P):
    # 200 index
    p = P.page(200, tune='Weatherfront', **P.FAST(('Index', 100), ('Map', 201), ('Travel', 250), ('Holiday', 300)))
    s = p.sub()
    s.fill(1, 6, R)
    s.big(1, 1, 'WEATHER', Y, R, scale=1)
    s.big(1, 18, 'TRAVEL', W, R)
    s.big(4, 1, '+ HOLIDAY GUIDE', Y, R)
    items = [('Weather map today', 201), ('Five day outlook', 202), ('Towns & temperatures', 203), ('World weather', 204),
             ('Pollen, UV & sunrise', 205), ('Coast & sea forecast', 206), ('Ski report', 207), ('Gardener\'s weather', 208),
             ('Travel news', 250), ('Holidays', 300)]
    for i, (t, n) in enumerate(items):
        r = 8 + i
        s.text(r, 1, t, G if i < 8 else C)
        s.text(r, 1 + len(t), '.' * (27 - len(t)), W)
        s.text(r, 28, str(n), Y)
    s.fill(18, 22, R)
    s.image(18, 1, ["..Y.Y......", "...YYY.....", ".YYYYYYY...", "YYYYYYYYY..", ".YYYYYYY...", "...YYY.....", "..Y...Y...."], ICONPAL)
    s.image(18, 8, CLOUD + ["..........", ".........."], ICONPAL)
    s.image(18, 15, CAR + ["..........."] * 3, {'R': C, 'C': B, 'W': K})
    s.image(18, 25, PALM[:-1] + [".........."], {'G': G, 'R': Y, 'Y': Y})

    # 201 weather map: today / tonight / tomorrow
    p = P.page(201, tune='Weatherfront', **P.FAST(('Weather', 200), ('Outlook', 202), ('Towns', 203), ('Index', 100)))
    s = p.sub()
    map_screen(s, [(6, 19, 7), (11, 21, 9), (14, 15, 10), (16, 25, 12), (19, 22, 13)], (C, G, Y),
               [(4, 0, 'Light', W), (5, 0, 'showers', W), (9, 0, 'Bright', Y), (10, 0, 'spells', Y), (15, 0, 'Mostly', G), (16, 0, 'sunny', G),
                (19, 0, 'Breezy', C), (20, 0, 'on coasts', C)], 'Weather for Friday daytime')
    s.fill(22, 22, B); s.center(22, 'From the CATFAX weather centre', W, B)
    s = p.sub()
    map_screen(s, [(6, 19, 1), (11, 21, 3), (14, 15, 4), (16, 25, 5), (19, 22, 6)], (B, B, M),
               [(4, 0, 'Frost', C), (5, 0, 'in glens', C), (9, 0, 'Clear', W), (10, 0, 'and cold', W), (15, 0, 'Patchy', M), (16, 0, 'fog', M),
                (19, 0, 'Lows of', W), (20, 0, '1 to 6C', W)], 'Weather for Friday night')
    s.fill(22, 22, B); s.center(22, 'Gritters out on high roads', W, B)
    s = p.sub()
    map_screen(s, [(6, 19, 4), (11, 21, 6), (14, 15, 8), (16, 25, 9), (19, 22, 10)], (W, C, G),
               [(4, 0, 'Snow on', W), (5, 0, 'hills', W), (9, 0, 'Sleet', C), (10, 0, 'showers', C), (15, 0, 'Rain', G), (16, 0, 'later', G),
                (19, 0, 'Windy', Y), (20, 0, 'gales W', Y)], 'Weather for Saturday')
    s.fill(22, 22, B); s.center(22, 'Wrap up warm this weekend!', W, B)

    # 202 five day outlook
    p = P.page(202, tune='Weatherfront', **P.FAST(('Weather', 200), ('Map', 201), ('World', 204), ('Index', 100)))
    s = p.sub()
    wx_banner(s, 'OUTLOOK', B, Y, 'FIVE DAYS')
    days = [('SAT', 'snow', 4, -1), ('SUN', 'sunny int', 6, 0), ('MON', 'rain', 9, 4), ('TUE', 'storm', 10, 6), ('WED', 'sun', 8, 2)]
    for i, (d, ic, hi, lo) in enumerate(days):
        c = 1 + i * 6
        s.text(4, c + 1, d, Y)
        s.image(6, c, ICONS[ic], ICONPAL)
        s.text(10, c, 'Max', R); s.text(11, c, '%3d' % hi, W)
        s.text(12, c, 'Min', C); s.text(13, c, '%3d' % lo, W)
    r = 15
    r = s.wrap(r, 1, 'A cold weekend with snow on northern hills, then turning milder and very windy early next week as a deep low crosses the north.', 30, G)
    s.text(21, 1, 'Temperatures in Celsius', B)

    # 203 towns
    p = P.page(203, **P.FAST(('Weather', 200), ('Map', 201), ('World', 204), ('Index', 100)))
    rng = random.Random(203)
    towns = [['Aberdeen', 'Inverness', 'Glasgow', 'Edinburgh', 'Carlisle', 'Newcastle', 'Belfast', 'Leeds', 'York', 'Manchester'],
             ['Liverpool', 'Sheffield', 'Lincoln', 'Norwich', 'Birmingham', 'Cambridge', 'Cardiff', 'Bristol', 'London', 'Plymouth']]
    for half in towns:
        s = p.sub()
        wx_banner(s, 'TOWNS', B, Y, 'TODAY')
        s.text(4, 1, 'Town', C); s.text(15, 4 - 1, '', W); s.text(4, 15, 'Max', R); s.text(4, 20, 'Min', C); s.text(4, 25, 'Sky', G)
        for i, t in enumerate(half):
            hi = rng.randint(4, 12); lo = hi - rng.randint(3, 7)
            sky = rng.choice(['sun', 'cloud', 'rain', 'snow', 'fog', 'shwr'])
            col = {'sun': Y, 'cloud': W, 'rain': C, 'snow': W, 'fog': M, 'shwr': C}[sky]
            s.text(6 + i, 1, t, W); s.text(6 + i, 15, '%3d' % hi, Y); s.text(6 + i, 20, '%3d' % lo, C); s.text(6 + i, 25, sky, col)
        s.fill(18, 21, K)
        s.put(18, 1, SOLID, Y); s.text(18, 3, 'Sunny', W); s.put(18, 12, SOLID, C); s.text(18, 14, 'Rain', W)
        s.put(19, 1, SOLID, W); s.text(19, 3, 'Cloud', W); s.put(19, 12, SOLID, M); s.text(19, 14, 'Fog', W)
        s.text(21, 1, 'Readings in Celsius at noon', B)

    # 204 world
    p = P.page(204, **P.FAST(('Weather', 200), ('Outlook', 202), ('Holiday', 300), ('Index', 100)))
    world = [('Algarve', 18, 'S'), ('Amsterdam', 6, 'C'), ('Athens', 16, 'S'), ('Barcelona', 15, 'S'), ('Benidorm', 17, 'S'),
             ('Berlin', 2, 'Sn'), ('Cairo', 24, 'S'), ('Corfu', 14, 'R'), ('Dublin', 8, 'R'), ('Geneva', 1, 'Sn'),
             ('Hong Kong', 21, 'C'), ('Los Angeles', 22, 'S'), ('Majorca', 16, 'S'), ('Malta', 18, 'S'), ('Moscow', -8, 'Sn'),
             ('New York', 4, 'C'), ('Oslo', -3, 'Sn'), ('Paris', 7, 'R'), ('Rome', 13, 'C'), ('Sydney', 27, 'S'),
             ('Tenerife', 22, 'S'), ('Tokyo', 10, 'C'), ('Toronto', -1, 'Sn'), ('Vienna', 3, 'C')]
    for k in range(0, 24, 12):
        s = p.sub()
        wx_banner(s, 'WORLD', B, Y, 'NOON TODAY')
        for i, (c, t, w) in enumerate(world[k:k + 12]):
            r = 4 + i * 1
            s.text(4 + i + (i // 4), 2, c, W)
            s.text(4 + i + (i // 4), 16, '%3d' % t, Y if t > 15 else (W if t > 5 else C))
            s.text(4 + i + (i // 4), 22, {'S': 'Sunny', 'C': 'Cloudy', 'R': 'Rain', 'Sn': 'Snow'}[w], {'S': Y, 'C': W, 'R': C, 'Sn': W}[w])
        s.text(21, 1, 'Celsius. Holiday deals p300', G)

    # 205 pollen, uv, sunrise
    p = P.page(205, **P.FAST(('Weather', 200), ('Map', 201), ('Garden', 208), ('Index', 100)))
    s = p.sub()
    wx_banner(s, 'SKYWATCH', M, W)
    s.text(4, 1, 'SUNRISE', Y); s.text(4, 12, '07:58', W); s.text(5, 1, 'SUNSET', Y); s.text(5, 12, '15:52', W)
    s.text(7, 1, 'MOONRISE', C); s.text(7, 12, '13:11', W); s.text(8, 1, 'MOON', C); s.text(8, 12, 'Waxing half', W)
    s.text(10, 1, 'UV LEVEL', M); s.text(10, 12, 'Low (1)', G)
    s.text(11, 1, 'POLLEN', M); s.text(11, 12, 'Very low', G)
    s.text(12, 1, 'AIR', M); s.text(12, 12, 'Good', G)
    s.text(14, 1, 'Lighting-up time 16:22', W)
    s.image(15, 20, ["....YYYY..", "..YYY.....", ".YYY......", ".YY.......", ".YYY......", "..YYY.....", "....YYYY.."], ICONPAL)
    s.text(17, 1, 'Look south after dark', C); s.text(18, 1, 'to see bright Jupiter.', C)
    s.text(20, 1, 'Stars: Orion rises at 7pm', W)

    # 206 coast and sea
    p = P.page(206, **P.FAST(('Weather', 200), ('Map', 201), ('Ferries', 254), ('Index', 100)))
    s = p.sub()
    wx_banner(s, 'COASTS', C, B, 'NEXT 24 HOURS')
    areas = [('North Cape', 'NW 6 to gale 8', 'Rough', 'Squally showers'), ('Herring Bank', 'W 5 to 7', 'Moderate', 'Rain later'),
             ('Grey Sands', 'SW 4 or 5', 'Slight', 'Fair'), ('Lantern Rock', 'S 5 to 7', 'Moderate', 'Showers'),
             ('Gull Point', 'SW 6', 'Rough', 'Rain, fog'), ('Western Deep', 'W 7 to severe 9', 'Very rough', 'Squalls')]
    r = 4
    for n, w, sea, wx in areas:
        s.text(r, 1, n, Y); s.text(r, 15, wx[:16], W)
        s.text(r + 1, 3, w, C); s.text(r + 1, 21, sea, G)
        r += 3
    s.text(22, 1, 'Gale warnings in force', R)

    # 207 ski report
    p = P.page(207, tune='Snowline', **P.FAST(('Weather', 200), ('Slalom', 505), ('Holiday', 300), ('Index', 100)))
    s = p.sub()
    wx_banner(s, 'SKI REPORT', W, B)
    s.text(4, 1, 'Resort', C); s.text(4, 14, 'Snow cm', C); s.text(4, 24, 'Runs', C)
    resorts = [('Val Blanche', 120, 'Good'), ('Hochberg', 85, 'Fair'), ('St Moraine', 140, 'Great'), ('Pic du Loup', 60, 'Icy'),
               ('Glenmoran', 35, 'Fair'), ('Sorvalla', 110, 'Good'), ('Kristallen', 95, 'Good'), ('Monte Neve', 70, 'Fair')]
    for i, (n, cm, q) in enumerate(resorts):
        s.text(6 + i, 1, n, W); s.text(6 + i, 15, '%4d' % cm, Y); s.text(6 + i, 24, q, G if q in ('Good', 'Great') else M)
    s.image(15, 2, ["..........W..........", ".........WWW.........", "........WWWWW....W...", "......WWWWWWWW..WWW..", "....WWWWWWWWWWWWWWWW.", "..WWWWWWWWWWWWWWWWWWW", "WWWWWWWWWWWWWWWWWWWWW"], {'W': W})
    s.text(19, 1, 'Fresh snow on Sunday. Avalanche', C); s.text(20, 1, 'risk moderate. Try SLALOM p505!', Y)

    # 208 gardeners
    p = P.page(208, **P.FAST(('Weather', 200), ('Sky', 205), ('Kids', 800), ('Index', 100)))
    s = p.sub()
    wx_banner(s, 'GARDEN', G, Y, 'THIS WEEK')
    tips = ['Frost tonight: wrap tender pots in sacking or bring them into the greenhouse.',
            'Plant tulip bulbs now for a cheerful spring display.',
            'Leave seed heads standing for hungry birds, and put out a dish of water.',
            'Dig over the veg patch. Frost will break up the clods.',
            'Check stored apples and remove any that are going soft.']
    r = 4
    for i, t in enumerate(tips):
        s.put(r, 1, TREE, G)
        r = s.wrap(r, 3, t, 28, W if i % 2 == 0 else C) + 1

    travel(P)

def travel(P):
    p = P.page(250, tune='Racing Line', **P.FAST(('Index', 100), ('Roads', 251), ('Rail', 252), ('Air', 253)))
    s = p.sub()
    s.fill(1, 4, C)
    s.big(1, 1, 'TRAVEL', B, C)
    s.image(1, 16, CAR + [".............."], {'R': R, 'C': W, 'W': K})
    s.text(4, 1, 'Updated every 15 minutes', B, C)
    items = [('Road reports', 251), ('Rail news', 252), ('Airport departures', 253), ('Airport arrivals', 255),
             ('Ferries & ports', 254), ('Weather', 200), ('Holidays', 300)]
    for i, (t, n) in enumerate(items):
        r = 6 + i * 2
        s.text(r, 2, t, W if i % 2 == 0 else C); s.text(r, 2 + len(t), '.' * (25 - len(t)), B); s.text(r, 28, str(n), Y)
    s.text(21, 1, 'Have a safe journey home!', G)

    p = P.page(251, tune='Racing Line', **P.FAST(('Travel', 250), ('Rail', 252), ('Weather', 200), ('Index', 100)))
    reports = [('A40 Wexley', 'Roadworks at the Mill roundabout. Delays of 20 mins.'), ('A6 Thornfield', 'Broken down lorry. One lane closed northbound.'),
               ('B1172 Saltby', 'Flooding near the sea wall. Take care.'), ('A12 Eastholme', 'New bypass now open. Town centre quiet.'),
               ('A59 Ravensby', 'Sheep on the road near the old quarry.'), ('A30 Middlecombe', 'Fog patches on the high moor.'),
               ('Ring Road', 'Slow traffic around the football ground from 2pm.'), ('A1 North', 'Gritters out. Icy patches likely after dark.')]
    for k in range(0, 8, 4):
        s = p.sub()
        s.titlebar('ROADS', C, B); s.text(2, 20, 'LOCAL AREA', B, C)
        r = 4
        for road, txt in reports[k:k + 4]:
            s.text(r, 1, road, Y); r += 1
            r = s.wrap(r, 2, txt, 29, W) + 1
        s.text(21, 1, 'Ring CATFAX roadwatch', G)

    p = P.page(252, **P.FAST(('Travel', 250), ('Roads', 251), ('Air', 253), ('Index', 100)))
    s = p.sub()
    s.titlebar('RAIL', R, W); s.text(2, 18, 'SERVICES NOW', Y, R)
    lines = [('Coast Line', 'Good service', G), ('Valley Line', 'Minor delays', Y), ('Northern Main', 'Good service', G),
             ('Cathedral Lin', 'Part closed', R), ('Moorland Line', 'Good service', G), ('Express West', 'Severe delays', R),
             ('City Loop', 'Good service', G), ('Branch to Saltb', 'Bus replaces', M)]
    for i, (l, st, c) in enumerate(lines):
        s.text(4 + i * 2, 1, l, W); s.text(4 + i * 2, 17, st, c)
    s.text(21, 1, 'Leaves on the line at Ravensby', C)

    for num, title, word in ((253, 'DEPARTURES', 'to'), (255, 'ARRIVALS', 'from')):
        p = P.page(num, **P.FAST(('Travel', 250), ('Depart', 253), ('Arrive', 255), ('Holiday', 300)))
        rng = random.Random(num)
        dests = ['Malaga', 'Palma', 'Faro', 'Alicante', 'Corfu', 'Tenerife', 'Paris', 'Amsterdam', 'Geneva', 'Rome',
                 'Dublin', 'Athens', 'Ibiza', 'Malta', 'Nice', 'Munich']
        for k in range(2):
            s = p.sub()
            s.titlebar(title, Y, K)
            s.text(3, 1, 'Time  Flight  ' + word.capitalize() + '        Status', C)
            for i in range(14):
                h = 14 + (k * 14 + i) * 20 // 60; m = ((k * 14 + i) * 20) % 60
                d = dests[(i * 5 + k * 3) % len(dests)]
                st = rng.choice(['On time', 'On time', 'Boarding', 'Delayed', 'Landed', 'Gate 4', 'Gate 7', 'Closed'])
                r = 5 + i
                s.text(r, 1, '%02d%02d' % (h, m), Y)
                s.text(r, 7, 'CX%03d' % rng.randint(100, 999), W)
                s.text(r, 14, d, W)
                s.text(r, 24, st[:8], G if st == 'On time' else (R if st == 'Delayed' else C))
            s.text(21, 1, 'CATFAX Airport, Terminal 1', B)

    p = P.page(254, **P.FAST(('Travel', 250), ('Coast', 206), ('Holiday', 300), ('Index', 100)))
    s = p.sub()
    s.titlebar('FERRIES', B, W)
    ferries = [('Saltby - Port Ellin', 'On time'), ('Harbourside - Dunmore', '30 mins late'), ('Gull Point - Isle Ross', 'Cancelled: gale'),
               ('Sandmouth - Cherbourg', 'On time'), ('Port Wexley - Bilbao', 'On time'), ('Kestrel Bay - Holm', 'Delayed')]
    for i, (f, st) in enumerate(ferries):
        s.text(4 + i * 3, 1, f, Y)
        s.text(5 + i * 3, 3, st, G if st == 'On time' else R)
    s.image(19, 22, ["....W.....", "....WW....", "....WWW...", "....W.....", "RRRRRRRRRR", ".RRRRRRRR.", "BBBBBBBBBBB"], {'W': W, 'R': R, 'B': C})
