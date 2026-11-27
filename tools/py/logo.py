import numpy as np,glob,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy import ndimage as ndi
src=np.array(Image.open(glob.glob('ex_img/00005_*')[0]).convert('RGBA'))
H,W=src.shape[:2]; yy,xx=np.mgrid[:H,:W]
keep=((yy<58)&(xx>=228))|((xx>=310)&(yy<100))|(xx>=345)
area=(xx<345)&(yy<170)
out=src.copy(); clr=area&~keep
out[clr]=[255,255,255,0]
def text_mask(txt,font,size,box,skew=0.0,track=0):
    x0,y0,x1,y1=box; S=4
    f=ImageFont.truetype(font,size*S)
    # 글자별 렌더(자간)
    ws=[f.getlength(c) for c in txt]; tw=sum(ws)+track*S*(len(txt)-1)
    bb=f.getbbox('가'); th=bb[3]-bb[1]
    im=Image.new('L',(int(tw)+40*S,th+40*S),0); d=ImageDraw.Draw(im); x=20*S
    for c,w in zip(txt,ws): d.text((x,20*S-bb[1]),c,font=f,fill=255); x+=w+track*S
    if skew: im=im.transform(im.size,Image.AFFINE,(1,skew,-skew*im.size[1]/2,0,1,0),Image.BICUBIC)
    a=np.array(im); ys,xs=np.where(a>0); a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]
    im=Image.fromarray(a).resize((x1-x0,y1-y0),Image.LANCZOS)
    m=np.zeros((H,W),np.float32); m[y0:y1,x0:x1]=np.array(im)/255; return m
def stamp(out,m,t):
    hard=m>0.5
    d=ndi.distance_transform_edt(~hard)
    ol=np.clip(t+0.5-d,0,1)
    A=np.maximum(ol,m); L=m  # fill white, outline black
    a0=out[...,3]/255.0; l0=out[...,0]/255.0
    na=A+a0*(1-A); nl=(L*1+l0*a0*(1-A))/np.maximum(na,1e-6)
    # 텍스트 위: fill L=1 where m, outline L=0
    nl=np.where(A>0, (m*1.0 + 0*(A-m) + l0*a0*(1-A))/np.maximum(na,1e-6), l0)
    q=lambda v:np.clip(np.round(v*15),0,15)*17
    out[...,0]=out[...,1]=out[...,2]=np.where(A>0,q(nl),out[...,0]); out[...,3]=np.where(A>0,q(na),out[...,3])
F1=sys.argv[1] if len(sys.argv)>1 else '../SeoulHangangEB.ttf'
m1=text_mask('파르테나의 거울',F1,90,(6,60,318,150),skew=0.2,track=-6)
m2=text_mask('신·광신화','../NanumSquareNeo-eHv.ttf',40,(110,22,232,52),track=2)
stamp(out,m2,3); stamp(out,m1,4)
Image.fromarray(out).save('img_ko/MenShowTop0000.png'); Image.fromarray(src).save('img_ko/MenShowTop0000.orig.png')
v=Image.new('RGBA',(W,H),(40,40,120,255)); 
col=out.copy().astype(float); g=np.linspace(1,0.3,H)[:,None]
col[...,0]=np.where(out[...,0]>128,255,30); col[...,1]=np.where(out[...,0]>128,200*g+55,20); col[...,2]=np.where(out[...,0]>128,40,10)
v.alpha_composite(Image.fromarray(col.astype(np.uint8))); v.save('_view/logo_ko.png')
