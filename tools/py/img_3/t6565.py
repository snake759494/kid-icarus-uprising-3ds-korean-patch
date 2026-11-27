import k3
c=lambda *v:tuple(x/255 for x in v)
i=6565; img=k3.load(i)
for b in [(18,26,97,255),(135,26,212,54),(188,151,245,176),(44,0,155,28)]: k3.clear(img,b)
O=c(253,97,0)
k3.draw(img,'전투 결과',(46,11,152,27),font='EB',fill=c(166,191,255))
rows=[('거의 무적',39),('산책',64),('표준',89),('강함',114),('도전적',139),('뜨거움',164),('지옥급',189),('승천 필연',214),('최대최강',239)]
for t,y in rows: k3.draw(img,t,(19,y+1,95,y+14),font='EB',fill=O)
k3.draw(img,'전무후무',(137,40,210,53),font='EB',fill=O)
k3.draw(img,'진심도',(190,161,244,173),font='EB',fill=O)
k3.save(i,img)
