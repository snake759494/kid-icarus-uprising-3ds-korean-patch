# 템플릿 BCFNT의 메트릭(셀/베이스라인/시트크기)에 맞춰 한글 BCFNT 생성
import sys,struct,numpy as np;sys.path.insert(0,'scripts');import bcfnt
from PIL import Image,ImageDraw,ImageFont
FONT='../NanumSquareNeo-cBd.ttf'
def make(chars,out,size=21,src='sharedfont_jp.bcfnt',font=FONT,hadv=None,yoff=0):
    f=bcfnt.parse(open(src,'rb').read())
    CW,CH,base=f['cellw'],f['cellh'],f['baseline']
    hadv=hadv or CW-2
    cm=f['cmap_d']; old=bcfnt.glyph_images(f)
    ft=ImageFont.truetype(font,size)
    from fontTools.ttLib import TTFont
    have=set(TTFont(font).getBestCmap())
    glyphs=[];widths=[];cmap={}
    def add(c,img,w): cmap[c]=len(glyphs); glyphs.append(img); widths.append(w)
    blank=lambda:np.zeros((CH,CW,4),np.uint8)
    order=sorted(set(chars)|{0x20,0x3f})
    asc,_=ft.getmetrics()
    for c in order:
        ch=chr(c)
        if c not in have and not 0xAC00<=c<=0xD7A3:
            if c in cm: gi=cm[c]; add(c,old[gi],f['widths'][gi])
            continue
        if c==0x20: add(c,blank(),(0,0,max(4,CW//3))); continue
        if c==0x3000: add(c,blank(),(0,0,hadv)); continue
        L=Image.new('L',(CW*2,CH+16),0); d=ImageDraw.Draw(L)
        d.text((8,base-asc+4+yoff),ch,font=ft,fill=255)
        a=np.array(L); cols=np.where(a.max(0)>0)[0]
        if len(cols)==0: add(c,blank(),(0,0,max(4,CW//3))); continue
        x0,x1=cols[0],cols[-1]+1
        adv=int(round(ft.getlength(ch)))
        gw=min(CW,x1-x0)
        if 0xAC00<=c<=0xD7A3 or 0x3131<=c<=0x318E: left=max(0,(hadv-gw)//2); cw=hadv
        else: left=max(0,x0-8); cw=min(CW,max(adv,left+gw+1))
        g=blank(); g[...,:3]=255
        crop=a[4:4+CH,x0:x0+gw]; g[:crop.shape[0],:gw,3]=crop
        add(c,g,(left,gw,cw))
    data=bytearray(bcfnt.build(f,glyphs,widths,cmap,sheet_w=f['sw'],sheet_h=f['sh']))
    struct.pack_into('<H',data,0x14+8+2,cmap[0x3f])
    open(out,'wb').write(data); return len(data),len(glyphs)
