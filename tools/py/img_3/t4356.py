import k3,numpy as np
from scipy import ndimage as ndi
from PIL import Image,ImageDraw,ImageFont
i=4356; img=k3.load(i); k3.clear(img,(54,92,98,109))
f=ImageFont.truetype(k3.FONTS['G'],12)
im=Image.new('L',(80,20),0); d=ImageDraw.Draw(im); d.fontmode='1'; d.text((2,2),'시합 중',font=f,fill=255)
a=np.asarray(im)>127; ys,xs=np.where(a); a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]
a=np.pad(a,2); o=ndi.binary_dilation(a,structure=np.ones((3,3)))
h,w=a.shape; x0=76-w//2; y0=101-h//2
r=img[y0:y0+h,x0:x0+w]
r[o]=(1,1,1,1); r[a]=(0,0,0,1)
k3.save(i,img)
