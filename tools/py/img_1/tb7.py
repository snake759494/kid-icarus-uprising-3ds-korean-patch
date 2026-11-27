from lib import *
K=(0,0,0);Wt=(255,255,255)
img=load(3673); img[92:128,:]=0
img=text(img,'현재 완성도',(2,96,125,127),font='H',ink=22,fill=(10,45,5),outline=Wt,t=1.6,outer=((10,45,5),0.9))
save(3673,img)
for i,s in [(3895,'거의 무적'),(3899,'도전적'),(3903,'최대최강!!')]:
    img=load(i); img[...,:3]=0
    img=text(img,s,(14,5,113,29),font='H',ink=18,fill=Wt)
    save(i,img)
img=load(4145)
reg=img[12:56,50:127,:3]; m=np.zeros(img.shape[:2],bool); m[12:56,50:127]=(reg.max(-1)-reg.min(-1))>0.25
m=ndi.binary_dilation(m,iterations=1); m[:, :50]=0; m[:,127:]=0; m[:12]=0; m[56:]=0
img[m,:3]=0
img=text(img,'싸우자!',(52,20,125,51),font='H',ink=22,fill=(255,160,15),grad=((255,215,60),(250,150,10)))
save(4145,img)
