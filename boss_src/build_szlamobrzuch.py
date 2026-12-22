# 0.62.0: tnie arkusze Szlamobrzucha (boss_src/szlamobrzuch_2..6.webp) na klatki i zapisuje assets6.js.
# Każdy rząd = 6 klatek. Klatki są wyrównane do pierwszej (stojącej), stopy na wspólnej linii, PAD px zapasu pod stopami.
import os,io,json,base64,sys,numpy as np
from PIL import Image
from scipy import ndimage as ndi
D=os.path.dirname(os.path.abspath(__file__));PAD=8;COL=256;REFW=209
def key(im):
    a=np.array(im.convert('RGB')).astype(int);r,g,b=a[...,0],a[...,1],a[...,2]
    m=np.minimum(r,b)-g                       # ile w pikselu magenty
    al=np.where(m>45,0,255)
    e=(m>4)&(al>0)                            # resztki magenty na krawędzi: ściągnij do zieleni
    c=a.copy();c[...,0]=np.where(e,r-m,r);c[...,2]=np.where(e,b-m,b)
    # różowawe piksele tuż przy tle (r i b mocno nad g)
    near=ndi.binary_dilation(al==0,iterations=1)
    f=near&(al>0)&(b>g+18);c[...,2]=np.where(f,g,c[...,2]);c[...,0]=np.where(f&(r>g+30),(r+g)//2,c[...,0])
    return np.dstack([c,al]).clip(0,255).astype(np.uint8)
def frames(q):
    """24 grupy pikseli: duże plamy to postacie, drobne krople idą do najbliższej postaci w swojej kolumnie."""
    L,n=ndi.label(q[...,3]>0,np.ones((3,3)));sz=ndi.sum(q[...,3]>0,L,range(1,n+1));bb=ndi.find_objects(L);cm=ndi.center_of_mass(q[...,3]>0,L,range(1,n+1))
    own=np.zeros(n+1,int)-1;main={}
    for i in np.argsort(-sz):
        cell=(min(3,int(cm[i][0]//256)),min(5,int(cm[i][1]//256)))
        if cell not in main and sz[i]>60:main[cell]=i
    for i in range(n):
        if sz[i]<3:continue
        best=min(main,key=lambda c:(max(0,bb[main[c]][0].start-cm[i][0],cm[i][0]-bb[main[c]][0].stop)+max(0,bb[main[c]][1].start-cm[i][1],cm[i][1]-bb[main[c]][1].stop),abs(c[0]*256+128-cm[i][0])))
        o=bb[main[best]];far=max(0,o[0].start-cm[i][0],cm[i][0]-o[0].stop,o[1].start-cm[i][1],cm[i][1]-o[1].stop)
        if far<=70:own[i+1]=best[0]*6+best[1]       # dalekie okruchy z innych rzędów pomijamy
    out=[]
    for r in range(4):
        row=[]
        for c in range(6):
            m=own[L]==r*6+c;f=q.copy();f[~m]=0;row.append(f)
        out.append(row)
    return out
def bbox(f):
    y,x=np.nonzero(f[...,3]);return x.min(),y.min(),x.max()+1,y.max()+1
def pack(name,row,ref,fx=False,scale=1,out={}):
    b0=bbox(row[0]);base=b0[3];pl=[]
    if fx:pos=[(c*256+128,None) for c in range(6)]
    else:
        cx=(b0[0]+b0[2])/2;pos=[]
        T=row[0][...,3]>0
        for c,f in enumerate(row):
            b=bbox(f);sh=0
            if c and abs(b[3]-base)<=6 and name!='td_die':
                A=f[max(0,base-60):base,:,3]>0;B=T[max(0,base-60):base]        # dopasuj nogi do klatki 1
                best=-1
                for s in range(-16,17):
                    dx=c*256+s;v=(np.roll(A,-dx,1)&B).sum()-abs(s)*3
                    if v>best:best,sh=v,s
            pos.append((cx+c*256+sh,base))
    ex=0;up=0;dn=0
    for (cx,bs),f in zip(pos,row):
        b=bbox(f);bs=bs or (b[1]+b[3])/2;ex=max(ex,cx-b[0],b[2]-cx);up=max(up,bs-b[1]);dn=max(dn,b[3]-bs)
    if fx:up=dn=max(up,dn);pad=int(dn)+2
    else:pad=PAD
    hw=int(ex)+2;h=int(up)+2+pad;W=hw*2;S=Image.new('RGBA',(W*6,h))
    for i,((cx,bs),f) in enumerate(zip(pos,row)):
        b=bbox(f);bs=bs or (b[1]+b[3])/2;x0=int(round(cx))-hw;y0=int(round(bs))+pad-h
        im=Image.fromarray(f);cr=im.crop((x0,y0,x0+W,y0+h));S.paste(cr,(i*W,0))
    if scale!=1:
        w2=round(W*scale);h2=round((h-pad)*scale)+pad;R=Image.new('RGBA',(w2*6,h2))
        for i in range(6):R.paste(S.crop((i*W,0,i*W+W,h-pad)).resize((w2,h2-pad),Image.NEAREST),(i*w2,0))
        S,W,h=R,w2,h2
    a=np.array(S);a[a[...,3]==0]=0
    p=Image.fromarray(a).quantize(128,method=Image.FASTOCTREE,dither=0);o=io.BytesIO();p.save(o,'PNG',optimize=True)
    out[name]={"u":"data:image/png;base64,"+base64.b64encode(o.getvalue()).decode(),"w":W,"h":h,"n":6,"hr":2}
    print(name,W,h,len(o.getvalue()),'przesunięcia',[round(p[0]-pos[0][0]-i*256) for i,p in enumerate(pos)])
    return S
if __name__=='__main__':
    out={};prev=[]
    N={2:['td1_0','td1_1','td1_2','td1_3'],3:['td2_0','td2_1','td2_2','td2_3'],4:['td3_0','td3_1','td3_2','td3_3'],5:['td_t1','td_t2','td_st','td_die'],6:['td_f0','td_f1','td_f2','td_f3']}
    for k,names in N.items():
        rows=frames(key(Image.open(f'{D}/szlamobrzuch_{k}.webp')))
        w=bbox(rows[0][0]);sc=REFW/(w[2]-w[0]) if k==5 else 1
        for nm,row in zip(names,rows):prev.append(pack(nm,row,None,k==6,sc,out))
    open(D+'/../assets6.js','w').write('window.ASSETS=Object.assign(window.ASSETS||{},'+json.dumps(out,separators=(',',':'))+');\n')
    print(os.path.getsize(D+'/../assets6.js'))
    if len(sys.argv)>1:
        H=sum(p.height for p in prev);P=Image.new('RGB',(max(p.width for p in prev),H),(60,90,150));y=0
        for p in prev:P.paste(p,(0,y),p);y+=p.height
        P.save(sys.argv[1])
