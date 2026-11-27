import k3,numpy as np
W=(1,1,1); BK=(0,0,0,1)
def job(i,clears,draws):
    img=k3.load(i)
    for b in clears: k3.clear(img,b,BK)
    for d in draws:
        txt,box=d[0],d[1]; kw=d[2] if len(d)>2 else {}
        k3.draw(img,txt,box,**kw)
    k3.save(i,img)
job(711,[(0,0,255,31)],[('다같이',(20,4,235,27),dict(font='EB',fill=W))])
job(745,[(0,0,127,32)],[('옵션',(2,6,125,30),dict(font='M',fill=W))])
job(1066,[(0,0,127,15)],[])
job(1116,[(0,0,127,15)],[])
job(1100,[(0,0,127,32)],[('음량',(10,5,117,30),dict(font='M',fill=W))])
job(1130,[(0,0,127,127)],[('위',(20,16,107,35),dict(font='M',fill=W)),('아래',(20,59,107,78),dict(font='M',fill=W)),('없음',(20,96,107,115),dict(font='M',fill=W))])
job(1158,[(0,0,127,31)],[('공중전',(8,8,119,29),dict(font='H',fill=W))])
job(2451,[(0,0,255,31)],[('사운드 테스트',(40,10,215,29),dict(font='H',fill=W))])
job(3897,[(0,0,127,31)],[('표준',(30,9,97,25),dict(font='EB',fill=W))])
job(3901,[(0,0,127,31)],[('지옥급',(30,9,97,25),dict(font='EB',fill=W))])
