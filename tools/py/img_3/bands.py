import sys,numpy as np
sys.path.insert(0,'.')
import k3
idx=int(sys.argv[1]); cond=sys.argv[2]; box=list(map(int,sys.argv[3].split(','))) if len(sys.argv)>3 and sys.argv[3] else None
img=k3.load(idx); L=k3.lum(img[...,:3]); A=img[...,3]
m=eval(cond)
if box: z=np.zeros_like(m); x0,y0,x1,y1=box; z[y0:y1+1,x0:x1+1]=m[y0:y1+1,x0:x1+1]; m=z
r=m.any(1); y=0;H=len(r)
while y<H:
  if r[y]:
    y2=y
    while y2+1<H and r[y2+1]: y2+=1
    xs=np.where(m[y:y2+1].any(0))[0]
    # x gaps
    segs=[];s=xs[0];p=xs[0]
    for x in xs[1:]:
      if x>p+int(sys.argv[4] if len(sys.argv)>4 else 6): segs.append((s,p)); s=x
      p=x
    segs.append((s,p))
    print('y %d-%d h%d  x:'%(y,y2,y2-y+1),segs)
    y=y2+1
  else: y+=1
