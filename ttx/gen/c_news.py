"""News 101-115, newsflash 150, finance 120-124"""
import random
from ttx import *

STORIES = [
 ("PIER REOPENS AFTER GALE", "Saltby", [
  "Saltby's Victorian pier reopened to the public this morning, six weeks after October's gales tore away forty feet of decking.",
  "The mayor cut a ribbon at 10am and the first paying customer, 83-year-old Edna Pike, said she had waited all her life to be first at something.",
  "Repairs cost £212,000. The pier's famous Laughing Sailor will return in the spring once his chuckle has been mended."]),
 ("GIANT MARROW TAKES TOP PRIZE", "Lowbridge", [
  "A marrow weighing 71 pounds has won the Lowbridge Autumn Show, beating last year's record by almost a stone.",
  "Grower Alf Dunmore, 66, said the secret was talking to it every evening and playing it brass band records.",
  "The marrow will be displayed in the library until Christmas, when it will become soup for the old people's home."]),
 ("HOME COMPUTER SALES SOAR", "City", [
  "More families than ever are buying a home computer this Christmas, according to figures from High Street shops.",
  "Retailers say 128K machines with built-in sound chips are the must-have present, often sold with a joystick and ten games.",
  "One shop manager said: 'Parents come in for a word processor and leave with a space game. It happens every time.'",
  "Experts predict that by 1990 one home in three will own a computer of some kind."]),
 ("CAT RESCUED FROM CHURCH SPIRE", "Middlecombe", [
  "Firefighters needed a 100-foot turntable ladder to rescue a ginger tom called Biscuit from the spire of St Peter's.",
  "Biscuit had been stuck for two days. Owner Mrs Joan Ellery said he went up to watch the pigeons and lost his nerve.",
  "The vicar said Biscuit had been made an honorary bellringer."]),
 ("NEW BYPASS OPENS EARLY", "Eastholme", [
  "The £14 million Eastholme bypass opened three months ahead of schedule today.",
  "Traffic through the old market square fell by half within an hour, and shopkeepers reported hearing birdsong for the first time in years.",
  "The road will be officially named in the New Year after a vote by local schoolchildren."]),
 ("SNOW EXPECTED BY THE WEEKEND", "National", [
  "Forecasters say snow is likely on high ground in the north by Saturday as a cold Arctic airstream sweeps south.",
  "Gritting lorries are on standby and motorists are advised to carry a blanket, a flask and a shovel.",
  "Children are advised to find their sledges. See CATFAX weather on page 200."]),
 ("TOWN BAND WINS NATIONAL TITLE", "Ravensby", [
  "The Ravensby Colliery Band has won the national brass band championship for the first time in 31 years.",
  "Their test piece, a fiendish march in seven flats, earned top marks from all three judges.",
  "The band returns home on Sunday to an open-top bus parade. Bring earplugs."]),
 ("SCHOOL TV QUIZ TRIUMPH", "Kettering Vale", [
  "Pupils from Kettering Vale Comprehensive beat 63 schools to win the national schools TV quiz.",
  "Team captain Priya Shah, 15, answered the winning question about the planets of the solar system with seconds to spare.",
  "The prize is a computer room with twelve new machines, a printer and a box of floppy disks."]),
 ("LOST RING FOUND IN CARROT", "Thornfield", [
  "A wedding ring lost in a vegetable patch 16 years ago has been found wrapped around a carrot.",
  "Gardener Mary Holt dropped the ring in 1971. Her husband dug up the carrot on Sunday and nearly ate it.",
  "Mrs Holt said: 'It fits better now than it did then.'"]),
 ("RECORD CROWD AT CHARITY RUN", "Harbourside", [
  "More than 4,000 runners took part in the Harbourside Fun Run, raising £38,000 for the children's hospital.",
  "The winner finished the ten mile course in 52 minutes, while the last runner home, dressed as a pantomime horse, took five hours.",
  "Both halves of the horse said they would do it again next year."]),
 ("MYSTERY OF THE MISSING CLOCK", "Ashworth", [
  "Police are investigating the disappearance of the town hall clock, which vanished from its tower some time on Tuesday night.",
  "The clock weighs half a ton. Officers say it is unlikely to have been taken in a shopping bag.",
  "Anyone who saw a lorry, a crane or a very strong man should contact Ashworth police station."]),
 ("SEASIDE LIGHTS SWITCHED ON", "Sandmouth", [
  "Sandmouth's famous seafront illuminations were switched on last night by the cast of a children's TV show.",
  "Two miles of lights, including a 40-foot glowing lighthouse and a dancing crab, will stay on until January.",
  "The council says the lights use less electricity than ever thanks to new bulbs."]),
 ("ROBOT SHOP ASSISTANT TRIAL", "Newmarket St", [
  "A department store is testing a robot assistant that tells shoppers which floor sells socks.",
  "The robot, called Clarence, speaks in a friendly electronic voice and can say good morning in four languages.",
  "Staff say Clarence is popular but keeps rolling into the lift."]),
 ("COMET VISIBLE THIS WEEK", "Science", [
  "Stargazers will be able to see a comet low in the eastern sky before dawn this week.",
  "Astronomers say it will be visible with binoculars and may be seen by eye from dark country areas.",
  "The comet last passed this way 142 years ago. More on Sci-Tech, page 185."]),
]

NEWS_PAGES = list(range(102, 102 + len(STORIES)))

def news_banner(s, sub='', paper=B):
    s.fill(1, 2, paper)
    s.big(1, 1, 'NEWS', Y, paper)
    s.text(1, 18, 'CATFAX', W, paper)
    s.text(2, 18, sub[:13], C, paper)

def story_pages(P):
    for i, (head, place, paras) in enumerate(STORIES):
        num = NEWS_PAGES[i]
        nxt = NEWS_PAGES[(i + 1) % len(NEWS_PAGES)]
        p = P.page(num, tune=None, **P.FAST(('Heads', 101), ('Next', nxt), ('Sport', 130), ('Index', 100)))
        # split paragraphs over subpages
        subs = [[]]; rows = 0
        for para in paras:
            n = (len(para) // 30) + 2
            if rows + n > 15 and subs[-1]:
                subs.append([]); rows = 0
            subs[-1].append(para); rows += n
        for k, chunk in enumerate(subs):
            s = p.sub()
            news_banner(s, place.upper())
            s.dh(4, 0, ' ' + head[:31], Y)
            r = 7
            for j, para in enumerate(chunk):
                r = s.wrap(r, 1, para, 30, W if j % 2 == 0 else C, maxr=21) + 1
            if k < len(subs) - 1:
                s.text(21, 26, 'more', B); s.put(21, 30, RIGHT, B)
            s.fill(22, 22, B)
            s.text(22, 1, 'Headlines 101  Newsflash 150', Y, B)

def make(P):
    # 101 headlines
    p = P.page(101, tune='CATFAX Theme', **P.FAST(('Index', 100), ('Story', 102), ('Flash', 150), ('Money', 120)))
    s = p.sub()
    news_banner(s, 'HEADLINES')
    s.text(3, 0, ' Today\'s main stories', C)
    for i, (head, place, paras) in enumerate(STORIES):
        r = 5 + i
        h = head.title() if len(head) < 26 else head.title()[:25]
        s.text(r, 1, h, W if i % 2 == 0 else C)
        s.text(r, 1 + len(h), '.' * (28 - len(h)), B)
        s.text(r, 29, '%d' % NEWS_PAGES[i], Y)
    s.fill(20, 20, R)
    s.center(20, 'NEWSFLASH ON PAGE 150', Y, R)
    s.text(22, 0, ' Updated every few minutes', G)
    story_pages(P)

    # 150 newsflash: boxed, flashing
    p = P.page(150, tune='Ticker Tape', **P.FAST(('News', 101), ('Weather', 200), ('Sport', 130), ('Index', 100)))
    flashes = [
        ("TRAIN DRIVER FINDS", "LOST PARROT ON LINE", "The parrot, Pickles, was handed", "back to its owner unhurt."),
        ("CHOCOLATE FACTORY", "SMELL CLOSES ROAD", "Drivers stopped to sniff after", "a vat of toffee overheated."),
        ("ICE CREAM VAN PLAYS", "WRONG TUNE ALL DAY", "Residents heard the same seven", "notes 1,400 times."),
        ("LOCAL MAN GROWS", "SQUARE TOMATOES", "He says they stack better and", "do not roll off the table."),
    ]
    for a, b, c, d in flashes:
        s = p.sub()
        s.fill(1, 3, R)
        s.big(1, 1, 'NEWSFLASH', Y, R)
        s.fill(6, 17, B, 1, 30)
        s.dh(8, 4, a, Y, B); s.dh(11, 4, b, Y, B)
        s.wrap(14, 2, c + ' ' + d, 28, W, maxr=16)
        s.text(4, 0, ' {F}LATEST{F}', R)
        s.text(19, 1, 'More news on page 101', C)

    finance(P)

def finance(P):
    # 120 finance index
    p = P.page(120, tune='Ticker Tape', **P.FAST(('Index', 100), ('Shares', 121), ('Money', 122), ('News', 101)))
    s = p.sub()
    s.fill(1, 3, G)
    s.big(1, 1, 'FINANCE', K, G)
    s.text(3, 1, 'CATFAX CITY DESK', B, G)
    items = [('Share prices A-M', 121), ('Share prices N-Z', 121), ('Exchange rates', 122), ('Gold & commodities', 123),
             ('Mortgage & savings', 124), ('City headlines', 125)]
    for i, (t, n) in enumerate(items):
        s.text(5 + i * 2, 2, t, W if i % 2 == 0 else C)
        s.text(5 + i * 2, 2 + len(t), '.' * (26 - len(t)), G)
        s.text(5 + i * 2, 28, str(n), Y)
    s.fill(18, 20, B)
    s.text(18, 1, 'CATFAX SHARE INDEX', W, B)
    s.text(19, 1, '1,682.4', Y, B); s.text(19, 10, '{g}' + chr(0x1) + ' +12.7', G, B)
    s.text(20, 1, 'Dealing ends 4.30pm', C, B)
    s.put(19, 10, UP, G, B)

    # 121 shares (2 subpages)
    rng = random.Random(121)
    cos = ['Acme Biscuits', 'Albion Steel', 'Badger Brewery', 'Bramble Foods', 'Castle Insur', 'Cobalt Mining',
           'Dovetail Furn', 'Eagle Airways', 'Fenwick Tools', 'Gable Homes', 'Harbour Ferries', 'Ivy Textiles',
           'Juniper Chem', 'Kestrel Motors', 'Lantern Elec', 'Merlin Toys', 'Nimbus Software', 'Oakley Paper',
           'Pennant Oil', 'Quill Publish', 'Rook Telecom', 'Saxon Bank', 'Thistle Mills', 'Unity Stores',
           'Vale Water', 'Wren Shoes', 'Yeoman Tea', 'Zephyr Radio']
    p = P.page(121, **P.FAST(('Finance', 120), ('Rates', 122), ('Gold', 123), ('Index', 100)))
    for half in (cos[:14], cos[14:]):
        s = p.sub()
        s.fill(1, 1, G); s.text(1, 1, 'SHARE PRICES  (pence)', K, G)
        s.text(3, 1, 'Company', C); s.text(3, 18, 'Price', C); s.text(3, 26, 'Chg', C)
        for i, c in enumerate(half):
            price = rng.randint(40, 900); ch = rng.randint(-15, 18)
            r = 5 + i
            s.text(r, 1, c, W)
            s.text(r, 18, '%5d' % price, Y)
            if ch > 0: s.text(r, 25, '+%-3d' % ch, G); s.put(r, 30, UP, G)
            elif ch < 0: s.text(r, 25, '%-4d' % ch, R); s.put(r, 30, DOWN, R)
            else: s.text(r, 26, 'nc', W)
        s.text(21, 1, 'Prices at 3pm. CATFAX City Desk', B)

    # 122 exchange rates
    p = P.page(122, **P.FAST(('Finance', 120), ('Shares', 121), ('Gold', 123), ('Holiday', 300)))
    s = p.sub()
    s.titlebar('MONEY', G, K); s.text(1, 22, 'TOURIST', B, G); s.text(2, 22, 'RATES', B, G)
    s.text(4, 1, 'For every £1 you get:', C)
    rates = [('France', 'francs', '9.85'), ('Germany', 'marks', '2.94'), ('Spain', 'pesetas', '198'), ('Italy', 'lire', '2,160'),
             ('Greece', 'drachmas', '228'), ('Portugal', 'escudos', '238'), ('Holland', 'guilders', '3.30'),
             ('Belgium', 'francs', '61.4'), ('Switzerland', 'francs', '2.43'), ('Austria', 'schillings', '20.6'),
             ('USA', 'dollars', '1.78'), ('Canada', 'dollars', '2.31'), ('Ireland', 'punts', '1.10'), ('Japan', 'yen', '242')]
    for i, (c, cur, v) in enumerate(rates):
        r = 6 + i
        s.text(r, 1, c, W); s.text(r, 13, cur, G); s.text(r, 31 - len(v), v, Y)
    s.text(21, 1, 'Rates vary. Check before you go!', M)

    # 123 gold & commodities
    p = P.page(123, **P.FAST(('Finance', 120), ('Shares', 121), ('Rates', 122), ('Index', 100)))
    s = p.sub()
    s.fill(1, 1, Y); s.text(1, 1, 'GOLD AND COMMODITIES', K, Y)
    rows = [('Gold (oz)', '$486.25', UP), ('Silver (oz)', '$6.72', DOWN), ('Copper (t)', '£1,104', UP),
            ('Tin (t)', '£4,210', DOWN), ('Cocoa (t)', '£1,330', UP), ('Coffee (t)', '£1,295', DOWN),
            ('Sugar (t)', '$152.40', UP), ('Wheat (t)', '£104.50', UP), ('Crude oil', '$18.40', DOWN), ('Wool (kg)', '310p', UP)]
    for i, (n, v, d) in enumerate(rows):
        r = 4 + i * 1
        s.text(r, 2, n, W); s.text(r, 24 - len(v) + 4, v, Y); s.put(r, 30, d, G if d == UP else R)
    # little bar chart of gold price over a week
    s.text(15, 2, 'Gold this week', C)
    vals = [3, 4, 4, 6, 5, 7, 8]
    for i, v in enumerate(vals):
        for k in range(v):
            s.put(21 - k // 2 if False else 21, 0, 32)
    bm = []
    for y in range(18):
        bm.append(''.join('###.' if (18 - y) <= vals[x] * 2 else '....' for x in range(7)))
    s.pixels(16, 4, bm, Y)
    s.text(22, 4, 'M T W T F S S', W)

    # 124 mortgages & savings
    p = P.page(124, **P.FAST(('Finance', 120), ('Shares', 121), ('Rates', 122), ('Index', 100)))
    s = p.sub()
    s.titlebar('HOMES', B, Y); s.text(1, 22, 'MORTGAGE', W, B); s.text(2, 22, '& SAVING', W, B)
    lenders = [('Granite BS', '10.25%', '7.75%'), ('Hearthside BS', '10.30%', '8.00%'), ('Lighthouse BS', '10.15%', '7.50%'),
               ('Millstone Bank', '10.50%', '6.95%'), ('Northgate BS', '10.20%', '7.85%'), ('Riverside BS', '10.35%', '7.60%')]
    s.text(4, 1, 'Lender', C); s.text(4, 16, 'Loan', C); s.text(4, 24, 'Save', C)
    for i, (n, a, b) in enumerate(lenders):
        r = 6 + i * 2
        s.text(r, 1, n, W); s.text(r, 16, a, Y); s.text(r, 24, b, G)
    s.text(19, 1, 'Base rate is 9.0 per cent.', W)
    s.text(20, 1, 'Typical 25-year loan rates.', W)

    # 125 city headlines
    p = P.page(125, **P.FAST(('Finance', 120), ('Shares', 121), ('News', 101), ('Index', 100)))
    s = p.sub()
    s.fill(1, 1, G); s.text(1, 1, 'CITY HEADLINES', K, G)
    heads = ['Biscuit maker Acme to open new factory with 300 jobs', 'Kestrel Motors unveils its first five-door hatchback',
             'Toy shops expect record Christmas, led by computer games', 'Harbour Ferries orders two new car ferries',
             'Nimbus Software shares jump on news of 128K game deal', 'Tea prices steady after good harvest']
    r = 3
    for i, h in enumerate(heads):
        s.put(r, 1, STAR, Y)
        r = s.wrap(r, 3, h, 28, W if i % 2 == 0 else C) + 1
