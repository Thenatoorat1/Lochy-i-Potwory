# 0.72.0: tnie arkusze sceny w obozie (camp_src/stage/*.webp) na klatki i zapisuje assets14.js.
# Kotwica każdej klatki: środek szerokości i dół obrazka. 4 piksele obrazka na piksel świata (hr 4 przy skali CS=2).
import os,io,sys,json,base64,numpy as np
from PIL import Image
from scipy import ndimage as ndi
D=os.path.dirname(os.path.abspath(__file__));out={};prev=[]
def key(im,warm=False):
    a=np.array(im.convert('RGB')).astype(int);r,g,b=a[...,0],a[...,1],a[...,2];m=np.minimum(r,b)-g
    mag=(b>r*.72)&(r>b*.72);bg=(m>110)&mag&(r>150);near=ndi.binary_dilation(bg,iterations=2)
    al=np.where(bg|(near&mag&(m>45)),0,255);e=ndi.binary_dilation(al==0,iterations=3)&(al>0)&(m>4)&(b>r*.5)
    c=a.copy();c[...,0]=np.where(e,r-m,r);c[...,2]=np.where(e,b-m,b)
    # różowy nalot na jasnych tkaninach
    p=~e&(al>0)&mag&(m>6);c[...,0]=np.where(p,r-m*.6,c[...,0]);c[...,2]=np.where(p,b-m,c[...,2])
    # krawędzie zmieszane z tłem dostają kolor najbliższego czystego piksela postaci
    bad=e&(m>14)|warm&(al>0)&(c[...,2]>c[...,1]+8)&(c[...,0]>c[...,2]);ok=(al>0)&~bad;ix=ndi.distance_transform_edt(~ok,return_distances=False,return_indices=True);c[bad]=c[ix[0][bad],ix[1][bad]]
    return np.dstack([c,al]).clip(0,255).astype(np.uint8)
def cells(n,R,C):
    q=key(Image.open(f'{D}/stage/{n}.webp'),n in('horse','props','bucket'));H,W=q.shape[:2];ch,cw=H/R,W/C
    L,k=ndi.label(q[...,3]>0,np.ones((3,3)));sz=ndi.sum(q[...,3]>0,L,range(1,k+1));cm=ndi.center_of_mass(q[...,3]>0,L,range(1,k+1));own=np.zeros(k+1,int)-1
    for i in range(k):
        if sz[i]>=12:own[i+1]=min(R-1,int(cm[i][0]//ch))*C+min(C-1,int(cm[i][1]//cw))
    fr=[]
    for i in range(R*C):
        f=q.copy();f[own[L]!=i]=0;fr.append(f)
    return fr,ch,cw
def bb(f):
    y,x=np.nonzero(f[...,3]);return x.min(),y.min(),x.max()+1,y.max()+1
def reg(f,ref,a,rng=26,dyr=14):
    # przesunięcie klatki względem wzorca: porównanie kolorów w wierszach a[0]..a[1] sylwetki
    x0,y0,x1,y1=bb(ref);h=y1-y0;ya,yb=int(y0+h*a[0]),int(y0+h*a[1]);X0,Y0,X1,Y1=bb(f)
    R=(ref[...,:3]*(ref[...,3:]>0))[ya:yb,x0:x1].astype(int);F=np.pad(f[...,:3]*(f[...,3:]>0),((200,200),(200,200),(0,0))).astype(int)
    bx,by=X0-x0,Y1-y1
    def look(cx,cy,rx,ry,st,k):
        best=None
        for dy in range(cy-ry,cy+ry+1,st):
            for dx in range(cx-rx,cx+rx+1,st):
                v=np.abs(F[200+ya+by+dy:200+yb+by+dy:k,200+x0+bx+dx:200+x1+bx+dx:k]-R[::k,::k]).sum()
                if best is None or v<best[0]:best=(v,dx,dy)
        return best[1],best[2]
    # najpierw zgrubnie, potem dokładnie
    cx,cy=look(0,0,rng*2,dyr,4,6);cx,cy=look(cx,cy,4,4,1,3);best=(0,bx+cx,by+cy)
    return best[1],best[2]
def save(name,ims,hr=4):
    w,h=ims[0].size;S=Image.new('RGBA',(w*len(ims),h))
    for i,m in enumerate(ims):S.paste(m,(i*w,0))
    o=io.BytesIO();S.quantize(220,method=Image.FASTOCTREE,dither=0).save(o,'PNG',optimize=True)
    out[name]={"u":"data:image/png;base64,"+base64.b64encode(o.getvalue()).decode(),"w":w,"h":h,"n":len(ims),"hr":hr};prev.append((name,S));print(name,w,h,len(ims),len(o.getvalue())//1024,'KB')
SK=.75   # 0.74.0: wszystko w skali gracza i pozostałych postaci obozu (człowiek ok. 26 pikseli świata)
def pack(name,fr,an,s,low=0):
    s*=SK;low=int(low*SK)
    # an: (x środka, y podłoża) w arkuszu dla każdej klatki; s: skala
    B=[bb(f) for f in fr];hw=int(max(max(a[0]-b[0],b[2]-a[0]) for a,b in zip(an,B))*s)+2;up=int(max(a[1]-b[1] for a,b in zip(an,B))*s)+2;dn=max(low,int(np.ceil(max(b[3]-a[1] for a,b in zip(an,B))*s)));ims=[]
    for f,a in zip(fr,an):
        W,H=int(round(hw*2/s)),int(round((up+dn)/s));x=int(round(a[0]-hw/s));y=int(round(a[1]-up/s))
        m=np.array(Image.fromarray(f).crop((x,y,x+W,y+H)).convert('RGBa').resize((hw*2,up+dn),Image.LANCZOS).convert('RGBA'));m[...,3]=np.where(m[...,3]>120,255,0);m[m[...,3]==0]=0;ims.append(Image.fromarray(m))
    save(name,ims);return hw,up,dn
def main():
    q=key(Image.open(f'{D}/stage/stage.webp'));x0,y0,x1,y1=bb(q);print('stage',x0,y0,x1,y1);pack('st_stage',[q],[((x0+x1)/2,y1)],400/(x1-x0))
    # Mirella: h = wzrost w arkuszu od czubka głowy do stóp (w grze 35*SK pikseli świata); w tańcach stopy są na środku komórki
    for n,R,C,h in[('dancer_d1',3,4,277),('dancer_d2',3,4,299),('dancer_d3',3,4,310),('dancer_bow',2,3,465)]:
        fr,ch,cw=cells(n,R,C);an=[]
        for i,f in enumerate(fr):
            b=bb(f);ft=np.nonzero(f[int(b[3]-h*.03):b[3],:,3])[1]
            an.append(((i%C+.5)*cw if n!='dancer_bow' else (ft.min()+ft.max())/2,max(bb(g)[3] for g in fr[i//C*C:i//C*C+C])))
        pack('st_'+n,fr,an,140/h)
    for n,h,hw in[('bogna',124,0),('zbyszko',136,0),('mirosz',122,0)]:
        fr,ch,cw=cells(n,4,4);b=bb(fr[0]);s=h/(b[3]-b[1]);ft=fr[0][b[3]-int((b[3]-b[1])*.08):b[3]];xs=np.nonzero(ft[...,3])[1];c0=(xs.min()+xs.max())/2;an=[]
        for f in fr:
            dx,dy=reg(f,fr[0],(.55,1));an.append((c0+dx,b[3]+dy))
        print(n,[(round(a[0]-(i%4+.5)*cw),round(a[1]-bb(f)[3])) for i,(a,f) in enumerate(zip(an,fr))])
        for r,k in enumerate(['admire','clap','whistle','talk']):pack(f'st_{n}_{k}',fr[r*4:r*4+4],an[r*4:r*4+4],s)
    fr,ch,cw=cells('bard',3,6);b=bb(fr[0]);s=128/(b[3]-b[1]);an=[]
    for f in fr:
        dx,dy=reg(f,fr[0],(.35,.75));an.append(((b[0]+b[2])/2+dx,b[3]+dy))
    print('bard',[(round(a[0]-(i%6+.5)*cw),round(a[1]-bb(f)[3])) for i,(a,f) in enumerate(zip(an,fr))])
    for r,k in enumerate(['calm','lively','sing']):print(pack(f'st_bard_{k}',fr[r*6:r*6+6],an[r*6:r*6+6],s))
    fr,ch,cw=cells('horse',4,6);b=bb(fr[0]);s=184/(b[3]-b[1]);an=[]
    for i,f in enumerate(fr):
        dx,dy=reg(f,fr[0],(.6,1) if i<18 else (.45,.7));an.append(((b[0]+b[2])/2+dx,b[3]+dy))
    print('horse',[(round(a[0]-(i%6+.5)*cw),round(a[1]-bb(f)[3])) for i,(a,f) in enumerate(zip(an,fr))])
    for r,k in enumerate(['idle','down','eat','paw']):print(pack(f'st_horse_{k}',fr[r*6:r*6+6],an[r*6:r*6+6],s,16))
    fr,_,_=cells('props',2,2)
    for f,k,w in zip(fr[:3],['post','hay0','hay1'],[64,100,92]):
        b=bb(f);pack('st_'+k,[f],[((b[0]+b[2])/2,b[3])],w/(b[2]-b[0]))
    fr,_,_=cells('bucket',2,3);b=bb(fr[0]);pack('st_bucket',fr,[((bb(f)[0]+bb(f)[2])/2,bb(f)[3]) for f in fr],48/(b[2]-b[0]))
    open(D+'/../assets14.js','w').write('window.ASSETS=Object.assign(window.ASSETS||{},'+json.dumps(out,separators=(',',':'))+');\n');print(os.path.getsize(D+'/../assets14.js'))
    if len(sys.argv)>1:
        for i in range(2):
            y=0;P=Image.new('RGB',(2000,2000),(70,100,150))
            for n,S in(prev[:5]if i==0 else prev[5:]):
                if n=='st_stage' :continue
                P.paste(S,(0 if i==0 or y<1990 else 0,y),S);y+=S.height+4
                if y>1900:break
            P.save(f'{sys.argv[1]}{i}.png')
        w=0
        P=Image.new('RGB',(2000,1500),(70,100,150));x=y=mh=0
        for n,S in prev[5:]:
            if x+S.width>2000:x=0;y+=mh+4;mh=0
            P.paste(S,(x,y),S);x+=S.width+6;mh=max(mh,S.height)
        P.save(sys.argv[1]+'1.png');prev[0][1].save(sys.argv[1]+'s.png')
main()
