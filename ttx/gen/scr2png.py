import sys
from PIL import Image
PAL = [(0,0,0),(0,0,215),(215,0,0),(215,0,215),(0,215,0),(0,215,215),(215,215,0),(215,215,215)]
PALB = [(0,0,0),(0,0,255),(255,0,0),(255,0,255),(0,255,0),(0,255,255),(255,255,0),(255,255,255)]
def load(path):
    d = open(path, 'rb').read()
    im = Image.new('RGB', (256, 192)); px = im.load()
    for y in range(192):
        a = ((y & 0xC0) << 5) | ((y & 7) << 8) | ((y & 0x38) << 2)
        for xb in range(32):
            b = d[a + xb]; at = d[6144 + (y // 8) * 32 + xb]
            pal = PALB if at & 64 else PAL
            for k in range(8):
                px[xb*8+k, y] = pal[at & 7] if b >> (7-k) & 1 else pal[(at >> 3) & 7]
    return im
def sheet(paths, out, cols=2, scale=2, border=16):
    ims = [load(p) for p in paths]
    W, H = 256 + 2*border, 192 + 2*border
    rows = (len(ims) + cols - 1) // cols
    sh = Image.new('RGB', (W*cols*scale, H*rows*scale), (0, 0, 0))
    for i, im in enumerate(ims):
        sh.paste(im.resize((256*scale, 192*scale), Image.NEAREST), (((i % cols)*W + border)*scale, ((i // cols)*H + border)*scale))
    sh.save(out)
if __name__ == '__main__':
    out = sys.argv[1]; cols = int(sys.argv[2]); sheet(sys.argv[3:], out, cols)
