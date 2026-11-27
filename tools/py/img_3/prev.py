import sys,numpy as np
from PIL import Image,ImageDraw
# prev.py in out scale [bg r,g,b] [crop x0,y0,x1,y1]
src=sys.argv[1]; out=sys.argv[2]; s=int(sys.argv[3]); bg=tuple(map(int,sys.argv[4].split(','))) if len(sys.argv)>4 else (90,140,90)
im=Image.open(src).convert('RGBA')
if len(sys.argv)>5: im=im.crop(tuple(map(int,sys.argv[5].split(','))))
b=Image.new('RGBA',im.size,bg+(255,)); b.alpha_composite(im)
b=b.resize((im.width*s,im.height*s),Image.NEAREST).convert('RGB')
d=ImageDraw.Draw(b)
off=list(map(int,sys.argv[5].split(',')))[:2] if len(sys.argv)>5 else [0,0]
step=16 if s<4 else 8
for x in range(0,im.width,step):
  d.line([(x*s,0),(x*s,4)],fill=(255,0,0)); d.text((x*s+1,0),str(x+off[0]),fill=(255,0,0))
for y in range(0,im.height,step):
  d.line([(0,y*s),(4,y*s)],fill=(255,0,0)); d.text((0,y*s+1),str(y+off[1]),fill=(255,0,0))
b.save(out)
