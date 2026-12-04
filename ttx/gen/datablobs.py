"""Raw data blobs decompressed into GRAM (7220h) at run time: date tables, month facts,
music facts and quiz pools."""
import textwrap
GRAM = 0x7220
_EQU = []

def wrap(t, w=29, n=3):
    lines = textwrap.wrap(t, w, break_on_hyphens=False)
    assert len(lines) <= n, t
    return lines + [''] * (n - len(lines))

def fixed(s, n):
    b = s.encode('ascii'); assert len(b) < n, s
    return b + bytes(n - len(b))

WDAY = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
MON = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
SIGN = ['Aquarius', 'Pisces', 'Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 'Libra', 'Scorpio', 'Sagittarius', 'Capricorn']
CUT = [20, 19, 21, 20, 21, 21, 23, 23, 23, 23, 22, 22]
STONE = ['Garnet', 'Amethyst', 'Aquamarine', 'Diamond', 'Emerald', 'Pearl', 'Ruby', 'Peridot', 'Sapphire', 'Opal', 'Topaz', 'Turquoise']
SEASON = ['Winter', 'Spring', 'Summer', 'Autumn']
SEAMAP = [0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 3, 0]
SUN = ['08.00 16.20', '07.25 17.15', '06.15 18.05', '06.10 19.55', '05.15 20.45', '04.45 21.20',
       '05.05 21.10', '05.50 20.20', '06.40 19.10', '07.25 18.00', '07.20 16.20', '08.00 15.55']
CUM = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]

MFACT = ['The Romans named January after Janus, the god of doors. He had two faces!',
         'February is the only month that can go by without a full moon.',
         'March is named after Mars, the Roman god of war. Spring begins this month.',
         'April showers! Britain gets lots of short, sharp downpours this month.',
         'Dancing round the maypole on May Day is a very old country custom.',
         'The longest day of the year falls on the 20th or 21st of June.',
         'July is named after Julius Caesar, who was born in this month.',
         'August is named after Augustus, the first Roman emperor.',
         'September means seventh month in Latin. It was, long ago!',
         'The clocks go back at the end of October. An extra hour in bed!',
         'Bonfire Night on 5 November remembers the Gunpowder Plot of 1605.',
         'The shortest day of the year falls on the 21st or 22nd of December.']

MUSIC_FACTS = [
    'The AY sound chip in the Spectrum 128 has three tone channels plus noise.',
    'A piano has 88 keys: 52 white ones and 36 black ones.',
    'Mozart wrote his first pieces of music when he was only five years old.',
    'Beethoven kept on writing music even after he went deaf.',
    'A standard guitar has six strings, tuned E A D G B E.',
    'The first compact discs went on sale in 1982.',
    'Philips introduced the compact cassette tape in 1963.',
    'A violin has four strings, tuned G D A E.',
    'Piano is short for pianoforte, which means soft-loud.',
    'An orchestra tunes up to the note A, usually played by the oboe.',
    'Singles spin at 45 rpm and LP records at 33 and a third rpm.',
    'Sony launched the Walkman personal stereo in 1979.',
    'The hi-hat on a drum kit is two cymbals worked by a foot pedal.',
    'Handel wrote his famous Messiah in just 24 days.',
    'The harp is one of the oldest musical instruments in the world.',
    'Elvis Presley\'s first UK number one was All Shook Up in 1957.',
    'The Eurovision Song Contest was first held in 1956.',
    'Brass players make their sound by buzzing their lips.',
    'Xylophone comes from the Greek words for wood and sound.',
    'A metronome ticks to help musicians keep a steady beat.',
    'MIDI, the language that lets synthesisers talk, arrived in 1983.',
    'A choir usually sings in four parts: soprano, alto, tenor and bass.',
    'Allegro means fast and lively. Adagio means slow.',
    'Johann Sebastian Bach had 20 children.',
    'The UK singles chart was first published in 1952.',
    'Top of the Pops was first shown on television in 1964.',
    'The piccolo is the highest-pitched woodwind in the orchestra.',
    'Computer tunes use very fast arpeggios to fake chords on one channel.',
    'A concert harp has 47 strings and seven pedals.',
    'A tuba can have around 18 feet of tubing coiled up inside it.',
    'A music stave has five lines and four spaces.',
    'The recorder is the first instrument many children learn at school.',
]

QUIZ_GEN = [
    ('What is the capital of France?', 'Paris', 'Lyon', 'Nice'),
    ('How many legs does a spider have?', '8', '6', '10'),
    ('Which planet is called the Red Planet?', 'Mars', 'Venus', 'Jupiter'),
    ('What is 7 times 8?', '56', '54', '64'),
    ('Which is the largest ocean?', 'Pacific', 'Atlantic', 'Indian'),
    ('What do bees make?', 'Honey', 'Milk', 'Silk'),
    ('How many days are in a leap year?', '366', '365', '364'),
    ('Which gas do plants take in?', 'Carbon dioxide', 'Oxygen', 'Helium'),
    ('Which animal is the tallest?', 'Giraffe', 'Elephant', 'Camel'),
    ('How many sides has a hexagon?', '6', '5', '8'),
    ('Which bird is a symbol of peace?', 'Dove', 'Crow', 'Eagle'),
    ('What is the longest river in the UK?', 'Severn', 'Thames', 'Trent'),
    ('Who wrote Romeo and Juliet?', 'Shakespeare', 'Dickens', 'Chaucer'),
    ('Blue mixed with yellow makes...?', 'Green', 'Purple', 'Orange'),
    ('How many minutes in an hour?', '60', '100', '30'),
    ('Which is the smallest planet?', 'Mercury', 'Mars', 'Venus'),
    ('What does a thermometer measure?', 'Temperature', 'Rain', 'Wind'),
    ('What is the capital of Scotland?', 'Edinburgh', 'Glasgow', 'Aberdeen'),
    ('What is 12 times 12?', '144', '124', '122'),
    ('Which animal is the ship of the desert?', 'Camel', 'Horse', 'Llama'),
    ('How many continents are there?', '7', '5', '9'),
    ('What is the highest mountain in the world?', 'Everest', 'K2', 'Kilimanjaro'),
    ('What is the hardest natural substance?', 'Diamond', 'Iron', 'Granite'),
    ('How many players in a football team?', '11', '9', '15'),
    ('What do caterpillars turn into?', 'Butterflies', 'Beetles', 'Spiders'),
    ('Which metal is liquid at room temperature?', 'Mercury', 'Lead', 'Tin'),
    ('At what C does water boil?', '100', '90', '120'),
    ('Which sea creature has eight arms?', 'Octopus', 'Starfish', 'Crab'),
    ('What is the capital of Wales?', 'Cardiff', 'Swansea', 'Newport'),
    ('How many hours are in a day?', '24', '12', '20'),
]
QUIZ_MUS = [
    ('How many strings on a standard guitar?', '6', '4', '8'),
    ('How many keys does a piano have?', '88', '76', '100'),
    ('Which instrument has 47 strings?', 'Harp', 'Cello', 'Banjo'),
    ('What does forte mean in music?', 'Loud', 'Soft', 'Fast'),
    ('Who wrote the Moonlight Sonata?', 'Beethoven', 'Mozart', 'Bach'),
    ('What speed does a single play at?', '45 rpm', '33 rpm', '78 rpm'),
    ('How many lines on a music stave?', '5', '4', '6'),
    ('Which is a woodwind instrument?', 'Clarinet', 'Trumpet', 'Tuba'),
    ('In what year did CDs go on sale?', '1982', '1975', '1990'),
    ('Which note does an orchestra tune to?', 'A', 'C', 'G'),
    ('What is the highest female voice?', 'Soprano', 'Alto', 'Tenor'),
    ('What does a conductor hold?', 'A baton', 'A bow', 'A drumstick'),
    ('Which instrument was Jimi Hendrix famous for?', 'Guitar', 'Drums', 'Piano'),
    ('What does piano mean in music?', 'Soft', 'Loud', 'Slow'),
    ('How many beats in a bar of 4/4 time?', '4', '3', '2'),
]

def text3(t):
    return b''.join(fixed(l, 30) for l in wrap(t))   # 90 bytes

def quizrec(q):
    lines = wrap(q[0], 29, 2)
    r = b''.join(fixed(l, 30) for l in lines) + b''.join(fixed(a, 20) for a in q[1:])
    return r + bytes(128 - len(r))                    # 60 + 60 = 120, pad to 128

def equ(name, val): _EQU.append('%s EQU %d\n' % (name, val))

def build(tune_names):
    _EQU.clear()
    out = []
    d = bytearray()
    def tab(name, data):
        equ(name, GRAM + len(d)); d.extend(data)
    tab('T_WDAY', b''.join(fixed(x, 12) for x in WDAY))
    tab('T_MON', b''.join(fixed(x, 12) for x in MON))
    tab('T_SIGN', b''.join(fixed(x, 12) for x in SIGN))
    tab('T_STONE', b''.join(fixed(x, 12) for x in STONE))
    tab('T_SEASON', b''.join(fixed(x, 12) for x in SEASON))
    tab('T_SUN', b''.join(fixed(x, 12) for x in SUN))
    tab('T_CUT', bytes(CUT))
    tab('T_SEAMAP', bytes(SEAMAP))
    tab('T_CUM', b''.join(bytes([c & 255, c >> 8]) for c in CUM))
    tab('T_TUNES', b''.join(fixed(x, 16) for x in tune_names))
    out.append(('D_TODAY', d))
    out.append(('D_MFACT', bytearray(b''.join(text3(t) for t in MFACT))))
    for name, pool, per, enc, size in (('D_MF', MUSIC_FACTS, 16, text3, 90), ('D_QG', QUIZ_GEN, 15, quizrec, 128),
                                       ('D_QM', QUIZ_MUS, 15, quizrec, 128)):
        assert len(pool) % per == 0, name
        n = len(pool) // per
        equ(name + '_N', n)
        for k in range(n):
            out.append(('%s%d' % (name, k), bytearray(b''.join(enc(x) for x in pool[k * per:(k + 1) * per]))))
    return out

def equs(): return ''.join(_EQU)
