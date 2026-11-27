from lib import *
img=load(137)
img[0:76,:]=0
img[76:206,:]=0
img[206:240,0:88]=0
K=(0,0,0);Wt=(255,255,255)
img=text(img,'출격',(4,8,123,72),font='H',ink=52,fill=K,outline=Wt,t=2.5,glow=(Wt,2.0,2.5))
for s,box in [('병장의 제단',(10,84,117,106)),('사격장',(28,118,99,143)),('피규어 뽑기',(10,149,117,171)),('보물고',(26,180,85,203)),('장비',(12,212,62,237))]:
    img=text(img,s,box,font='H',ink=box[3]-box[1]-5,fill=Wt,outline=K,t=1.5)
save(137,img)
