exec(open('build.py').read().split("env=load('env')")[0])
import colorsys
A3='/mnt/user-data/attachments/0a9887b6-fe83-529b-969d-100d7b3f443b/'
def L3(f):return Image.open(A3+f+'-image.png').convert('RGB')
def sheet_frames(im,cols,rows,scale,anchor='bbox',align='bottom',minbig=1500,shadow=None):
    W,H=im.size;a=np.array(im).astype(float);bg=bgmask(im)
    fg=ndi.binary_opening(~bg,iterations=1);fg=ndi.binary_erosion(fg,iterations=1)
    lab,n=ndi.label(fg);sz=ndi.sum(fg,lab,range(1,n+1))
    fg=np.isin(lab,[i+1 for i,s in enumerate(sz) if s>25])
    big=np.isin(lab,[i+1 for i,s in enumerate(sz) if s>minbig]);lb,nb=ndi.label(big)
    cms=ndi.center_of_mass(big,lb,range(1,nb+1));cw,ch=W/cols,H/rows
    ob=np.zeros(lb.shape,int)-1
    for j,(cy,cx) in enumerate(cms):ob[lb==j+1]=int(cy//ch)*cols+int(cx//cw)
    _,(iy,ix)=ndi.distance_transform_edt(ob<0,return_indices=True);own=ob[iy,ix]
    clean_=ndi.binary_erosion(fg,iterations=3);r,g,b=a[...,0],a[...,1],a[...,2]
    pink=(np.minimum(r,b)-g>6)&(~clean_)&fg
    _,(jy,jx)=ndi.distance_transform_edt(~clean_,return_indices=True)
    for c in range(3):a[...,c]=np.where(pink,a[jy,jx,c],a[...,c])
    rgba=np.dstack([a,fg*255]).astype(np.uint8);fr=[]
    for i in range(cols*rows):
        m=fg&(own==i);ys,xs=np.nonzero(m)
        y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max()
        sub=rgba[y0:y1+1,x0:x1+1].copy();sub[...,3]=np.where(m[y0:y1+1,x0:x1+1],255,0)
        if anchor=='feet':
            lo=ys>=y1-(y1-y0)*.12;ax=int(np.median(xs[lo]))-x0
        else:ax=(x1-x0)//2
        fr.append((down(sub,scale),round(ax*scale)))
    Lw=max(f[1] for f in fr);Rw=max(f[0].width-f[1] for f in fr);Hm=max(f[0].height for f in fr)
    out=[]
    for f,ax in fr:
        c=Image.new('RGBA',(Lw+Rw,Hm),(0,0,0,0));y=Hm-f.height if align=='bottom' else (Hm-f.height)//2
        c.paste(f,(Lw-ax,y),f);out.append(c)
    return out

import glob
def LA(f):return Image.open(glob.glob('/mnt/user-data/attachments/*/'+f+'*')[0]).convert('RGB')
P0='/home/claude/lochy-i-potwory/assets.js'
J0=json.loads(open(P0).read()[len('window.ASSETS='):].rstrip().rstrip(';'))
def ckey(im,box):
    a=np.array(im.crop(box)).astype(float);mx=a.max(2);mn=a.min(2)
    cand=(mn>=198)&(mx-mn<=16);lab,n=ndi.label(cand)
    edge=set(lab[0].tolist())|set(lab[-1].tolist())|set(lab[:,0].tolist())|set(lab[:,-1].tolist());edge.discard(0)
    bg=np.isin(lab,list(edge));fg=~bg
    fg=ndi.binary_opening(fg,iterations=1);lab,n=ndi.label(fg);sz=ndi.sum(fg,lab,range(1,n+1))
    fg=np.isin(lab,[i+1 for i,s in enumerate(sz) if s>200]);fg=ndi.binary_erosion(fg,iterations=1)
    arr=np.dstack([a,fg*255]).astype(np.uint8);ys,xs=np.nonzero(fg);return arr[ys.min():ys.max()+1,xs.min():xs.max()+1]
def prop(name,box,im,shadow=None):
    arr=ckey(im,box);h0=J0[name]['h']-(0 if not shadow else shadow[1]//2+1)
    sc=h0/arr.shape[0];o=down(arr,sc)
    if shadow:o=shadow_under(o,*shadow)
    save(name,[o]);print(name,o.size,J0[name]['w'],J0[name]['h'])
pr=LA('6bac9c6d')
prop('barrel',(40,30,520,700),pr);prop('crate',(540,30,1140,700),pr);prop('skull',(1200,200,1550,570),pr,(.8,4,60));prop('bones',(1590,200,2172,600),pr)
st=LA('2ee855cb');prop('stairs',(70,120,680,820),st)
dn=LA('2dde3be5')
for i,b in enumerate([(28,24,540,308),(584,24,1092,308),(1134,24,1648,308)]):
    save(f'floor{i}',[dn.crop(b).resize((192,128),Image.BOX).convert('RGBA')])
wb=[(20,384,325,678),(350,384,658,678),(685,384,990,678),(1018,384,1326,678),(1352,384,1656,678)]
for i,b in enumerate(wb):
    t=dn.crop(b).resize((192,182),Image.BOX).convert('RGBA').crop((0,0,192,100));save(f'wall{i}',[t])
gr=LA('dcccde06')
cx=[38,411,782,1155];cy=[22,352,673];cw,chh=345,312
def cell(r,c):return gr.crop((cx[c]+6,cy[r]+6,cx[c]+cw-6,cy[r]+chh-6)).resize((64,64),Image.BOX)
names=['g00','g01','g02','g03','g10','g11']
for n,(r,c) in zip(names,[(0,0),(0,1),(0,2),(0,3),(1,0),(1,1)]):
    t=np.array(cell(r,c)).astype(float)
    w=np.sin(np.pi*(np.arange(64)+.5)/64);W2=np.outer(w,w)[...,None]
    t=t*W2+np.roll(t,(32,32),(0,1))*(1-W2)
    save(n,[Image.fromarray(np.dstack([np.clip(t,0,255),np.full((64,64,1),255)]).astype(np.uint8),'RGBA')])
save('gdense',[cell(2,1).convert('RGBA')])
# icons
ic=LA('f39e4141')
X0=[14,532,1046,1562];Y0=[12,134,258,383,505,629]
def icon(p,r,c):
    x=X0[p]+c*121.5;y=Y0[r]
    b=(int(x+6),int(y+6),int(x+113),int(y+114))
    a=np.array(ic.crop(b)).astype(float);bg=bgmask(ic.crop(b));fg=~bg
    fg=ndi.binary_opening(fg,iterations=1);lab,n=ndi.label(fg);sz=ndi.sum(fg,lab,range(1,n+1))
    fg=np.isin(lab,[i+1 for i,s in enumerate(sz) if s>12])
    clean_=ndi.binary_erosion(fg,iterations=2);R,G,B=a[...,0],a[...,1],a[...,2]
    pink=(np.minimum(R,B)-G>8)&(~clean_)&fg
    _,(iy,ix)=ndi.distance_transform_edt(~clean_,return_indices=True)
    for k in range(3):a[...,k]=np.where(pink,a[iy,ix,k],a[...,k])
    arr=np.dstack([a,fg*255]).astype(np.uint8);ys,xs=np.nonzero(fg)
    arr=arr[ys.min():ys.max()+1,xs.min():xs.max()+1]
    h,w=arr.shape[:2];s=56/max(h,w);o=down(arr,s)
    c64=Image.new('RGBA',(64,64),(0,0,0,0));c64.paste(o,((64-o.width)//2,(64-o.height)//2),o);return c64
IC={}
jr=['r0','r1','r2','r3','r4','r5','r6','r7']
for i,k in enumerate(jr):IC['j_'+k]=icon(0,i//4,i%4)
for i,k in enumerate(['m0','m1','m2','m3','m4','m5']):IC['j_'+k]=icon(0,2+i//4,i%4) if i<4 else icon(0,3,i-4)
# row3: m0-m3 ; row4 cols0,1: m4,m5 ; cols2,3: e0,e1 ; row5: e2-e5
IC['j_m4']=icon(0,3,0);IC['j_m5']=icon(0,3,1);IC['j_e0']=icon(0,3,2);IC['j_e1']=icon(0,3,3)
for i,k in enumerate(['e2','e3','e4','e5']):IC['j_'+k]=icon(0,4,i)
for i,k in enumerate(['b0','b1','b2']):IC['c_'+k]=icon(0,5,i)
cl={1:'w',2:'m',3:'a'};sl=['w','he','to','ha','le','fe']
for p in (1,2,3):
    for r,s in enumerate(sl):
        for t in range(4):
            key=('w_'+cl[p]+str(t)) if s=='w' else ('a_'+cl[p]+s+str(t));IC[key]=icon(p,r,t)
for k,v in IC.items():save('it_'+k,[v])
print(len(IC))
P='/home/claude/lochy-i-potwory/assets.js'
s=open(P).read();J=json.loads(s[len('window.ASSETS='):].rstrip().rstrip(';'))
for k,fr in OUT.items():
    w,h=fr[0].size;sh=Image.new('RGBA',(w*len(fr),h),(0,0,0,0))
    for i,f in enumerate(fr):sh.paste(f,(i*w,0))
    b=io.BytesIO();sh.save(b,'PNG',optimize=True)
    J[k]={'u':'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode(),'w':w,'h':h,'n':len(fr),'hr':(1 if k.startswith('it_') else 2)}
    sh.save(f'out3_{k}.png')
open(P,'w').write('window.ASSETS='+json.dumps(J,separators=(',',':'))+';')
print('ok')
