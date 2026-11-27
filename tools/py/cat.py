import sys;from PIL import Image
ims=[Image.open('_view/%s.png'%n) for n in sys.argv[2:]];c=Image.new('RGB',(sum(i.width for i in ims),max(i.height for i in ims)));x=0
for i in ims: c.paste(i,(x,0));x+=i.width
c.save('_view/%s.png'%sys.argv[1])
