import numpy as np, json, io, base64, glob
from PIL import Image, ImageOps
P='/home/claude/lochy-i-potwory/assets.js'
s=open(P).read();J=json.loads(s[len('window.ASSETS='):].rstrip().rstrip(';'))
im=Image.open(glob.glob('/mnt/user-data/attachments/*/33dcc572*')[0]).convert('RGB')
a=np.array(im).astype(int);dark=a.max(2)<75
def tight(b):
    x0,y0,x1,y1=b;m=dark[y0:y1,x0:x1];ys,xs=np.nonzero(m);return (x0+xs.min(),y0+ys.min(),x0+xs.max()+1,y0+ys.max()+1)
rows={'ruins':(158,300),'fire':(306,450),'ice':(458,602),'crypt':(608,752),'sewer':(758,902)}
special={'ruins':[6],'fire':[6,7],'ice':[6],'crypt':[5,7],'sewer':[2,6]}
def put(name,frames,w,h):
    sh=Image.new('RGBA',(w*len(frames),h))
    for i,f in enumerate(frames):sh.paste(f,(i*w,0))
    b=io.BytesIO();sh.save(b,'PNG',optimize=True)
    J[name]={'u':'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode(),'w':w,'h':h,'n':len(frames),'hr':2}
for th,(y0,y1) in rows.items():
    fb=tight((10,y0,348,y1)) if th!='ice' else (12,462,334,594);wb=tight((350,y0,520,y1))
    x0,y0_,x1,y1_=fb;cw=(x1-x0)/4;ch=(y1_-y0_)/2;tiles=[]
    for i in range(8):
        r,c=divmod(i,4);bx=(int(x0+c*cw+5),int(y0_+r*ch+5),int(x0+(c+1)*cw-5),int(y0_+(r+1)*ch-5))
        tiles.append(im.crop(bx).resize((64,64),Image.BOX).convert('RGBA'))
    sp=special[th];order=[i for i in range(8) if i not in sp]+sp
    put('fl_'+th,[tiles[i] for i in order],64,64)
    w=im.crop(wb);W,H=w.size;sc=192/W;w=w.resize((192,round(H*sc)),Image.BOX).crop((0,0,192,100)).convert('RGBA')
    put('wl_'+th,[w,ImageOps.mirror(w)],192,100)
    print(th,fb,wb,len(order)-len(sp))
open(P,'w').write('window.ASSETS='+json.dumps(J,separators=(',',':'))+';')
