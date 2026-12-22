# 0.70.0: tnie arkusze ozdób komnat (boss_src/arena_<loch>.webp, siatka 2x4) na osobne obrazki i zapisuje assets13.js.
# 0-3: przeszkody (filar, rozbity filar, posąg, rzecz z lochu), 4-6: małe ozdoby, 7: znak na podłodze.
import os,io,json,base64,sys,numpy as np
from PIL import Image
from scipy import ndimage as ndi
from build_hrymgar import key
D=os.path.dirname(os.path.abspath(__file__))
out={};prev=[]
for th in ['spider','sewer','crypt','ruins','fire','ice']:
    q=key(Image.open(f'{D}/arena_{th}.webp'));m=q[...,3]>0
    L,n=ndi.label(m,np.ones((3,3)));bb=ndi.find_objects(L);cm=ndi.center_of_mass(m,L,range(1,n+1));sz=ndi.sum(m,L,range(1,n+1))
    own=np.zeros(n+1,int)-1
    for i in range(n):
        if sz[i]>=4:own[i+1]=(0 if cm[i][0]<620 else 4)+min(3,int(cm[i][1]//384))
    for k in range(8):
        f=q.copy();f[own[L]!=k]=0;y,x=np.nonzero(f[...,3]);c=Image.fromarray(f[y.min():y.max()+1,x.min():x.max()+1])
        s=.27 if k==7 else .25   # 2 piksele obrazka na piksel świata
        c=c.resize((round(c.width*s),round(c.height*s)),Image.LANCZOS);a=np.array(c);a[...,3]=np.where(a[...,3]>110,255,0);a[a[...,3]==0]=0;c=Image.fromarray(a)
        o=io.BytesIO();c.quantize(160,method=Image.FASTOCTREE,dither=0).save(o,'PNG',optimize=True)
        out[f'dc_{th}{k}']={"u":"data:image/png;base64,"+base64.b64encode(o.getvalue()).decode(),"w":c.width,"h":c.height,"n":1,"hr":2}
        prev.append(c)
    print(th,[(p.width,p.height) for p in prev[-8:]])
open(D+'/../assets13.js','w').write('window.ASSETS=Object.assign(window.ASSETS||{},'+json.dumps(out,separators=(',',':'))+');\n')
print(os.path.getsize(D+'/../assets13.js'))
if len(sys.argv)>1:
    P=Image.new('RGB',(8*150,6*160),(60,90,150))
    for i,p in enumerate(prev):P.paste(p,((i%8)*150,(i//8)*160),p)
    P.save(sys.argv[1])
