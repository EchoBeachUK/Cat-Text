"""Compress pages + tunes, pack into 128K banks, emit build/dir.asm, build/banks.asm, build/music_data.asm"""
import os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
BUILD = os.path.join(HERE, '..', 'build')
ZX0 = os.path.expanduser('~/tools/ZX0/src/zx0')
import font; font.build()
import music, pages

def zx0(data):
    with tempfile.TemporaryDirectory() as d:
        a = os.path.join(d, 'in'); b = os.path.join(d, 'in.zx0')
        open(a, 'wb').write(data)
        subprocess.run([ZX0, '-f', a, b], check=True, capture_output=True)
        return open(b, 'rb').read()

def bcd(n): return ((n // 100) << 8) | (((n // 10) % 10) << 4) | (n % 10)

def main():
    tunes = music.build_all()
    tune_ids = {name: i + 1 for i, (name, _) in enumerate(tunes)}
    plist = pages.build(tune_ids)
    plist.sort(key=lambda p: p.num)
    blobs = []  # compressed bytes
    delta = set()
    for name, data in tunes:
        blobs.append(zx0(data))
    tunetab = list(range(len(tunes)))
    raw_total = 0
    for p in plist:
        if p.share is not None:
            p.first = p.share.first; continue
        p.first = len(blobs)
        base = None
        for s in p.subs:
            enc = s.encode(); raw_total += len(enc)
            c = zx0(enc)
            if base is None:
                base = enc
            else:
                cd = zx0(bytes(a ^ b for a, b in zip(enc, base)))
                if len(cd) < len(c):
                    delta.add(len(blobs)); c = cd
            blobs.append(c)
    import datablobs
    extra = datablobs.build([n for n, _ in tunes])
    dataidx = {}
    for name, data in extra:
        assert len(data) <= 2048, (name, len(data))
        dataidx[name] = len(blobs); blobs.append(zx0(bytes(data)))
    # pack banks (first fit decreasing would scramble locality; use first fit in order)
    banks = [0, 1, 3, 4, 6, 7]
    fill = {b: bytearray() for b in banks}
    loc = []
    for bl in blobs:
        for b in banks:
            if len(fill[b]) + len(bl) <= 16384:
                loc.append((b, 0xC000 + len(fill[b]))); fill[b] += bl; break
        else:
            raise SystemExit('OUT OF MEMORY: %d blobs placed' % len(loc))
    for b in banks:
        open(os.path.join(BUILD, 'bank%d.bin' % b), 'wb').write(fill[b])
    with open(os.path.join(BUILD, 'banks.asm'), 'w') as f:
        for b in banks:
            if fill[b]:
                f.write('        PAGE %d\n        ORG 0C000h\n        INCBIN "../build/bank%d.bin"\n' % (b, b))
    with open(os.path.join(BUILD, 'dir.asm'), 'w') as f:
        f.write('dircount: DW %d\ndirectory:\n' % len(plist))
        for p in plist:
            links = [bcd(x) if x else 0 for x in p.links]
            f.write('        DW %d,%d\n        DB %d,%d,%d,%d\n        DW %s\n' % (
                bcd(p.num), p.first, max(1, len(p.subs)), p.tune, p.game, p.flags, ','.join('%d' % x for x in links)))
        f.write('dirend:\nblobtab:\n')
        for i, (b, a) in enumerate(loc):
            f.write('        DB %d\n        DW %d\n' % (b | (0x80 if i in delta else 0), a))
        for name, i in dataidx.items(): f.write('%s EQU %d\n' % (name, i))
        f.write(datablobs.equs())
        f.write('tunetab:\n')
        for t in tunetab: f.write('        DW %d\n' % t)
        f.write('carlist:\n')
        for n in pages.CAROUSEL: f.write('        DW %d\n' % bcd(n))
        f.write('        DW 0\n')
    open(os.path.join(BUILD, "music_data.asm"), "w").write(music.music_asm() + music.sfx_asm())
    nsub = sum(len(p.subs) for p in plist)
    used = sum(len(v) for v in fill.values())
    print('pages %d, subpages %d, tunes %d, packed %d bytes (raw pages %d), free %d' % (
        len(plist), nsub, len(tunes), used, raw_total, 6 * 16384 - used))
    for b in banks: print('  bank %d: %d' % (b, len(fill[b])))
    return plist

if __name__ == '__main__':
    main()
