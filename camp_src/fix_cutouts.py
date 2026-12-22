# 0.61.0: usuwa resztki magenty i wypalone cienie z grafik obozu (assets.js, assets5.js).
# Bez argumentu tylko raport, z argumentem „write” zapisuje pliki.
import os,re,base64,io,sys,numpy as np
from PIL import Image
from scipy import ndimage as ndi
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','')
SH='tree1 tree2 pine rock1 rock2 rock3 smith shop tent guild npc_smith npc_shop npc_guild npc_fairy npcact_smith npcact_shop npcact_guild sign chest chesto stash'.split()
def hsv(q):
    r,g,b=[q[...,i].astype(float) for i in range(3)];mx=np.maximum(np.maximum(r,g),b);mn=np.minimum(np.minimum(r,g),b);d=mx-mn+1e-6
    h=np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))*60
    return h,d/(mx+1e-6),mx/255
def clean(k,q,w,n):
    q=q.copy();al=q[...,3]
    bl=(q[...,:3].max(2)<=2)&(al<200)&(al>0)
    q[bl]=0
    h,s,v=hsv(q);op=q[...,3]>0
    if k in('sign',):
        for i in range(n):
            x0=i*w;f=q[:,x0:x0+w];hh,ss,vv=h[:,x0:x0+w],s[:,x0:x0+w],v[:,x0:x0+w]
            Y,X=np.mgrid[:f.shape[0],:w];reg=(Y>=70)&(Y<=108)&(X>=59)&(X<=92)
            mg=reg&(hh>300)&(ss>.5)&(vv>.5)          # magenta
            # aureola: łososiowe i beżowe pasy wokół latarni, rosną od magenty/przezroczystości
            r,g,b=[f[...,c].astype(int) for c in range(3)]
            halo=reg&(X>=68)&(r>200)&(b>70)&(b<150)&(g<190)&(r-b>70)
            yel=reg&(X>=70)&(X<=76)&(r>215)&(g>130)&(g<185)&(b<60)
            clear=mg|(f[...,3]==0);grow=mg|halo|yel
            m=ndi.binary_propagation(clear&reg,mask=(grow|clear)&reg)&(f[...,3]>0)
            f[m]=0
            # ciemnoróżowa obwódka przy wyciętym tle -> kolor drewna
            e=reg&(f[...,3]>0)&(b>g+25)&(r>70)&(hh>290);f[e]=np.stack([r*.45,g*.6+12,g*.4+8,np.full_like(r,255)],-1)[e].astype(np.uint8)
            # pojedyncze oderwane piksele
            L,c=ndi.label(f[...,3]>0,np.ones((3,3)));sz=ndi.sum(np.ones(L.shape),L,range(1,c+1))
            for j,zz in enumerate(sz):
                if zz<12:f[L==j+1]=0
    elif k in('tree1','tree2','pine'):
        m=op&(h>285)&(h<345)&(s>.35)&(v>.12);strong=m&(v>.6)&(s>.6)
        q[strong]=0
        w2=m&~strong;L=q[...,:3].max(2)*.55;q[w2]=np.stack([L*.75,L*.62,L*.42,np.full(L.shape,255)],-1)[w2].astype(np.uint8)
    elif k in('npc_guild','npcact_guild'):
        for i in range(n):
            f=q[:,i*w:(i+1)*w];hh,ss,vv=h[:,i*w:(i+1)*w],s[:,i*w:(i+1)*w],v[:,i*w:(i+1)*w]
            m=(f[...,3]>0)&(hh>298)&(hh<335)&(ss>.7)&(vv>.55);f[m]=0
    return q
out={}
for fn in['assets.js','assets5.js']:
    s=open(R+fn,encoding='utf8').read()
    def rep(m):
        k=m[1]
        if k not in SH:return m[0]
        q=np.array(Image.open(io.BytesIO(base64.b64decode(m[3]))).convert('RGBA'));w=int(re.search(r'"w":(\d+)',m[4])[1]);n=int(re.search(r'"n":(\d+)',m[4])[1])
        c=clean(k,q,w,n);out[k]=(q,c,w,n);b=io.BytesIO();im=Image.fromarray(c)
        if m[2]=='png':im.save(b,'PNG',optimize=True)
        else:im.save(b,'WEBP',lossless=True)
        print(k,m[2],(q[...,3]>0).sum()-(c[...,3]>0).sum(),len(m[3]),len(b.getvalue())*4//3)
        return m[0].replace(m[3],base64.b64encode(b.getvalue()).decode())
    s2=re.sub(r'"(\w+)":\{"u":"data:image/(\w+);base64,([^"]+)"([^}]*)\}',rep,s)
    if len(sys.argv)>1:open(R+fn,'w',encoding='utf8',newline='').write(s2)
