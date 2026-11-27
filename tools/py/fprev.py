import sys,numpy as np;sys.path.insert(0,'scripts');import bcfnt
from PIL import Image
f=bcfnt.parse(open(sys.argv[1],'rb').read());G=bcfnt.glyph_images(f);cm=f['cmap_d']
txt=sys.argv[2];W=sum(f['widths'][cm.get(ord(c),0)][2] for c in txt)+4
im=np.zeros((34,W,3),np.uint8);im[:]=(40,40,90);x=2
for c in txt:
    gi=cm.get(ord(c),0);l,gw,cw=f['widths'][gi];a=G[gi][:, :gw,3].astype(float)/255
    reg=im[2:2+a.shape[0],x+l:x+l+gw];reg[:]=(reg*(1-a[...,None])+255*a[...,None]).astype(np.uint8);x+=cw
Image.fromarray(im).resize((W*2,68),Image.NEAREST).save(sys.argv[3])
