from lib import *
K=(0,0,0);Wt=(255,255,255)
img=load(1467)
LB=lum(img[...,:3])<0.2; lb,_=ndi.label(LB); sz=np.bincount(lb.ravel()); RIM=(sz[lb]>800)&LB
for box,s in [((12,70,116,101),'친구와'),((144,70,238,101),'누군가와')]:
    x0,y0,x1,y1=box; reg=img[y0:y1+1,x0:x1+1]; L=lum(reg[...,:3]); sat=reg[...,:3].max(-1)-reg[...,:3].min(-1)
    m=np.zeros(img.shape[:2],bool); m[y0:y1+1,x0:x1+1]=((L>0.8)&(sat<0.25))|(L<0.2)
    m&=~RIM; m=ndi.binary_closing(m,iterations=1); m=ndi.binary_dilation(m,iterations=1)&~RIM
    cl=np.zeros_like(m); cl[y0:y1+1,x0:x1+1]=1
    img=diffuse(img,m&cl)
    img=text(img,s,(x0+2,y0+3,x1-2,y1-3),font='H',ink=18,fill=Wt,outline=K,t=1.6)
save(1467,img)
img=load(1481); img[...,:3]=0
for y0,s in [(5,'누군가와'),(39,'옆 사람과'),(69,'친구와')]:
    img=text(img,s,(40,y0,215,y0+26),font='H',ink=22,fill=Wt)
save(1481,img)
