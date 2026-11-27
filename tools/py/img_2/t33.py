from k import *
a=load(33); o=a.copy()
names={11:'자연왕 나츄레',12:'초기화 폭탄의 공포',13:'달의 정적',14:'전광석화의 격돌',15:'수수께끼의 침략자',
       16:'오럼의 위협',17:'신생 오럼',18:'3년의 세월',19:'빛의 전차',20:'여신의 혼'}
white=lambda r:(r[...,:3].min(-1)>0.72)
m=np.zeros(a.shape[:2],bool)
cells=[]
for col in range(2):
    for row in range(5):
        x0=col*128; y0=row*51; ch=11+col*5+row
        cells.append((x0,y0,ch))
        m|=selmask(a,(x0,y0,x0+40,y0+23),white,2)       # 11章 + ruby
        m|=selmask(a,(x0+2,y0+28,x0+125,y0+38),lambda r:(r[...,:3].min(-1)>0.45)&(np.ptp(r[...,:3],-1)<0.3),2)
        m|=selmask(a,(x0+1,y0+39,x0+126,y0+49),lambda r:lum(r[...,:3])>0.18,1)
for x0,y0,ch in cells:  # keep within cell
    pass
o=diffuse(a,m,400)
for x0,y0,ch in cells:
    L,p=text('%d장'%ch,'H',ink=11,fill=(1,1,1),outline=(0.1,0.08,0.08),t=1.2)
    o=place(o,L,p,x0+3,y0+6,'l')
    L,p=text(names[ch],'EB',ink=8,fill=(1,1,1),maxw=118,spacing=0.5)
    o=place(o,L,p,x0+64,y0+41,'c')
save(33,o); prev(o,'r33',3,orig=None)
