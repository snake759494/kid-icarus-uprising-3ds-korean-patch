import sys,glob,numpy as np
from PIL import Image
# prev.py out.png scale file1 file2 ...  (stack vertically over checker-ish bg)
out=sys.argv[1]; s=int(sys.argv[2]); ims=[]
for f in sys.argv[3:]:
    im=Image.open(f).convert('RGBA'); w,h=im.size
    bg=Image.new('RGBA',(w,h),(90,120,90,255)); bg.alpha_composite(im)
    ims.append(bg.resize((w*s,h*s),Image.NEAREST))
W=max(i.size[0] for i in ims); H=sum(i.size[1]+4 for i in ims)
c=Image.new('RGB',(W,H),(255,0,255)); y=0
for i in ims: c.paste(i,(0,y)); y+=i.size[1]+4
c.save(out)
