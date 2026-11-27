from lib import *
K=(0,0,0);Wt=(255,255,255)
img=load(643); img[:]=0
img=text(img,'신기',(8,6,119,60),font='H',ink=44,fill=K,outline=Wt,t=2.2,glow=(Wt,1.8,2.5))
img=text(img,'기적',(8,70,119,124),font='H',ink=44,fill=K,outline=Wt,t=2.2,glow=(Wt,1.8,2.5))
save(643,img)
img=load(732); img[...,:3]=0
img=text(img,'컬렉션',(60,3,204,28),font='EB',ink=21,fill=Wt)
save(732,img)
img=load(755); img[:,0:110]=0
img=text(img,'장비 중!',(18,0,100,15),font='H',ink=12,fill=K,outline=Wt,t=1.2,soft=0.3)
save(755,img)
img=load(1092); img[0:33,:,:3]=0
img=text(img,'버튼 배치',(2,2,125,31),font='H',ink=26,fill=Wt)
save(1092,img)
