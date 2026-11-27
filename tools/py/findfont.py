import sys,mmap
fh=open(sys.argv[1],'rb'); m=mmap.mmap(fh.fileno(),0,access=mmap.ACCESS_READ); f=open(sys.argv[2],'rb').read()
i=m.find(f[:4096]); assert i>0 and m[i:i+len(f)]==f and m.find(f[:4096],i+1)<0
print(hex(i-0x1000),hex(len(f)))
