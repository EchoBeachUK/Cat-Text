import sys, os
from PIL import Image
out = sys.argv[1]; fs = sys.argv[2:]
ims = [Image.open(f) for f in fs]
W, H = ims[0].size
cols = 3
sh = Image.new('RGB', (W * cols + 10 * cols, (H + 10) * ((len(ims) + cols - 1) // cols)), (40, 40, 40))
for i, im in enumerate(ims): sh.paste(im, ((i % cols) * (W + 10), (i // cols) * (H + 10)))
sh.save(out)
