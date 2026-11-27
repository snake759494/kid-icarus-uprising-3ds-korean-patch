from k import *
a=load(6564); o=a.copy()
o[0:48,41:215]=0; o[48:96,41:215]=0
o=put(o,'빛 팀 승리',128,14,ink=25,maxw=170,fill=(1,1,1),outline=(0,0,0),t=2)
o=put(o,'어둠 팀 승리',128,62,ink=25,maxw=170,fill=(0,0,0),outline=(0,0,0),t=3.5)
o=put(o,'어둠 팀 승리',128,62,ink=25,maxw=170,fill=(0,0,0),outline=(1,1,1),t=2)
save(6564,o); grid(o,(0,0,255,99),'r6564',3)
