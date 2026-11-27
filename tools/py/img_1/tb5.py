from lib import *
K=(15,15,15);Wt=(255,255,255)
def textmask(img,box,wthr=0.78,dthr=0.3,reach=4):
    x0,y0,x1,y1=box; reg=img[y0:y1+1,x0:x1+1,:3]; L=lum(reg); sat=reg.max(-1)-reg.min(-1)
    W=(L>wthr)&(sat<0.25)
    Dk=L<dthr; dW=ndi.distance_transform_edt(~W)
    R=W|(Dk&(dW<=reach)); R=ndi.binary_closing(R,iterations=1)|R
    R=ndi.binary_dilation(R,iterations=1)
    m=np.zeros(img.shape[:2],bool); m[y0:y1+1,x0:x1+1]=R; return m
def banner(i,s,box=(90,24,255,63),ink=19,tb=(100,37,249,61)):
    img=load(i); m=textmask(img,box); img=diffuse(img,m)
    img=text(img,s,tb,font='H',ink=ink,fill=K,outline=Wt,t=1.8,align='r')
    save(i,img)
if __name__=='__main__':
    banner(1585,'랜덤',box=(154,34,252,63))
    banner(1589,'전사들의 요새',box=(99,24,252,63))
    banner(1593,'순환 레일',box=(123,24,252,63))
    banner(1597,'큰 경기장',box=(99,24,252,63))
