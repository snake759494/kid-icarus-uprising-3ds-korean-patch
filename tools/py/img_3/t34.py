import k3,numpy as np
c=lambda *v:tuple(x/255 for x in v)
i=34; img=k3.load(i); H,W=img.shape[:2]
yy=np.arange(H)[:,None]*np.ones((1,W))
def fillbox(img,b,known=None,sig=2.5):
    m=k3.bmask(img.shape,b); kn=~m if known is None else (~m&known)
    return k3.nfill(img,m,kn,sig)
titles=['혼돈의 틈새','불타 버린 날개','결전! 하데스','세 가지 시련','싸움에 종지부를']
for k,t in enumerate(titles):
    oy=51*k
    img=fillbox(img,(17,oy,35,oy+23),(yy<oy+38)&(yy>=oy))
    img=fillbox(img,(18,oy+32,112,oy+38),(yy<oy+39)&(yy>=oy))
    img[oy+40:oy+50,1:127]=(0,0,0,1)
    k3.draw(img,'장',(19,oy+10,33,oy+22),font='H',fill=(1,1,1),ol=c(30,30,30),t=1.2)
    k3.draw(img,t,(4,oy+41,124,oy+49),font='EB',fill=c(215,210,195),ol=c(20,20,20),t=1)
img=fillbox(img,(138,52,252,71),None,3)
k3.draw(img,'보스 배틀',(142,54,248,69),font='H',fill=c(225,215,190),ol=c(30,30,20),t=1.3)
k3.save(i,img)
