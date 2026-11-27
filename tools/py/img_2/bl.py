from k import *
BL={4989:'혼돈의 사자',5062:'명부신 하데스',5293:'재생 히드라',5315:'마수 트윈베로스',5407:'오럼 대륙의 핵',5460:'여신 파르테나',
    5531:'마그나&가이너스',5657:'히드라의 머리',6315:'전차의 주인',6488:'하데스의 심장'}
BR={5535:'여신 파르테나?',5661:'히드라의 머리',5816:'마신 타나토스',6058:'달의 신전 제어 코어'}
sel=lambda r:(r[...,3]>0.12)&(lum(r[...,:3])>0.55)
def full(s):
    L,p=text(s,'M',ink=24,maxw=224)
    c=np.zeros((64,320,4),np.float32)
    return place(c,L,p,139,23,'c')
rs=[]
for i,s in list(BL.items())+list(BR.items()):
    a=load(i); w=a.shape[1]
    if i in BL: bx=[(24,12,255,19),(14,20,255,48)]; off=0
    else: bx=[(0,12,63,47)]; off=256
    m=np.zeros(a.shape[:2],bool)
    for b in bx: m|=selmask(a,b,sel,0)
    m=ndi.binary_dilation(m,iterations=1)&boxmask(a.shape,[(b[0],11,b[2],49) for b in bx])
    o=diffuse(a,m)
    c=full(s)[:,off:off+w]
    if i in BL: o[:64]=over(o[:64],c)
    save(i,o); rs.append(o[:56] if i in BL else np.pad(o[:56],((0,0),(0,192),(0,0))))
prev(np.concatenate(rs),'bl',2,bg=(200,60,60))
