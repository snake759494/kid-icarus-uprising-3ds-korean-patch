from lib import *
img=load(32)
T=['파르테나 재림','마왕과 마그나','히드라의 머리','사신의 시선','판도라의 함정','검은 피트','심해에 잠든 신전','하늘을 나는 성전선','결전! 메두사','소원의 씨앗']
for k in range(10):
    ox=0 if k<5 else 128; oy=51*(k%5); n=k+1
    # chapter number+ruby top-left, and ruby above strip: white/black pixels
    for box in [(ox,oy,ox+36,oy+27),(ox+14,oy+20,ox+127,oy+38)]:
        x0,y0,x1,y1=box; y1=min(y1,255)
        reg=img[y0:y1+1,x0:x1+1]; L=lum(reg[...,:3])
        m=np.zeros(img.shape[:2],bool); m[y0:y1+1,x0:x1+1]=(L>0.72)|(L<0.18)
        lab,nl=ndi.label(ndi.binary_dilation(m,iterations=1))
        # keep components containing both white and black (text with outline)
        keep=np.zeros_like(m)
        for i in range(1,nl+1):
            c=lab==i; w=(c&(lum(img[...,:3])>0.8)).sum(); b=(c&(lum(img[...,:3])<0.13)).sum()
            if w>=2 and b>=1: keep|=c
        keep=ndi.binary_dilation(keep,iterations=1); cl=np.zeros_like(keep); cl[y0:min(y1,oy+38)+1,x0:x1+1]=1
        img=diffuse(img,keep&cl)
    # strip
    sy0,sy1=oy+39,min(oy+50,255)
    img[sy0:sy1+1,ox:ox+128,:3]=np.minimum(img[sy0:sy1+1,ox:ox+128,:3],0.0)
    img=text(img,T[k],(ox+4,sy0+1,ox+123,sy1-1),font='B',ink=8,fill=(225,225,225))
    img=text(img,f'{n}장',(ox+2,oy+11,ox+34,oy+25),font='H',ink=11,fill=(255,255,255),outline=(0,0,0),t=1.3,align='l')
img=erase(img,(100,130,124,140),"bright",0.55,1)
save(32,img)
