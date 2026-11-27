import k3,numpy as np
from PIL import Image,ImageDraw,ImageFont
i=3905; img=k3.load(i); k3.clear(img,(40,2,215,90),(0,0,0,1))
f=ImageFont.truetype(k3.FONTS['G'],12)
for t,y0 in [('컨티뉴 한다',5),('메뉴로 돌아감',28),('장비를 바꿈',51),('당해버렸다',74)]:
    im=Image.new('L',(200,20),0); d=ImageDraw.Draw(im); d.fontmode='1'
    d.text((0,0),t,font=f,fill=255)
    a=np.asarray(im)>127; ys,xs=np.where(a); a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]
    a=np.repeat(a,1,0)
    # scale x1.2? keep 1x but vertically stretch to ~14 using nearest
    h,w=a.shape; H=h; W=w; y0+=(14-h)//2
    a=np.asarray(Image.fromarray(a.astype(np.uint8)*255).resize((W,H),Image.NEAREST))>127
    x0=128-W//2
    img[y0:y0+H,x0:x0+W][a]=(1,1,1,1)
k3.save(i,img)
