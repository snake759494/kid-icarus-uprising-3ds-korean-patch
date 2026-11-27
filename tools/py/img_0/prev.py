import sys,glob
from PIL import Image,ImageDraw
import numpy as np
# prev.py out.png scale bg(hex) grid file1 [file2...]  -> stacked vertically
out,sc,bg,grid=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4])
ims=[]
for f in sys.argv[5:]:
    im=Image.open(f).convert('RGBA')
    b=Image.new('RGBA',im.size,'#'+bg); b.alpha_composite(im)
    b=b.resize((im.width*sc,im.height*sc),Image.NEAREST)
    if grid:
        d=ImageDraw.Draw(b)
        for x in range(0,im.width,grid): d.line([(x*sc,0),(x*sc,b.height)],fill=(255,0,0,255) if x%(grid*4)==0 else (255,0,0,90))
        for y in range(0,im.height,grid): d.line([(0,y*sc),(b.width,y*sc)],fill=(255,0,0,255) if y%(grid*4)==0 else (255,0,0,90))
    ims.append(b)
W=max(i.width for i in ims);H=sum(i.height+4 for i in ims)
o=Image.new('RGB',(W,H),'white');y=0
for i in ims: o.paste(i,(0,y));y+=i.height+4
o.save(out)
