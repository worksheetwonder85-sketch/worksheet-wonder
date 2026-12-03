#!/usr/bin/env python3
"""Build Batch 1: Trace A-Z — 26 PDFs + 26 thumbs. Same layout for all letters."""
import sys, os, glob, math
sys.path.insert(0, '/home/hatch/workspace/.pylibs')
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from PIL import Image, ImageDraw, ImageFont

BASE = '/home/hatch/workspace/website/worksheet-rebuild/batch1-trace-az'
SRC = os.path.join(BASE, 'source-pictures')
os.makedirs(SRC, exist_ok=True)

WORDS = {
 'a': 'Apple', 'b': 'Ball', 'c': 'Cat', 'd': 'Dog', 'e': 'Elephant',
 'f': 'Fish', 'g': 'Grapes', 'h': 'Hat', 'i': 'Ice Cream', 'j': 'Juice',
 'k': 'Kite', 'l': 'Lion', 'm': 'Moon', 'n': 'Nest', 'o': 'Orange',
 'p': 'Penguin', 'q': 'Queen', 'r': 'Rainbow', 's': 'Sun', 't': 'Tree',
 'u': 'Umbrella', 'v': 'Van', 'w': 'Whale', 'x': 'Xylophone',
 'y': 'Yo-Yo', 'z': 'Zebra',
}
# media-generation-<stem>-3d-0-<uuid>.png  -> move to source-pictures/<stem>.png
STEMS = {
 'a': 'apple', 'b': 'ball', 'c': 'cat', 'd': 'dog', 'e': 'elephant',
 'f': 'fish', 'g': 'grapes', 'h': 'hat', 'i': 'icecream', 'j': 'juice',
 'k': 'kite', 'l': 'lion', 'm': 'moon', 'n': 'nest', 'o': 'orange',
 'p': 'penguin', 'q': 'queen', 'r': 'rainbow', 's': 'sun', 't': 'tree',
 'u': 'umbrella', 'v': 'van', 'w': 'whale', 'x': 'xylophone',
 'y': 'yoyo', 'z': 'zebra',
}
IMG = {}
for letter, stem in STEMS.items():
    pat = os.path.join(BASE, f'media-generation-{stem}-3d-0-*.png')
    hits = glob.glob(pat)
    dst = os.path.join(SRC, f'{stem}.png')
    if hits:
        assert len(hits) == 1, (stem, hits)
        os.replace(hits[0], dst)
    assert os.path.exists(dst), (stem, dst)
    IMG[letter] = dst
# tidy the stray json sidecar from the first apple generation
for f in glob.glob(os.path.join(BASE, '*.json')):
    os.remove(f)

pdfmetrics.registerFont(TTFont('DVS', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
pdfmetrics.registerFont(TTFont('DVS-R', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
NAVY = HexColor('#1F2A5A'); GREY = HexColor('#5B6478'); ORANGE = HexColor('#F97316')
RED = HexColor('#DC2626'); DOTC = HexColor('#3A4157'); PALE = HexColor('#EEF4FF')
RULE = HexColor('#C7D2E8'); MIDC = HexColor('#9FB4D8')
W, H = A4
MX = 46; CW = W - 2 * MX  # 503.28

def dotted_text(c, x, y, s, size, lw=1.7):
    """Draw string s as a dotted outline (stroke only, round-cap dots)."""
    c.saveState()
    c.setStrokeColor(DOTC); c.setLineWidth(lw)
    c.setDash(0.1, 5); c.setLineCap(1)
    t = c.beginText(x, y); t.setFont('DVS', size); t.setTextRenderMode(1)
    t.textOut(s); c.drawText(t)
    c.restoreState()

def dotted_word(c, x, y, word, size, gap=6, copy_gap=30, lw=1.6):
    """Draw the word twice, one letter at a time, each letter in its own
    cell with a clear gap between letters.

    FIX (2 Dec 2026): the old code drew the whole word as one tight
    string (dotted_text(..., f'{word}   {word}', 32)). At 32pt the
    letters sit on normal kerning, so adjacent dotted outlines are
    only ~0-2pt apart and their dots merge into one unreadable smudge
    — "Apple Apple" / "Grapes Grapes" rendered as garbled blobs, while
    the single-letter rows (letters separated by two spaces) stayed
    clean. Drawing each letter separately with a fixed gap restores
    a clear white channel between letters, exactly like the practice
    rows, and restarts the dot dash at each letter so the dots are
    uniform. A space advances without drawing."""
    cx = x
    for copy in range(2):
        for ch in word:
            if ch == ' ':
                cx += pdfmetrics.stringWidth(' ', 'DVS', size) + gap
                continue
            dotted_text(c, cx, y, ch, size, lw=lw)
            cx += pdfmetrics.stringWidth(ch, 'DVS', size) + gap
        if copy == 0:
            cx += copy_gap - gap  # gap already added after last letter
    return cx

def ruled_row(c, y_base, height=44, x0=MX, x1=W - MX, mid_frac=0.68):
    """Top solid, middle dashed (at x-height), baseline solid.
    mid_frac is the middle line's height as a fraction of the row:
    0.68 suits the 54pt practice rows (x-height ~30pt in a 44pt row);
    the word row is 30pt in a 44pt row, so its x-height (~16pt) needs
    mid_frac ~0.38, otherwise the dashed line crosses near the top
    of the lowercase letters."""
    c.saveState()
    c.setStrokeColor(RULE); c.setLineWidth(1.2)
    c.setDash(); c.line(x0, y_base + height, x1, y_base + height)
    c.setDash(6, 5); c.setStrokeColor(MIDC)
    c.line(x0, y_base + int(height * mid_frac), x1, y_base + int(height * mid_frac))
    c.setDash(); c.setStrokeColor(RULE); c.setLineWidth(1.6)
    c.line(x0, y_base, x1, y_base)
    c.restoreState()

def start_dot(c, x, y, r=5):
    c.saveState(); c.setFillColor(RED); c.setStrokeColor(RED)
    c.circle(x, y, r, stroke=0, fill=1)
    # small arrow pointing down from the dot
    c.setLineWidth(2); c.line(x, y - r - 1, x, y - r - 9)
    c.line(x, y - r - 9, x - 4, y - r - 5); c.line(x, y - r - 9, x + 4, y - r - 5)
    c.restoreState()

def build_pdf(letter, word):
    U, L = letter.upper(), letter.lower()
    path = os.path.join(BASE, f'alphabet-tracing-{letter}.pdf')
    c = canvas.Canvas(path, pagesize=A4)
    c.setTitle(f'Trace the Letter {U} - Worksheet Wonder')
    # header
    c.setFont('DVS', 11); c.setFillColor(NAVY)
    c.drawString(MX, H - 32, 'Worksheet Wonder')
    c.setFont('DVS-R', 10); c.setFillColor(GREY)
    c.drawRightString(W - MX, H - 32, 'Preschool  •  Alphabet Tracing')
    c.setStrokeColor(ORANGE); c.setLineWidth(2.5); c.line(MX, H - 40, W - MX, H - 40)
    # title
    c.setFont('DVS', 30); c.setFillColor(NAVY)
    c.drawString(MX, H - 76, f'Trace the Letter {U}')
    # name / date
    c.setFont('DVS-R', 11); c.setFillColor(GREY)
    c.drawString(MX, H - 98, 'Name:  ______________________')
    c.drawRightString(W - MX, H - 98, 'Date:  ______________')
    c.setFont('DVS-R', 12); c.setFillColor(GREY)
    c.drawString(MX, H - 120, 'Trace the dotted letters. Start at the red dot and follow the arrow.')
    # ---- model box ----
    box_y0, box_y1 = H - 342, H - 132   # 500 .. 710
    c.saveState()
    c.setFillColor(PALE); c.setStrokeColor(RULE); c.setLineWidth(1)
    c.roundRect(MX, box_y0, CW, box_y1 - box_y0, 14, stroke=1, fill=1)
    c.restoreState()
    # big dotted model letters, left
    model = f'{U}{L}'
    msize = 118
    mw = pdfmetrics.stringWidth(model, 'DVS', msize)
    mx0 = MX + 34
    my = box_y0 + 62   # baseline
    dotted_text(c, mx0, my, model, msize, lw=2.4)
    # start dot at top of the capital letter
    cap_w = pdfmetrics.stringWidth(U, 'DVS', msize)
    start_dot(c, mx0 + cap_w * 0.45, my + 92)
    c.setFont('DVS', 10); c.setFillColor(RED)
    c.drawCentredString(mx0 + cap_w * 0.45, my + 108, 'start')
    # picture, right side of model box (downscaled copy for a light PDF)
    pic = IMG[letter]
    small = f'/tmp/img800/{letter}.png'
    os.makedirs('/tmp/img800', exist_ok=True)
    if not os.path.exists(small):
        im = Image.open(pic); im.thumbnail((800, 800), Image.LANCZOS); im.save(small)
    pic = small
    iw, ih = Image.open(pic).size
    pw, ph = 168, 178
    scale = min(pw / iw, ph / ih)
    dw, dh = iw * scale, ih * scale
    px = W - MX - 30 - dw
    py = box_y0 + (box_y1 - box_y0 - dh) / 2
    c.drawImage(ImageReader(pic), px, py, width=dw, height=dh,
                preserveAspectRatio=True, mask='auto')
    # ---- "X is for Word" + word trace ----
    y = box_y0 - 26
    c.setFont('DVS', 20); c.setFillColor(NAVY)
    c.drawString(MX, y, f'{U} is for ')
    wlab = pdfmetrics.stringWidth(f'{U} is for ', 'DVS', 20)
    c.setFont('DVS', 20); c.setFillColor(ORANGE)
    c.drawString(MX + wlab, y, f'{word}!')
    wy = y - 62
    # Word row: 44pt row (same as the practice rows) so the 30pt word
    # fits with a proper x-height line; letters drawn one at a time
    # with clear spacing (see dotted_word) — the old 30pt row with the
    # word drawn as one tight 32pt string is what garbled it.
    ruled_row(c, wy, height=44, mid_frac=0.38)
    dotted_word(c, MX + 6, wy, word, 30, gap=6, copy_gap=30, lw=1.6)
    # ---- practice rows ----
    rows = [
        ('Capital ' + U, [U] * 6),
        ('Small ' + L, [L] * 6),
        ('Mixed', [U, L, U, L, U, L]),
    ]
    # row baselines
    bases = [wy - 78, wy - 156, wy - 234]
    for (label, seq), yb in zip(rows, bases):
        c.setFont('DVS', 11); c.setFillColor(GREY)
        c.drawString(MX, yb + 56, label)
        ruled_row(c, yb, height=44)
        s = '  '.join(seq)
        dotted_text(c, MX + 6, yb, s, 54, lw=1.7)
        # start dot above first letter of the row
        fw = pdfmetrics.stringWidth(seq[0], 'DVS', 54)
        start_dot(c, MX + 6 + fw * 0.45, yb + 52, r=4)
    # encouragement + footer
    fy = bases[-1] - 52
    c.setFont('DVS', 13); c.setFillColor(NAVY)
    c.drawCentredString(W / 2, fy, f'★  Well done! Say: {U} is for {word}.  ★')
    c.setFont('DVS-R', 9); c.setFillColor(GREY)
    c.drawCentredString(W / 2, 44, 'Worksheet Wonder  •  worksheetwonder.site')
    c.showPage(); c.save()
    return path

# ---- thumbnails (400x300, PIL) ----
from reportlab.pdfgen import canvas as _c
def dotted_png(text, size, path):
    """Render dotted text to a PNG via a tiny reportlab PDF + fitz."""
    import fitz
    tmp = '/tmp/_dot.pdf'
    cc = _c.Canvas(tmp, pagesize=(420, 260))
    cc.saveState(); cc.setStrokeColor(DOTC); cc.setLineWidth(2.2)
    cc.setDash(0.1, 5); cc.setLineCap(1)
    t = cc.beginText(20, 70); t.setFont('DVS', size); t.setTextRenderMode(1)
    t.textOut(text); cc.drawText(t); cc.restoreState(); cc.save()
    d = fitz.open(tmp); pix = d[0].get_pixmap(dpi=150)
    pix.save(path)

def trim_white(im, thresh=248):
    import numpy as np
    a = np.asarray(im.convert('L'))
    mask = a < thresh
    ys, xs = __import__('numpy').where(mask)
    if len(xs) == 0: return im
    return im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))

def build_thumb(letter, word):
    U, L = letter.upper(), letter.lower()
    th = Image.new('RGB', (400, 300), 'white')
    dr = ImageDraw.Draw(th)
    dr.rounded_rectangle([2, 2, 397, 297], radius=14, outline='#C7D2E8', width=3)
    f_title = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26)
    f_sub = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 24)
    f_small = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)
    t = f'Trace the Letter {U}'
    dr.text(((400 - dr.textlength(t, font=f_title)) / 2, 12), t, font=f_title, fill='#1F2A5A')
    dr.line([(16, 50), (384, 50)], fill='#F97316', width=3)
    # dotted model letters, left
    dp = f'/tmp/_dot_{letter}.png'
    dotted_png(f'{U}{L}', 130, dp)
    dim = Image.open(dp).convert('RGB')
    dim = trim_white(dim)
    dim.thumbnail((180, 175), Image.LANCZOS)
    th.paste(dim, (18, 72))
    # picture, right (trim white margins, fit 175x175)
    pic = trim_white(Image.open(IMG[letter]).convert('RGB'))
    pic.thumbnail((178, 178), Image.LANCZOS)
    th.paste(pic, (400 - 18 - pic.width, 64 + (178 - pic.height) // 2))
    # bottom line
    dr.text(((400 - dr.textlength(f'{U} is for {word}', font=f_sub)) / 2, 252),
            f'{U} is for {word}', font=f_sub, fill='#F97316')
    th.save(os.path.join(BASE, f'trace-{letter}.png'))
    return os.path.join(BASE, f'trace-{letter}.png')

if __name__ == '__main__':
    skip_thumbs = bool(os.environ.get('SKIP_THUMBS'))
    for letter in 'abcdefghijklmnopqrstuvwxyz':
        build_pdf(letter, WORDS[letter])
        if not skip_thumbs:
            build_thumb(letter, WORDS[letter])
        print('built', letter, WORDS[letter])
    print('ALL DONE')
