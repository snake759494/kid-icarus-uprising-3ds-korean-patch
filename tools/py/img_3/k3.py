import numpy as np, os, shutil, json
from scipy import ndimage as ndi
from PIL import Image, ImageDraw, ImageFont
ROOT = 'D:/3ds/키드이카루스_파르테나의거울/'
W0 = ROOT + '_work/'
FONTS = {'H': ROOT+'NanumSquareNeo-eHv.ttf', 'EB': ROOT+'NanumSquareNeo-dEb.ttf', 'B': ROOT+'NanumSquareNeo-cBd.ttf',
         'R': ROOT+'NanumSquareNeo-bRg.ttf', 'M': ROOT+'SeoulHangangEB.ttf',
         'G': W0+'tools/galmuri/Galmuri11-Bold.ttf', 'G9': W0+'tools/galmuri/Galmuri9.ttf', 'G7': W0+'tools/galmuri/Galmuri7.ttf'}
TASK = {t['index']: t for t in json.load(open(W0+'tr/img_task_3.json', encoding='utf8'))}
SCR = 'C:/Users/Jay/AppData/Local/Temp/claude/6169d24a44004f16/6ad640af-9407-4ffc-8b7e-42ab2465339f/scratchpad/'
_F = {}
def F(k, s):
    if (k, s) not in _F: _F[(k, s)] = ImageFont.truetype(FONTS.get(k, k), s)
    return _F[(k, s)]

def load(idx):
    return np.asarray(Image.open(W0+'ex_img/'+TASK[idx]['file']).convert('RGBA')).astype(np.float32)/255

def name(idx):
    f = TASK[idx]['file']; return f[6:-4]

def save(idx, img):
    out = np.clip(img*255+0.5, 0, 255).astype(np.uint8)
    os.makedirs(W0+'img_ko', exist_ok=True)
    Image.fromarray(out, 'RGBA').save(W0+'img_ko/%s@%d.png' % (name(idx), idx))
    shutil.copyfile(W0+'ex_img/'+TASK[idx]['file'], W0+'img_ko/%s@%d.orig.png' % (name(idx), idx))
    preview(idx, out)

def preview(idx, out, s=None, bg=(90, 140, 90)):
    o = np.asarray(Image.open(W0+'ex_img/'+TASK[idx]['file']).convert('RGBA'))
    h, w = o.shape[:2]
    if s is None: s = max(1, min(4, 1024//w, 700//(2*h)))
    ims = []
    for a in (o, out):
        im = Image.fromarray(a, 'RGBA'); b = Image.new('RGBA', im.size, bg+(255,)); b.alpha_composite(im)
        ims.append(b.resize((w*s, h*s), Image.NEAREST))
    c = Image.new('RGB', (w*s, 2*h*s+4), (255, 0, 0)); c.paste(ims[0], (0, 0)); c.paste(ims[1], (0, h*s+4))
    c.save(SCR+'r_%d.png' % idx)

def lum(c): return c[..., 0]*0.299+c[..., 1]*0.587+c[..., 2]*0.114

# ---------- erasing ----------
def inpaint(img, mask, iters=None):
    """diffusion fill (premultiplied) of masked pixels"""
    if not mask.any(): return img
    pm = img.copy(); pm[..., :3] *= pm[..., 3:4]
    cur = pm.copy(); cur[mask] = 0
    known = (~mask).astype(np.float32)
    k = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]], np.float32)
    # init by nearest
    idx = ndi.distance_transform_edt(mask, return_distances=False, return_indices=True)
    cur = pm[idx[0], idx[1]].copy()
    D = ndi.distance_transform_edt(mask)
    n = iters or int(min(400, D.max()**2*2+20))
    nk = ndi.convolve(np.ones(mask.shape, np.float32), k, mode='nearest')
    for _ in range(n):
        s = np.stack([ndi.convolve(cur[..., c], k, mode='nearest') for c in range(4)], -1)/nk[..., None]
        cur[mask] = s[mask]
    out = cur; a = out[..., 3:4]
    out[..., :3] = np.where(a > 1e-4, out[..., :3]/np.maximum(a, 1e-6), 0)
    res = img.copy(); res[mask] = out[mask]
    return res

def clear(img, box, val=(0, 0, 0, 0)):
    x0, y0, x1, y1 = box; img[y0:y1+1, x0:x1+1] = val; return img

def bmask(shape, box):
    m = np.zeros(shape[:2], bool); x0, y0, x1, y1 = box; m[y0:y1+1, x0:x1+1] = True; return m

# ---------- text rendering ----------
def text_mask(text, font, h, S=4, sx=1.0, ref='한', spacing=0):
    """high-res mask (S scale). glyph '한' ink height == h px. returns arr, (ref_top offset px in hi-res)"""
    p = max(4, int(h*1.3))
    for _ in range(8):
        f = F(font, p*S); bb = f.getbbox(ref); hh = (bb[3]-bb[1])/S
        q = max(4, int(round(p*h/hh)))
        if q == p: break
        p = q
    f = F(font, p*S)
    gb = f.getbbox(ref)
    if spacing == 0:
        bb = f.getbbox(text)
        im = Image.new('L', (bb[2]-bb[0]+8*S, int((h*2+8)*S)), 0)
        ImageDraw.Draw(im).text((4*S-bb[0], 4*S-gb[1]+int(h*0.3*S)), text, font=f, fill=255)
    else:
        ws = [f.getbbox(c) for c in text]
        tot = sum((b[2]-b[0]) if c != ' ' else f.getlength(' ') for c, b in zip(text, ws)) + spacing*S*(len(text)-1)
        im = Image.new('L', (int(tot)+8*S, int((h*2+8)*S)), 0); d = ImageDraw.Draw(im); x = 4*S
        for c, b in zip(text, ws):
            if c == ' ': x += f.getlength(' ')+spacing*S; continue
            d.text((x-b[0], 4*S-gb[1]+int(h*0.3*S)), c, font=f, fill=255); x += b[2]-b[0]+spacing*S
    a = np.asarray(im, np.float32)/255
    reftop = 4*S+int(h*0.3*S)
    if sx != 1.0:
        a = np.asarray(Image.fromarray((a*255).astype(np.uint8)).resize((max(1, int(round(a.shape[1]*sx))), a.shape[0]), Image.LANCZOS), np.float32)/255
    xs = np.where(a.max(0) > 0.01)[0]
    a = a[:, xs[0]:xs[-1]+1] if len(xs) else a
    return a, reftop

def down(z, S):
    h, w = z.shape[:2]; h2 = -(-h//S)*S; w2 = -(-w//S)*S
    zz = np.zeros((h2, w2)+z.shape[2:], z.dtype); zz[:h, :w] = z
    return zz.reshape(h2//S, S, w2//S, S, *z.shape[2:]).mean((1, 3))

def draw(img, text, box, font='H', fill=(1, 1, 1), grad=None, ol=None, t=0, glow=None, shadow=None,
         align='c', valign='ref', S=4, min_sx=0.6, sx=None, h=None, rot=0, spacing=0, ref='한', gamma=None):
    """box = ink area (x0,y0,x1,y1) for the glyph body (Hangul '한' height = y1-y0+1 unless h given).
    ol = outline color, t = thickness px. glow=(color, solid_px, fade_px, strength). shadow=(color,dx,dy,alpha,blur)"""
    x0, y0, x1, y1 = box
    if rot: bw, bh = y1-y0+1, x1-x0+1
    else: bw, bh = x1-x0+1, y1-y0+1
    hh = h or bh
    while True:
        m, rt = text_mask(text, font, hh, S, 1.0, ref, spacing)
        natw = m.shape[1]/S
        s_ = sx if sx is not None else min(1.0, bw/natw)
        if s_ >= min_sx or hh <= 6: break
        hh -= 1
    if s_ != 1.0:
        m, rt = text_mask(text, font, hh, S, s_, ref, spacing)
    ext = int(np.ceil(max(t, (glow[1]+glow[2]) if glow else 0, (abs(shadow[1])+abs(shadow[2])+shadow[4]*2) if shadow else 0)))+2
    P = ext*S
    M = np.pad(m, P)
    rt += P
    # layers at hi-res
    Hh, Wh = M.shape
    col = np.zeros((Hh, Wh, 3), np.float32)
    if grad is not None:
        # grad: list of (pos 0..1 over ink height, color)
        ys = (np.arange(Hh)-rt)/(hh*S)
        pos = [g[0] for g in grad]; cs = np.array([g[1] for g in grad], np.float32)
        for c in range(3): col[:, :, c] = np.interp(ys, pos, cs[:, c])[:, None]
    else: col[:] = fill
    A = M.copy()
    layers = []
    if shadow is not None:
        sc, dx, dy, sa, sb = shadow
        base = M
        if t > 0:
            Dd = ndi.distance_transform_edt(M < 0.5)/S; base = np.clip(t+0.5-Dd, 0, 1); base = np.maximum(base, M)
        sh = ndi.shift(base, (dy*S, dx*S), order=1)
        if sb: sh = ndi.gaussian_filter(sh, sb*S)
        layers.append((np.array(sc, np.float32), sh*sa))
    if glow is not None:
        gc, gs, gf, gstr = glow
        Dd = ndi.distance_transform_edt(M < 0.5)/S
        ga = np.where(Dd <= gs, 1.0, np.clip(1-(Dd-gs)/max(gf, 1e-3), 0, 1))
        ga = ndi.gaussian_filter(ga, S*0.5)*gstr
        layers.append((np.array(gc, np.float32), ga))
    if t > 0 and ol is not None:
        Dd = ndi.distance_transform_edt(M < 0.5)/S
        O = np.clip(t+0.5-Dd, 0, 1)
        layers.append((np.array(ol, np.float32), O))
    layers.append((col, M))
    # composite hi-res premultiplied
    out = np.zeros((Hh, Wh, 4), np.float32)
    for c, a in layers:
        a = np.clip(a, 0, 1)[..., None]
        cc = c if c.ndim == 3 else np.broadcast_to(c, (Hh, Wh, 3))
        out[..., :3] = cc*a + out[..., :3]*(1-a)
        out[..., 3:4] = a + out[..., 3:4]*(1-a)
    # out[..,:3] is premultiplied
    lo = down(out, S)
    rgb = lo[..., :3]/np.maximum(lo[..., 3:4], 1e-6); alp = lo[..., 3]
    if gamma: alp = alp**gamma
    lay = np.concatenate([rgb, alp[..., None]], -1)
    lh, lw = lay.shape[:2]
    reft = rt/S
    if rot:
        lho = lh
        lay = np.rot90(lay, -1); lh, lw = lay.shape[:2]
        inkw = m.shape[1]/S
        ox = int(round((x0+x1+1)/2 - (lho - reft - hh/2)))
        oy = int(round((y0+y1+1)/2 - ext - inkw/2)) if align == 'c' else int(round(y0-ext))
    else:
        inkw = m.shape[1]/S
        if align == 'c': ox = int(round((x0+x1+1)/2 - inkw/2 - ext))
        elif align == 'l': ox = int(round(x0 - ext))
        else: ox = int(round(x1+1 - inkw - ext))
        if valign == 'c': oy = int(round((y0+y1+1)/2 - hh/2 - reft))
        else: oy = int(round(y0 - reft))
    H, W = img.shape[:2]
    ya, yb = max(0, oy), min(H, oy+lh); xa, xb = max(0, ox), min(W, ox+lw)
    sub = lay[ya-oy:yb-oy, xa-ox:xb-ox]
    dst = img[ya:yb, xa:xb]
    a = sub[..., 3:4]; oa = a+dst[..., 3:4]*(1-a)
    dst[..., :3] = (sub[..., :3]*a+dst[..., :3]*dst[..., 3:4]*(1-a))/np.maximum(oa, 1e-6)
    dst[..., 3:4] = oa
    return img

def sat(img):
    c = img[..., :3]; return c.max(-1)-c.min(-1)

def erase_by(img, box, cond, dil=1, iters=None):
    """cond: bool array for whole image; restricted to box, dilated, inpainted"""
    m = cond & bmask(img.shape, box)
    if dil: m = ndi.binary_dilation(m, iterations=dil) & bmask(img.shape, box)
    return inpaint(img, m, iters)

def nfill(img, fill, known, sig=3.0):
    """normalized-convolution fill: pixels in `fill` replaced by gaussian avg of `known` pixels"""
    w = known.astype(np.float32)
    out = img.copy()
    num = np.stack([ndi.gaussian_filter(img[..., c]*w, sig) for c in range(4)], -1)
    den = ndi.gaussian_filter(w, sig)
    for s in (sig*2, sig*4, sig*8):
        bad = den < 1e-3
        if not bad.any(): break
        n2 = np.stack([ndi.gaussian_filter(img[..., c]*w, s) for c in range(4)], -1); d2 = ndi.gaussian_filter(w, s)
        num[bad] = n2[bad]; den[bad] = d2[bad]
    v = num/np.maximum(den, 1e-6)[..., None]
    out[fill] = v[fill]
    return out
