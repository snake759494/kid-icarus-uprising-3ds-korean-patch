from lib import *
Wt=(255,255,255);D=(40,40,40)
img=load(6563)
for b in [(79,129,141,151),(158,152,196,176),(200,152,221,176),(226,152,251,176)]:
    img[b[1]:b[3]+1,b[0]:b[2]+1]=0
img=text(img,'알림 있음',(80,131,141,149),font='H',ink=14,fill=Wt,outline=D,t=1.2)
for b,s in [((159,154,195,174),'남은'),((201,154,220,174),'분'),((227,154,250,174),'초')]:
    img=text(img,s,b,font='H',ink=15,fill=Wt,outline=D,t=1.5)
save(6563,img)
img=load(6567); img[20:99,186:252]=0
rows=[(23,32,'남음'),(35,45,'획득함'),(49,58,'계'),(60,70,'소지'),(73,83,'전리품'),(85,96,'정화한 수')]
for y0,y1,s in rows:
    img=text(img,s,(186,y0,247,y1),font='H',ink=8,fill=Wt,outline=D,t=1.0,align='r')
save(6567,img)
