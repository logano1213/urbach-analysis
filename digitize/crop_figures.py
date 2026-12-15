"""Step 0: rasterize the PDF at 300 dpi and cut the four figure regions used for digitization.
Usage: python crop_figures.py paper.pdf   (needs poppler's pdftoppm)"""
import subprocess, sys, os
from PIL import Image
pdf = sys.argv[1]
os.makedirs('pages', exist_ok=True)
subprocess.run(['pdftoppm', '-r', '300', '-f', '2', '-l', '7', '-png', pdf, 'pages/p'], check=True)
crops = {  # name: (page, x0, y0, x1, y1) as fractions of the page
    'f1_right.png': ('pages/p-02.png', .52, .07, .88, .55),   # Fig. 1 b,d,f
    'f2d.png':      ('pages/p-03.png', .52, .23, .88, .37),   # Fig. 2d
    'f4.png':       ('pages/p-06.png', .08, .06, .92, .24),   # Fig. 4 a,b
    'f5.png':       ('pages/p-07.png', .52, .06, .92, .40),   # Fig. 5 b,c
}
for name, (pg, a, b, c, d) in crops.items():
    im = Image.open(pg); W, H = im.size
    im.crop((int(W*a), int(H*b), int(W*c), int(H*d))).save(name)
    print('wrote', name)
