import json, os, shutil, sys
import numpy as np
from scipy import ndimage as ndi
from PIL import Image, ImageDraw, ImageFont
W0 = 'D:/3ds/키드이카루스_파르테나의거울/_work/'
R0 = 'D:/3ds/키드이카루스_파르테나의거울/'
FONTS = {'H': R0+'NanumSquareNeo-eHv.ttf', 'EB': R0+'NanumSquareNeo-dEb.ttf', 'B': R0+'NanumSquareNeo-cBd.ttf',
         'R': R0+'NanumSquareNeo-bRg.ttf', 'M': R0+'SeoulHangangEB.ttf',
         'G': W0+'tools/galmuri/Galmuri11-Bold.ttf', 'G9': W0+'tools/galmuri/Galmuri9.ttf', 'G7': W0+'tools/galmuri/Galmuri7.ttf'}
TASK = {t['index']: t for t in json.load(open(W0+'tr/img_task_0.json', encoding='utf8'))}
S = 4
_F = {}
def F(k, s):
    if (k, s) not in _F: _F[(k, s)] = ImageFont.truetype(FONTS[k], s)
    return _F[(k, s)]

def load(idx):
    return np.asarray(Image.open(W0+'ex_img/'+TASK[idx]['file']).convert('RGBA'), np.float32)/255

def name(idx):
    f = TASK[idx]['file']; return f.split('_', 1)[1][:-4]

def save(idx, img):
    os.makedirs(W0+'img_ko', exist_ok=True)
    n = name(idx)
    Image.fromarray(np.clip(img*255+0.5, 0, 255).astype(np.uint8), 'RGBA').save(W0+f'img_ko/{n}@{idx}.png')
    shutil.copyfile(W0+'ex_img/'+TASK[idx]['file'], W0+f'img_ko/{n}@{idx}.orig.png')

def preview(idx, img, sc=3, bg=(64, 64, 64)):
    o = load(idx)
    ims = []
    for a in (o, img):
        b = np.array(bg, np.float32)/255
        rgb = a[..., :3]*a[..., 3:4]+b*(1-a[..., 3:4])
        im = Image.fromarray((rgb*255).astype(np.uint8)).resize((a.shape[1]*sc, a.shape[0]*sc), Image.NEAREST)
        ims.append(im)
    H = a.shape[0]*sc
    if a.shape[1] <= a.shape[0]:
        out = Image.new('RGB', (ims[0].width*2+6, H), 'white'); out.paste(ims[0], (0, 0)); out.paste(ims[1], (ims[0].width+6, 0))
    else:
        out = Image.new('RGB', (ims[0].width, H*2+6), 'white'); out.paste(ims[0], (0, 0)); out.paste(ims[1], (0, H+6))
    os.makedirs(W0+'scripts/img_0/pv', exist_ok=True)
    out.save(W0+f'scripts/img_0/pv/{idx}.png')

def over(dst, src):
    a = src[..., 3:4]; oa = a+dst[..., 3:4]*(1-a)
    rgb = (src[..., :3]*a+dst[..., :3]*dst[..., 3:4]*(1-a))/np.maximum(oa, 1e-6)
    return np.concatenate([rgb, oa], -1)

def clear(img, box, mode='t', color=None):
    """box x0,y0,x1,y1 inclusive. mode t=transparent, c=color, i=inpaint(from border), h=horizontal interp, v=vertical interp"""
    x0, y0, x1, y1 = box
    if mode == 't': img[y0:y1+1, x0:x1+1] = 0
    elif mode == 'c': img[y0:y1+1, x0:x1+1] = np.array(list(color)+[1] if len(color) == 3 else color, np.float32)/np.array([255, 255, 255, 1 if len(color) == 3 else 255])
    elif mode == 'h':
        L = img[y0:y1+1, x0-1]; R = img[y0:y1+1, x1+1]; t = np.linspace(0, 1, x1-x0+3)[1:-1][None, :, None]
        img[y0:y1+1, x0:x1+1] = L[:, None]*(1-t)+R[:, None]*t
    elif mode == 'v':
        T = img[y0-1, x0:x1+1]; B = img[y1+1, x0:x1+1]; t = np.linspace(0, 1, y1-y0+3)[1:-1][:, None, None]
        img[y0:y1+1, x0:x1+1] = T[None]*(1-t)+B[None]*t
    elif mode == 'i':
        m = np.zeros(img.shape[:2], bool); m[y0:y1+1, x0:x1+1] = True
        inpaint(img, m)
    return img

def inpaint(img, mask, iters=300):
    pm = img.copy(); pm[..., :3] *= pm[..., 3:4]
    idx = ndi.distance_transform_edt(mask, return_distances=False, return_indices=True)
    cur = pm[idx[0], idx[1]]
    k = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]], np.float32)/4
    for _ in range(iters):
        sm = np.stack([ndi.convolve(cur[..., c], k, mode='nearest') for c in range(4)], -1)
        cur[mask] = sm[mask]
    a = np.maximum(cur[..., 3:4], 1e-6)
    out = cur.copy(); out[..., :3] = np.where(cur[..., 3:4] > 1e-4, cur[..., :3]/a, 0)
    img[mask] = out[mask]
    return img

def mask_text(text, font, ink, maxw, cond_min=0.6, sp=0):
    """render text glyph mask at S x scale; ink = height (px) of '한'. returns hi-res mask (float), scale info"""
    p = max(5, int(ink*1.4))
    for _ in range(8):
        bb = F(font, p*S).getbbox('한'); h = (bb[3]-bb[1])/S
        np_ = max(5, int(round(p*ink/h)))
        if np_ == p: break
        p = np_
    while True:
        f = F(font, p*S); gb = f.getbbox('한')
        tw = text_w(f, text, sp*S)/S
        if tw*cond_min <= maxw or p <= 5: break
        p -= 1
    asc = gb[1]; gh = gb[3]-gb[1]
    Hh = int(gh*2.0)+4*S
    off = int(gh*0.5)
    im = Image.new('L', (int(tw*S)+8*S, Hh), 0)
    d = ImageDraw.Draw(im); x = 4*S
    for ch in text:
        d.text((x, off-asc), ch, font=f, fill=255); x += f.getlength(ch)+sp*S
    sx = min(1.0, maxw/tw) if tw > 0 else 1
    if sx < 1: im = im.resize((max(1, int(im.width*sx)), im.height), Image.LANCZOS)
    m = np.asarray(im, np.float32)/255
    return m, off, gh  # off: hi-res row of glyph top

def text_w(f, text, sp):
    return sum(f.getlength(c) for c in text)+sp*(len(text)-1)

def draw(img, text, box, font='H', fill=(255, 255, 255), outline=None, t=0, glow=None, ink=None, align='c', valign='c',
         cond_min=0.6, sp=0, grad=None, dy=0, dx=0):
    """box: area where ink (incl outline) should fit. glow: (color, radius_px, strength, offx, offy)"""
    x0, y0, x1, y1 = box
    bw = x1-x0+1; bh = y1-y0+1
    if ink is None: ink = bh-2*t
    m, off, gh = mask_text(text, font, ink, bw-2*t, cond_min, sp)
    H, W = img.shape[:2]
    # canvas in hi-res aligned so that glyph top (off) maps to y0+t
    M = m
    layers = []
    def down(z):
        h, w = z.shape; h2 = (h+S-1)//S*S; w2 = (w+S-1)//S*S
        zz = np.zeros((h2, w2), np.float32); zz[:h, :w] = z
        return zz.reshape(h2//S, S, w2//S, S).mean((1, 3))
    binm = M > 0.5
    pad = int(np.ceil(t + (glow[1]*2 if glow else 0)))+3
    Mp = np.pad(M, pad*S); binp = np.pad(binm, pad*S)
    Fm = down(Mp)
    if t > 0:
        D = ndi.distance_transform_edt(~binp)/S
        Om = down(np.clip(t+0.5-D, 0, 1)); Om = np.maximum(Om, Fm)
    else: Om = Fm
    # bbox of ink in low-res
    ys = np.where(Om.max(1) > 0.05)[0]; xs = np.where(Om.max(0) > 0.05)[0]
    iw = xs[-1]-xs[0]+1
    ih_top = (off + pad*S)/S - t   # low-res row of top of outlined '한'
    if align == 'c': ox = x0+(bw-iw)/2-xs[0]
    elif align == 'l': ox = x0-xs[0]
    else: ox = x1+1-iw-xs[0]
    if valign == 'c':
        # center '한' height
        oy = y0+(bh-(ink+2*t))/2-ih_top
    else: oy = y0-ih_top
    ox = int(round(ox+dx)); oy = int(round(oy+dy))
    h, w = Fm.shape
    def place(arr, ch=None):
        out = np.zeros((H, W) if ch is None else (H, W, ch), np.float32)
        Y0 = max(0, oy); X0 = max(0, ox); Y1 = min(H, oy+h); X1 = min(W, ox+w)
        if Y1 > Y0 and X1 > X0: out[Y0:Y1, X0:X1] = arr[Y0-oy:Y1-oy, X0-ox:X1-ox]
        return out
    res = img.copy()
    if glow:
        gc, gr, gs, gx, gy = glow
        G = ndi.gaussian_filter(Om, gr)*gs
        G = np.clip(G, 0, 1)
        Gl = place(G); sh = np.roll(np.roll(Gl, gy, 0), gx, 1)
        res = over(res, np.concatenate([np.broadcast_to(np.array(gc, np.float32)/255, (H, W, 3)), sh[..., None]], -1))
    fc = np.array(fill, np.float32)/255
    if grad is not None:  # grad: list of (frac, color) top->bottom over '한' height
        rows = np.arange(h)
        fr = (rows-(ih_top+t))/max(1, ink)
        gp = np.array([g[0] for g in grad]); gcs = np.array([g[1] for g in grad], np.float32)/255
        colrows = np.stack([np.interp(fr, gp, gcs[:, c]) for c in range(3)], -1)
        FC = place(np.broadcast_to(colrows[:, None, :], (h, w, 3)).copy(), 3)
    else: FC = np.broadcast_to(fc, (H, W, 3))
    if t > 0:
        oc = np.array(outline, np.float32)/255
        Ol = place(Om)
        res = over(res, np.concatenate([np.broadcast_to(oc, (H, W, 3)), Ol[..., None]], -1))
    Fl = place(Fm)
    res = over(res, np.concatenate([FC, Fl[..., None]], -1))
    img[:] = res
    return img

def textmask(img, box, lo=0.12, hi=0.82, dil=1):
    x0, y0, x1, y1 = box
    L = img[..., :3].mean(-1)
    m = np.zeros(img.shape[:2], bool)
    sub = (L[y0:y1+1, x0:x1+1] < lo) | (L[y0:y1+1, x0:x1+1] > hi)
    m[y0:y1+1, x0:x1+1] = sub
    m = ndi.binary_closing(m, iterations=1)
    m = ndi.binary_dilation(m, iterations=dil)
    return m
