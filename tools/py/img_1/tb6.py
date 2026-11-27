from lib import *
K=(0,0,0);Wt=(255,255,255)
img=load(2145)
for y in range(5,29):
    row=img[y,52:121,:3]; L=lum(row); ok=(L>0.75)&(row[:,2]<0.9)&(row[:,0]>0.95)
    if ok.sum()>2: img[y,52:121,:3]=np.median(row[ok],0)
img=text(img,'재대전',(53,5,120,28),font='H',ink=17,fill=(10,0,0))
save(2145,img)
img=load(2165); img[...,:3]=0
img=text(img,'싸움의 기록',(50,4,206,30),font='H',ink=20,fill=Wt)
save(2165,img)
img=load(2632)
for (y0,y1),s in [((10,44),'씨앗 목록'),((62,96),'씨앗 융합'),((114,148),'씨앗 만들기')]:
    img=erase(img,(97,y0+1,207,y1-1),'all',0,0,method='cols')
    img=text(img,s,(97,y0+5,207,y1-5),font='H',ink=18,fill=K,outline=Wt,t=1.6)
save(2632,img)
img=load(2486); img[100:125,30:232,3]=0
img=text(img,'끝내기',(30,103,100,121),font='H',ink=16,fill=Wt)
img=text(img,'다음',(155,103,224,121),font='H',ink=16,fill=Wt)
save(2486,img)
