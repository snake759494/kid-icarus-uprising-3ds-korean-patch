import struct,re,numpy as np,sys
sys.path.insert(0,'scripts')
from tex import decode as tdec, encode as tenc, BPP
import bclim
BPP=dict(BPP); BPP[12]=4; BPP[13]=8
def textures(c):
    """CGFX 안 이미지 텍스처 목록: (name,w,h,fmt,data_off,data_len,txob_off)"""
    out=[]
    for m in re.finditer(b'TXOB',c):
        t=m.start()-4
        typ,=struct.unpack_from('<I',c,t)
        if typ!=0x20000011: continue
        no,=struct.unpack_from('<I',c,t+0xc); name=c[t+0xc+no:c.index(b'\0',t+0xc+no)].decode('ascii','replace')
        h,w=struct.unpack_from('<II',c,t+0x18); fmt,=struct.unpack_from('<I',c,t+0x34)
        ln,ro=struct.unpack_from('<II',c,t+0x44); off=t+0x48+ro
        out.append((name,w,h,fmt,off,ln,t))
    return out
def decode(c,t):
    name,w,h,fmt,off,ln,_=t; data=c[off:off+ln]
    if fmt in (12,13): return bclim._etc_decode(data,w,h,fmt==13)
    return tdec(data,w,h,fmt)
from PIL import Image
def _enc(img,fmt,orig_bytes=None,orig_img=None):
    if fmt in (12,13): return bclim._etc_encode(img,fmt==13,orig_bytes,orig_img)
    return tenc(img,fmt)
def replace(c,t,img):
    """c: bytearray CGFX, t: texture tuple, img: RGBA uint8 (h,w,4) -> c 수정(제자리)"""
    name,w,h,fmt,off,ln,tx=t
    mips,=struct.unpack_from('<I',c,tx+0x28)
    data=bytearray(); W,H=w,h; cur=img
    base_len=W*H*BPP[fmt]//8
    for lv in range(max(1,mips)):
        if len(data)>=ln: break
        if lv>0:
            W//=2;H//=2
            if W<8 or H<8: break
            cur=np.array(Image.fromarray(cur).resize((W,H),Image.LANCZOS))
        if lv==0:
            ob=bytes(c[off:off+base_len]); oi=decode(c,t)
            data+=_enc(cur,fmt,ob,oi)
        else: data+=_enc(cur,fmt)
    assert len(data)<=ln,(len(data),ln)
    c[off:off+len(data)]=data
