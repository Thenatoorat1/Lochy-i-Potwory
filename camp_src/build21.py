# Buduje assets3.js: chodzenie bohaterow w 6 kierunkach (S,SE,SW,N,NE,NW) z arkuszy Gemini (hero8_src/gemini)
import base64,io,json,sys,statistics
from PIL import Image
import numpy as np
SRC='/home/claude/lochy-i-potwory/hero8_src/gemini/'
FW,FH,BASE,TARGET=168,128,126,118
MAP={ # klasa: kierunek -> (arkusz, rzad)
 'w':{'S':('w1',1),'SE':('w2',0),'SW':('w1',0),'N':('w3',1),'NE':('w3',0),'NW':('w4',0)},
 'm':{'S':('m1',1),'SE':('m2',0),'SW':('m1',0),'N':('m3',1),'NE':('m4',0),'NW':('m3',0)},
 'a':{'S':('a1',1),'SE':('a4',0),'SW':('a5',0),'N':('a3',1),'NE':('a2',0),'NW':('a1',0)}}
def key(im):
    a=np.asarray(im.convert('RGB'),dtype=np.float32)
    r,g,b=a[...,0],a[...,1],a[...,2]
    m=np.minimum(r,b)-g
    al=np.clip((150-m)/60,0,1)
    out=a.copy()
    M=np.array([255,0,255],dtype=np.float32)
    k=(al>0)&(al<1)
    for c in range(3):
        ch=out[...,c];ch[k]=np.clip((a[...,c][k]-(1-al[k])*M[c])/np.maximum(al[k],.05),0,255)
    rgba=np.dstack([out,al*255]).astype(np.uint8)
    # usun male wyspy (iskry rozowe itp. zostaja, ale ucinamy alfa<20)
    rgba[...,3][rgba[...,3]<20]=0
    return Image.fromarray(rgba,'RGBA')
def cells(name,row):
    im=Image.open(SRC+name+'.png').convert('RGB');out=[]
    for c in range(6):
        out.append(key(im.crop((c*362,row*362,c*362+362,row*362+362))))
    return out
def bbox(f):return f.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox()
ASSETS={}
for cl,dirs in MAP.items():
    S=[bbox(f) for f in cells(*dirs['S'])]
    sc=TARGET/statistics.median(b[3]-b[1] for b in S)
    for d,(nm,row) in dirs.items():
        strip=Image.new('RGBA',(FW*6,FH),(0,0,0,0))
        fr=cells(nm,row);bbs=[bbox(f) for f in fr];mh=statistics.median(b[3]-b[1] for b in bbs);mw=statistics.median(b[2]-b[0] for b in bbs)
        for i,f in enumerate(fr):
            bb=bbs[i]
            if abs((bb[3]-bb[1])-mh)>mh*.12 or (bb[2]-bb[0])>mw*1.5:
                j=i-1 if i>0 else i+1;f=fr[j];bb=bbs[j];print('outlier',cl,d,i,'->',j)
            c=f.crop(bb);w,h=c.size
            c=c.resize((max(1,round(w*sc)),max(1,round(h*sc))),Image.LANCZOS)
            a=np.asarray(c.getchannel('A'))
            hh=c.size[1];top=a[:max(1,int(hh*.28))]
            xs=np.nonzero(top>40)[1]
            hx=xs.mean() if len(xs) else c.size[0]/2
            px=round(FW/2-hx);py=BASE-c.size[1]
            if py<0:c=c.crop((0,-py,c.size[0],c.size[1]));py=0
            strip.alpha_composite(c.crop((max(0,-px),0,min(c.size[0],FW-px),c.size[1])),(max(0,px)+i*FW,py)) if False else None
            tmp=Image.new('RGBA',(FW,FH),(0,0,0,0));tmp.paste(c,(px,py),c)
            strip.alpha_composite(tmp,(i*FW,0))
        buf=io.BytesIO();strip.save(buf,'PNG',optimize=True)
        ASSETS[f'h8_{cl}_{d}']={'u':'data:image/png;base64,'+base64.b64encode(buf.getvalue()).decode(),'w':FW,'h':FH,'n':6,'hr':4}
        if len(sys.argv)>1:strip.save(f'{sys.argv[1]}/h8_{cl}_{d}.png')
open('/home/claude/lochy-i-potwory/assets3.js','w').write('window.ASSETS=Object.assign(window.ASSETS||{},'+json.dumps(ASSETS,separators=(',',':'))+');')
import os;print(os.path.getsize('/home/claude/lochy-i-potwory/assets3.js'))
