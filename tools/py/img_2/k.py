import json,os,shutil,numpy as np
from scipy import ndimage as ndi
from PIL import Image,ImageDraw,ImageFont
R='D:/3ds/키드이카루스_파르테나의거울/'
W=R+'_work/'
FN={'H':R+'NanumSquareNeo-eHv.ttf','EB':R+'NanumSquareNeo-dEb.ttf','B':R+'NanumSquareNeo-cBd.ttf','R':R+'NanumSquareNeo-bRg.ttf','M':R+'SeoulHangangEB.ttf',
    'G':W+'tools/galmuri/Galmuri11-Bold.ttf','G9':W+'tools/galmuri/Galmuri9.ttf','G7':W+'tools/galmuri/Galmuri7.ttf'}
TASK={t['index']:t for t in json.load(open(W+'tr/img_task_2.json',encoding='utf8'))}
PV='C:/Users/Jay/AppData/Local/Temp/claude/6169d24a44004f16/6ad640af-9407-4ffc-8b7e-42ab2465339f/scratchpad/p/'
def load(i):
    return np.asarray(Image.open(W+'ex_img/'+TASK[i]['file']).convert('RGBA'),np.float32)/255
def name(i):
    f=TASK[i]['file']; return f.split('_',1)[1][:-4]
def save(i,img):
    os.makedirs(W+'img_ko',exist_ok=True)
    o=W+'img_ko/%s@%d'%(name(i),i)
    a=np.clip(img*255+.5,0,255).astype(np.uint8)
    assert a.shape[:2]==load(i).shape[:2]
    Image.fromarray(a,'RGBA').save(o+'.png')
    shutil.copyfile(W+'ex_img/'+TASK[i]['file'],o+'.orig.png')
def prev(img,tag,s=3,bg=(90,120,90),orig=None):
    ims=[img] if orig is None else [orig,img]
    out=[]
    for m in ims:
        h,w=m.shape[:2]; b=np.ones((h,w,3),np.float32)*np.array(bg)/255
        c=m[...,:3]*m[...,3:4]+b*(1-m[...,3:4])
        out.append(Image.fromarray((c*255).astype(np.uint8)).resize((w*s,h*s),Image.NEAREST))
    H=sum(o.size[1]+4 for o in out); C=Image.new('RGB',(out[0].size[0],H),(255,0,255)); y=0
    for o in out: C.paste(o,(0,y)); y+=o.size[1]+4
    C.save(PV+tag+'.png')
def lum(c): return c[...,0]*.299+c[...,1]*.587+c[...,2]*.114
def inpaint(img,mask,smooth=True):
    if not mask.any(): return img
    idx=ndi.distance_transform_edt(mask,return_distances=False,return_indices=True)
    out=img[idx[0],idx[1]].copy()
    if smooth:
        for _ in range(2):
            sm=np.stack([ndi.uniform_filter(out[...,c],5) for c in range(4)],-1)
            out[mask]=sm[mask]
    return out
def diffuse(img,mask,iters=300):
    pm=img.copy(); pm[...,:3]*=pm[...,3:4]
    cur=inpaint(pm,mask,False)
    k=np.array([[0,1,0],[1,0,1],[0,1,0]],np.float32)/4
    for _ in range(iters):
        s=np.stack([ndi.convolve(cur[...,c],k,mode='nearest') for c in range(4)],-1)
        cur[mask]=s[mask]
    a=np.maximum(cur[...,3:4],1e-6); cur[...,:3]=np.where(cur[...,3:4]>1e-4,cur[...,:3]/a,0)
    return np.clip(cur,0,1)
def boxmask(shape,boxes):
    m=np.zeros(shape[:2],bool)
    for x0,y0,x1,y1 in boxes: m[y0:y1+1,x0:x1+1]=True
    return m
def selmask(img,box,fn,dil=1):
    m=np.zeros(img.shape[:2],bool); x0,y0,x1,y1=box
    m[y0:y1+1,x0:x1+1]=fn(img[y0:y1+1,x0:x1+1])
    if dil: m=ndi.binary_dilation(m,iterations=dil)
    return m
_F={}
def font(k,s):
    if (k,s) not in _F: _F[(k,s)]=ImageFont.truetype(FN.get(k,k),s)
    return _F[(k,s)]
def text(txt,fk='H',ink=10,fill=(1,1,1),outline=None,t=0,shadow=None,maxw=None,cond=0.6,S=4,sx=1.0,spacing=0):
    """returns RGBA float layer (tight + pad), and ref y offset of ink top. ink=height of '한' in px.
    fill: rgb tuple or function(yfrac)->rgb. outline: rgb, t: width px. shadow: (dx,dy,rgb,alpha,blur)"""
    p=max(4,int(ink*1.4))
    for _ in range(8):
        bb=font(fk,p*S).getbbox('한'); h=(bb[3]-bb[1])/S
        q=max(4,int(round(p*ink/h)))
        if q==p: break
        p=q
    f=font(fk,p*S); gb=f.getbbox('한')
    # render char by char for spacing
    chars=list(txt); xs=[]; x=0
    for ch in chars:
        xs.append(x); x+=f.getlength(ch)+spacing*S
    tw=x-spacing*S
    pad=int(np.ceil(t))+3+(int(abs(shadow[0])+abs(shadow[1])+shadow[4]*2+1) if shadow else 0)
    bbt=f.getbbox(txt)
    Hh=int((bbt[3]-gb[1])/S+2*pad+4)*S; Wd=int(tw+2*pad*S+8*S)
    im=Image.new('L',(Wd,Hh),0); d=ImageDraw.Draw(im)
    for ch,xx in zip(chars,xs): d.text((pad*S+xx,pad*S-gb[1]),ch,font=f,fill=255)
    hi=np.asarray(im,np.float32)/255
    cols=np.where(hi.max(0)>0)[0]; x0=max(0,cols[0]-pad*S); x1=cols[-1]+pad*S
    hi=hi[:,x0:x1+1]
    inkw=(cols[-1]-cols[0]+1)/S
    s=sx
    if maxw is not None:
        s=min(s,(maxw)/(inkw+2*t))
        s=max(s,cond)
    if s!=1.0:
        nw=max(S,int(round(hi.shape[1]*s/S))*S)
        hi=np.asarray(Image.fromarray((hi*255).astype(np.uint8)).resize((nw,hi.shape[0]),Image.LANCZOS),np.float32)/255
    h2=hi.shape[0]//S*S; w2=hi.shape[1]//S*S; hi=hi[:h2,:w2]
    dn=lambda z:z.reshape(h2//S,S,w2//S,S).mean((1,3))
    M=dn(hi); h,w=M.shape
    yy=(np.arange(h)-pad)/max(1,ink)
    if callable(fill): FC=np.stack([np.array(fill(v),np.float32) for v in yy])[:,None,:]*np.ones((1,w,1),np.float32)
    else: FC=np.ones((h,w,3),np.float32)*np.array(fill,np.float32)
    A=M; C=FC
    if outline is not None and t>0:
        D=ndi.distance_transform_edt(hi<0.5)/S
        O=dn(np.clip(t+0.5-D,0,1)); A=np.maximum(O,M)
        C=FC*M[...,None]+np.array(outline,np.float32)*(1-M[...,None])
    L=np.concatenate([C,A[...,None]],-1)
    if shadow:
        dx,dy,sc,sa,bl=shadow
        sh=ndi.shift(A,(dy,dx),order=1)
        if bl: sh=ndi.gaussian_filter(sh,bl)
        SL=np.concatenate([np.ones((h,w,3))*np.array(sc,np.float32),(sh*sa)[...,None]],-1).astype(np.float32)
        L=over(SL,L)
    return L,pad
def over(dst,src):
    a=src[...,3:4]; oa=a+dst[...,3:4]*(1-a)
    rgb=(src[...,:3]*a+dst[...,:3]*dst[...,3:4]*(1-a))/np.maximum(oa,1e-6)
    return np.concatenate([rgb,oa],-1)
def bbox(L,thr=0.05):
    ys,xs=np.where(L[...,3]>thr); return xs.min(),ys.min(),xs.max(),ys.max()
def place(img,L,pad,x,y,anchor='c',clip=None):
    """x: center (anchor c) / left (l) / right (r) of ink bbox; y: top of '한' ink."""
    bx0,by0,bx1,by1=bbox(L)
    if anchor=='c': ox=int(round(x-(bx0+bx1+1)/2))
    elif anchor=='l': ox=x-bx0
    else: ox=x-bx1
    oy=y-pad
    out=img.copy(); H,Wd=img.shape[:2]; h,w=L.shape[:2]
    X0=max(0,ox); Y0=max(0,oy); X1=min(Wd,ox+w); Y1=min(H,oy+h)
    if clip: X0=max(X0,clip[0]); Y0=max(Y0,clip[1]); X1=min(X1,clip[2]+1); Y1=min(Y1,clip[3]+1)
    if X1>X0 and Y1>Y0:
        out[Y0:Y1,X0:X1]=over(out[Y0:Y1,X0:X1],L[Y0-oy:Y1-oy,X0-ox:X1-ox])
    return out
def inkbox(img,box,fn):
    x0,y0,x1,y1=box; m=fn(img[y0:y1+1,x0:x1+1]); ys,xs=np.where(m)
    return x0+xs.min(),y0+ys.min(),x0+xs.max(),y0+ys.max()
def grid(img,box,tag,s=4,bg=(90,120,90)):
    x0,y0,x1,y1=box; r=img[y0:y1+1,x0:x1+1]
    h,w=r.shape[:2]; b=np.ones((h,w,3))*np.array(bg)/255
    c=(r[...,:3]*r[...,3:4]+b*(1-r[...,3:4]))
    im=Image.fromarray((c*255).astype(np.uint8)).resize((w*s,h*s),Image.NEAREST); d=ImageDraw.Draw(im)
    for x in range((x0+9)//10*10,x1+1,10): d.line([((x-x0)*s,0),((x-x0)*s,h*s)],fill=(255,0,0) if x%50==0 else (0,160,255))
    for y in range((y0+9)//10*10,y1+1,10): d.line([(0,(y-y0)*s),(w*s,(y-y0)*s)],fill=(255,0,0) if y%50==0 else (0,160,255))
    im.save(PV+tag+'.png')
DARK=lambda th=0.45:(lambda r:lum(r[...,:3])<th)
BRIGHT=lambda th=0.6:(lambda r:(lum(r[...,:3])>th)&(r[...,3]>0.2))
def erase(img,boxes,fn,dil=1,iters=300,clipbox=True):
    m=np.zeros(img.shape[:2],bool)
    for b in boxes:
        mm=selmask(img,b,fn,dil)
        if clipbox: mm&=boxmask(img.shape,[b])
        m|=mm
    return diffuse(img,m,iters)
def put(img,s,x,y,anchor='c',fk='H',ink=10,rot=0,**kw):
    L,p=text(s,fk,ink=ink,**kw)
    if rot:
        L=np.rot90(L,k=rot).copy(); 
        # rotated: x,y = center of ink box
        bx0,by0,bx1,by1=bbox(L); ox=int(round(x-(bx0+bx1+1)/2)); oy=int(round(y-(by0+by1+1)/2))
        out=img.copy(); h,w=L.shape[:2]
        H,Wd=img.shape[:2]; X0=max(0,ox);Y0=max(0,oy);X1=min(Wd,ox+w);Y1=min(H,oy+h)
        out[Y0:Y1,X0:X1]=over(out[Y0:Y1,X0:X1],L[Y0-oy:Y1-oy,X0-ox:X1-ox]); return out
    return place(img,L,p,x,y,anchor)
def outlined_mask(img,box,wth=0.85,dil=1,amin=0.3):
    """mask of text drawn as dark fill enclosed by light outline: fill holes of light-pixel mask"""
    x0,y0,x1,y1=box; r=img[y0:y1+1,x0:x1+1]
    Wm=(r[...,:3].min(-1)>wth)&(r[...,3]>amin)
    F=ndi.binary_fill_holes(Wm)
    m=np.zeros(img.shape[:2],bool); m[y0:y1+1,x0:x1+1]=F
    if dil: m=ndi.binary_dilation(m,iterations=dil)
    return m
def colfill(img,mask,box,axis=0):
    """fill masked pixels inside box by linear interpolation along columns (axis=0) or rows (axis=1) using unmasked pixels inside box"""
    x0,y0,x1,y1=box; out=img.copy()
    sub=out[y0:y1+1,x0:x1+1]; mk=mask[y0:y1+1,x0:x1+1]
    if axis==1: sub=sub.transpose(1,0,2); mk=mk.T
    for j in range(sub.shape[1]):
        k=~mk[:,j]
        if k.all() or not k.any(): continue
        idx=np.arange(sub.shape[0])
        for c in range(4): sub[:,j,c]=np.interp(idx,idx[k],sub[k,j,c])
    if axis==1: sub=sub.transpose(1,0,2)
    out[y0:y1+1,x0:x1+1]=sub
    return out
def erase2(img,boxes,fn,dil=2,axis=0,smooth=1):
    o=img
    for b in boxes:
        m=selmask(o,b,fn,dil)&boxmask(o.shape,[b])
        x0,y0,x1,y1=b
        full=np.zeros_like(m)
        sub=m[y0:y1+1,x0:x1+1]
        if axis==0: full[y0:y1+1,x0:x1+1]=sub.all(0)[None,:]&sub
        else: full[y0:y1+1,x0:x1+1]=sub.all(1)[:,None]&sub
        o=colfill(o,m&~full,b,axis)
        o=colfill(o,full,b,1-axis)
        if smooth:
            sm=np.stack([ndi.uniform_filter(o[...,c],(1,3) if axis==0 else (3,1)) for c in range(4)],-1)
            o=np.where(m[...,None],sm,o)
    return o
