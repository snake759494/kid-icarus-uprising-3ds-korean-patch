from lib import *
K=(0,0,0);Wt=(255,255,255)
img=load(1103)
def blk(b): img[b[1]:b[3]+1,b[0]:b[2]+1,:3]=0
blk((24,140,160,160)); img=text(img,'사운드 테스트로',(25,142,156,159),font='EB',ink=13,fill=Wt,align='l')
blk((197,397,211,411)); img=text(img,'소',(197,398,211,410),font='EB',ink=10,fill=Wt)
blk((235,397,251,411)); img=text(img,'대',(236,398,251,410),font='EB',ink=10,fill=Wt)
blk((194,412,255,445)); img=text(img,'음악',(196,418,253,441),font='H',ink=19,fill=Wt)
blk((194,446,255,476)); img=text(img,'목소리',(195,452,254,475),font='H',ink=19,fill=Wt)
blk((194,478,255,511)); img=text(img,'효과음',(195,486,254,508),font='H',ink=19,fill=Wt)
save(1103,img)
img=load(1119)
def blk(b): img[b[1]:b[3]+1,b[0]:b[2]+1,:3]=0
blk((70,4,170,36)); img=text(img,'이름',(76,8,166,34),font='H',ink=22,fill=Wt)
blk((8,52,46,71)); img=text(img,'가나다',(9,55,45,71),font='EB',ink=13,fill=Wt)
blk((74,44,124,82)); img=text(img,'자막',(74,52,124,80),font='H',ink=22,fill=Wt)
blk((40,98,170,121)); img=text(img,'숨김 옵션',(42,101,168,118),font='EB',ink=15,fill=Wt,align='l')
save(1119,img)
img=load(1139); img[0:33,:,:3]=0
img=text(img,'숨김 옵션',(2,2,125,29),font='H',ink=24,fill=Wt)
save(1139,img)
img=load(1154); img[...,:3]=0
img=text(img,'상하좌우 반전',(2,1,125,14),font='EB',ink=11,fill=Wt)
save(1154,img)
