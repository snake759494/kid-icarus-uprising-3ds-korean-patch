# ResFont::SetResource 훅: 공유폰트 영역(0x18xxxxxx)이 들어오면 romfs의 한글 폰트를 그 위에 읽어들임
# 사용: codepatch.py <romfs_level3_offset> <size>
import struct,sys,subprocess,os,shutil
from keystone import Ks,KS_ARCH_ARM,KS_MODE_ARM
off=int(sys.argv[1],0); size=int(sys.argv[2],0)
code=bytearray(open('exefs/code.bin','rb').read()); B=0x100000
HOOK=0x90a7dc; STUB=0xc95040; READ=0x837470; FILEOBJ=0xd377c0
assert code[HOOK-B:HOOK-B+4]==bytes.fromhex('f35f2de9')
asm=f'''
  ldr ip,=0x18000000
  cmp r1,ip
  blo skip
  ldr ip,=0x20000000
  cmp r1,ip
  bhs skip
  push {{r0-r4,lr}}
  ldr r0,=0x{FILEOBJ:x}
  ldr r2,[r0,#4]
  cmp r2,#0
  beq done
  sub sp,sp,#16
  str r1,[sp]
  ldr r2,=0x{size:x}
  str r2,[sp,#4]
  add r1,sp,#8
  ldr r2,=0x{off:x}
  mov r3,#0
  bl 0x{READ:x}
  add sp,sp,#16
done:
  pop {{r0-r4,lr}}
skip:
  push {{r0,r1,r4-r11,ip,lr}}
  b 0x{HOOK+4:x}
'''
ks=Ks(KS_ARCH_ARM,KS_MODE_ARM)
enc,_=ks.asm(asm,STUB); s=bytes(enc)
assert all(x==0 for x in code[STUB-B:STUB-B+len(s)]) and len(s)<0xf00
code[STUB-B:STUB-B+len(s)]=s
enc,_=ks.asm(f'b 0x{STUB:x}',HOOK); code[HOOK-B:HOOK-B+4]=bytes(enc)
# Luma LayeredFS가 .text 끝 패딩에 페이로드를 쓰므로 스텁을 .text 크기 안으로 포함
exh=bytearray(open('exh.bin','rb').read()); ts=struct.unpack_from('<I',exh,0x18)[0]
nts=max(ts,(STUB+len(s)-B+0xf)&~0xf); assert nts<=struct.unpack_from('<I',exh,0x14)[0]*0x1000-0x400
struct.pack_into('<I',exh,0x18,nts); open('exh_kr.bin','wb').write(exh); print('text size',hex(ts),'->',hex(nts))
os.makedirs('_exefs',exist_ok=True)
for n in os.listdir('exefs'): shutil.copy('exefs/'+n,'_exefs/'+n)
open('_exefs/code.bin','wb').write(code)
subprocess.check_call([r'tools\3dstool\3dstool.exe','-cvtf','exefs','out_exefs.bin','--exefs-dir','_exefs','--header','exefsheader.bin'],stdout=subprocess.DEVNULL)
shutil.rmtree('_exefs'); print('stub',len(s),'bytes')
