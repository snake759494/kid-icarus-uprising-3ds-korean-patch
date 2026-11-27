import json,shutil,os
import numpy as np
from scipy import ndimage as ndi
from PIL import Image,ImageDraw,ImageFont
W0='D:/3ds/키드이카루스_파르테나의거울/_work/'
R0='D:/3ds/키드이카루스_파르테나의거울/'
FONTS={'H':R0+'NanumSquareNeo-eHv.ttf','EB':R0+'NanumSquareNeo-dEb.ttf','B':R0+'NanumSquareNeo-cBd.ttf','R':R0+'NanumSquareNeo-bRg.ttf','M':R0+'SeoulHangangEB.ttf',
 'G':W0+'tools/galmuri/Galmuri11-Bold.ttf','G9':W0+'tools/galmuri/Galmuri9.ttf','G7':W0+'tools/galmuri/Galmuri7.ttf'}
TASK={t['index']:t for t in json.load(open(W0+'tr/img_task_1.json',encoding='utf8'))}
def name(i): f=TASK[i]['file']; return f.split('_',1)[1][:-4]
def load(i): return np.asarray(Image.open(W0+'ex_img/'+TASK[i]['file']).convert('RGBA'),np.float32)/255
def save(i,img,prev=True):
    os.makedirs(W0+'img_ko',exist_ok=True)
    n=name(i); u=np.clip(img*255+0.5,0,255).astype(np.uint8)
    Image.fromarray(u,'RGBA').save(W0+f'img_ko/{n}@{i}.png')
    shutil.copyfile(W0+'ex_img/'+TASK[i]['file'],W0+f'img_ko/{n}@{i}.orig.png')
    if prev: Image.fromarray(u,'RGBA').save(W0+f'scripts/img_1/pv/r{i}.png')
def lum(c): return c[...,0]*0.299+c[...,1]*0.587+c[...,2]*0.114
def diffuse(img,mask,iters=300):
    pm=img.copy(); pm[...,:3]*=pm[...,3:4]
    w=(~mask).astype(np.float32); cur=pm*w[...,None]
    for _ in range(iters):
        s=np.stack([ndi.uniform_filter(cur[...,c]*w,3,mode='nearest') for c in range(4)],-1)
        n=ndi.uniform_filter(w,3,mode='nearest')
        nw=np.where(mask&(n>0),1.0,w)
        cur=np.where((mask&(n>0))[...,None],s/np.maximum(n,1e-6)[...,None],cur)
        if iters and (nw==w).all() and _>60: pass
        w=nw
    out=cur.copy(); a=out[...,3:4]; out[...,:3]=np.where(a>1e-4,out[...,:3]/np.maximum(a,1e-6),0)
    return out
def selmask(img,box,sel='bright',thr=0.6,dil=1,amin=0.3):
    H,W=img.shape[:2]; x0,y0,x1,y1=box; m=np.zeros((H,W),bool)
    reg=img[y0:y1+1,x0:x1+1]; L=lum(reg[...,:3])
    if sel=='bright': s=L>thr
    elif sel=='dark': s=L<thr
    elif sel=='all': s=np.ones_like(L,bool)
    elif sel=='alpha': s=reg[...,3]>thr
    if sel!='alpha' and sel!='all': s&=reg[...,3]>amin
    m[y0:y1+1,x0:x1+1]=s
    if dil: m=ndi.binary_dilation(m,iterations=dil)
    cl=np.zeros_like(m); cl[y0:y1+1,x0:x1+1]=True
    return m&cl
def erase(img,box,sel='bright',thr=0.6,dil=1,method='diff',color=None,amin=0.3,mask=None):
    m=selmask(img,box,sel,thr,dil,amin) if mask is None else mask
    if method=='diff': return diffuse(img,m)
    if method=='color': o=img.copy(); o[m]=np.array(color,np.float32)/255 if max(color)>1 else color; return o
    if method=='clear': o=img.copy(); o[m]=0; return o
    if method=='rows':  # per-row interpolation between left/right unmasked
        o=img.copy()
        for y in range(img.shape[0]):
            xs=np.where(m[y])[0]
            if len(xs)==0: continue
            k=np.where(~m[y])[0]
            for c in range(4): o[y,xs,c]=np.interp(xs,k,img[y,k,c])
        return o
    if method=='cols':
        o=img.copy()
        for x in range(img.shape[1]):
            ys=np.where(m[:,x])[0]
            if len(ys)==0: continue
            k=np.where(~m[:,x])[0]
            for c in range(4): o[ys,x,c]=np.interp(ys,k,img[k,x,c])
        return o
def C(c): return np.array(c,np.float32)/255 if (np.max(c)>1) else np.array(c,np.float32)
def over(dst,src):
    a=src[...,3:4]; outa=a+dst[...,3:4]*(1-a)
    rgb=(src[...,:3]*a+dst[...,:3]*dst[...,3:4]*(1-a))/np.maximum(outa,1e-6)
    return np.concatenate([rgb,outa],-1)
def text(img,s,box,font='H',ink=None,fill=(255,255,255),outline=None,t=0,align='c',valign='c',
         cmin=0.6,S=4,shadow=None,grad=None,ref='한',track=0,soft=0.5,outer=None,glow=None):
    """box=(x0,y0,x1,y1) area for ink incl outline. ink=glyph height of ref char (default box h-2t)."""
    H,W=img.shape[:2]; x0,y0,x1,y1=box; bw=x1-x0+1; bh=y1-y0+1
    ink=ink or (bh-2*t); ttf=FONTS[font]
    p=max(4,int(ink*1.2))
    for _ in range(8):
        f=ImageFont.truetype(ttf,p*S); g=f.getbbox(ref); h=(g[3]-g[1])/S
        q=max(4,int(round(p*ink/h)))
        if q==p: break
        p=q
    maxw=bw-2*t
    while True:
        f=ImageFont.truetype(ttf,p*S); g=f.getbbox(ref)
        tw=sum(f.getlength(ch) for ch in s)/S+track*(len(s)-1) if track else f.getlength(s)/S
        bb=f.getbbox(s); tw=max(tw,(bb[2]-bb[0])/S) if not track else tw
        if tw*cmin<=maxw or p<=4: break
        p-=1
    pad=int(np.ceil(t))+3
    hh=int(np.ceil((g[3]-g[1])/S))+2*pad+int(p*0.6)
    im=Image.new('L',(int(tw*S)+2*pad*S+8*S,hh*S),0); d=ImageDraw.Draw(im)
    x=pad*S-bb[0]
    if track:
        for ch in s: d.text((x,pad*S-g[1]),ch,font=f,fill=255); x+=f.getlength(ch)+track*S
    else: d.text((x,pad*S-g[1]),s,font=f,fill=255)
    sx=min(1.0,maxw/tw)
    nw=max(S,int(round(im.size[0]*sx/S))*S)
    im=im.resize((nw,im.size[1]),Image.LANCZOS)
    hi=np.asarray(im,np.float32)/255
    def down(z):
        h,w=z.shape; return z[:h//S*S,:w//S*S].reshape(h//S,S,w//S,S).mean((1,3))
    M=down(hi)
    if t>0:
        D=ndi.distance_transform_edt(hi<0.5)/S
        A=np.maximum(down(np.clip(t+soft-D,0,1)),M)
    else: A=M
    A0=A
    if outer:
        D=ndi.distance_transform_edt(hi<0.5)/S
        A2=np.maximum(down(np.clip(t+outer[1]+soft-D,0,1)),A)
        A=A2
    if glow:
        A3=np.clip(ndi.gaussian_filter(A,glow[1])*glow[2],0,1); A3=np.maximum(A3,A); A=A3
    ys=np.where(A.max(1)>0.02)[0]; xs=np.where(A.max(0)>0.02)[0]
    A=A[:,xs[0]:xs[-1]+1]; M=M[:,xs[0]:xs[-1]+1]; A0=A0[:,xs[0]:xs[-1]+1]
    gw=A.shape[1]
    ox={'l':x0,'r':x1+1-gw,'c':int(round((x0+x1+1-gw)/2))}[align]
    # vertical: ref glyph top at pad-t
    top=pad-t; refh=(g[3]-g[1])/S+2*t
    if valign=='c': oy=int(round((y0+y1+1)/2-refh/2-top))
    elif valign=='t': oy=int(round(y0-top))
    else: oy=int(round(y1+1-refh-top))
    hh,ww=A.shape
    col=np.zeros((hh,ww,3),np.float32)+C(fill)
    if grad is not None:  # grad=(topcolor,bottomcolor) over ref glyph
        a=np.clip((np.arange(hh)-pad)/max(1,(g[3]-g[1])/S),0,1)[:,None,None]
        col=C(grad[0])*(1-a)+C(grad[1])*a+np.zeros((hh,ww,3))
    if t>0: col=col*M[...,None]+C(outline)*(1-M[...,None])
    if outer: col=col*A0[...,None]+C(outer[0])*(1-A0[...,None])
    if glow: col=col*A0[...,None]+C(glow[0])*(1-A0[...,None])
    lay=np.zeros((H,W,4),np.float32)
    def put(lay,col,A,ox,oy):
        for r in range(hh):
            Y=oy+r
            if not 0<=Y<H: continue
            a0=max(0,ox); a1=min(W,ox+ww)
            if a1<=a0: continue
            lay[Y,a0:a1,:3]=col[r,a0-ox:a1-ox]; lay[Y,a0:a1,3]=np.maximum(lay[Y,a0:a1,3],A[r,a0-ox:a1-ox])
    if shadow:
        sl=np.zeros((H,W,4),np.float32); put(sl,np.zeros_like(col)+C(shadow[2]),A,ox+shadow[0],oy+shadow[1])
        if len(shadow)>3: sl[...,3]*=shadow[3]
        img=over(img,sl)
    put(lay,col,A,ox,oy)
    return over(img,lay)
