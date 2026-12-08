import numpy as np,glob,json,io,base64
from PIL import Image
from scipy import ndimage as ndi
P='/home/claude/lochy-i-potwory/assets.js'
s=open(P).read();J=json.loads(s[len('window.ASSETS='):].rstrip().rstrip(';'))
def L(k):return Image.open(glob.glob('/mnt/user-data/attachments/*/'+k+'*')[0]).convert('RGB')
IM={k:L(k) for k in ['c76a18f5','a21f268a','87bba0b2','db7d099a','f912f99f','d25861ba','80c3924d']}
def grid(k,cols,bands,rows,inset=0):
    im=IM[k];cw=im.width/cols;out=[]
    for r in rows:
        y0,y1=bands[r]
        for i in range(cols):out.append((int(i*cw)+inset,y0+inset,int((i+1)*cw)-inset,y1-inset))
    return k,out
def hitgrid():
    im=IM['80c3924d'];x0,x1,y0,y1=20,2152,198,576;cw=(x1-x0)/8;return '80c3924d',[(int(x0+i*cw)+8,y0+8,int(x0+(i+1)*cw)-8,y1-8) for i in range(8)]
def mk(k,box):
    sub=IM[k].crop(box);a0=np.array(sub).astype(float);bc=np.median(np.concatenate([a0[:6].reshape(-1,3),a0[-6:].reshape(-1,3)]),0)
    bg=np.sqrt(((a0-bc)**2).sum(2))<80;fg=~bg
    a=np.array(sub.convert('RGBA'));r_,g_,b_=[a[...,i].astype(int) for i in range(3)]
    fg=fg&~((b_>.7*r_)&(b_>g_+35));fg=ndi.binary_opening(fg,iterations=1);fg=ndi.binary_erosion(fg,iterations=1)|(fg&ndi.binary_erosion(fg,iterations=1))
    a[...,3]=np.where(fg,255,0);return Image.fromarray(a)
def bb(f):
    ys,xs=np.nonzero(np.array(f)[...,3]>0);return xs.min(),ys.min(),xs.max()+1,ys.max()+1
B2=[(0,470),(470,941)];B3=[(0,314),(314,628),(628,941)];BG=[(0,543),(543,1086)]
def prep(src):
    k,boxes=src;return [mk(k,b) for b in boxes]
SRC={
 'walk':prep(grid('c76a18f5',8,B2,[1])),'idle':prep(grid('c76a18f5',8,B2,[0])),
 'cast':prep(grid('a21f268a',8,B2,[0])),'wave':prep(grid('a21f268a',8,B2,[1])),
 'run':prep(grid('87bba0b2',8,B2,[0])),'swipe':prep(grid('87bba0b2',8,B2,[1])),
 'jump':prep(grid('db7d099a',8,B3,[0])),'roar':prep(grid('db7d099a',8,B3,[1])),'die':prep(grid('db7d099a',8,B3,[2])),
 'pow':prep(grid('f912f99f',4,BG,[0,1])),'stun':prep(grid('d25861ba',4,BG,[0,1])),'hit':prep(hitgrid())}
# main scale from walk+cast union (as before)
def union(frs):
    b=[bb(f) for f in frs];return min(x[0] for x in b),min(x[1] for x in b),max(x[2] for x in b),max(x[3] for x in b)
u1=union(SRC['walk']);u2=union(SRC['cast']);Hmain=max(u1[3]-u1[1],u2[3]-u2[1]);SM=192/Hmain
h_ref=bb(SRC['idle'][0]);h_ref=h_ref[3]-h_ref[1]
NORM={'pow':1,'stun':1,'hit':1}
def scale_for(name):
    if name in NORM:
        b=bb(SRC[name][0]);return SM*h_ref/(b[3]-b[1])
    return SM
def down(im,sc,W,H):
    a=np.array(im).astype(float);al=a[...,3:4]/255;pm=np.concatenate([a[...,:3]*al,a[...,3:4]],2)
    ch=[np.array(Image.fromarray(pm[...,i].astype('float32'),'F').resize((W,H),Image.BOX)) for i in range(4)]
    o=np.stack(ch,2);A=o[...,3:4];rgb=np.where(A>1,o[...,:3]/np.maximum(A/255,1e-3),0)
    A=np.where(A>110,255,np.where(A>40,A*1.6,0)).clip(0,255)
    return Image.fromarray(np.concatenate([rgb.clip(0,255),A],2).astype('uint8'),'RGBA')
def build(asset,names):
    frs=[];scs=[]
    for n in names:
        for f in SRC[n]:frs.append(f);scs.append(scale_for(n))
    # per-frame canvas in source px centred on cell centre
    out=[];
    cx=frs[0].width/2
    m=max(max(abs(bb(f)[0]-f.width/2),abs(bb(f)[2]-f.width/2)) for f in frs)
    ymin=[];
    # union per name for y
    res=[];maxH=0;items=[]
    for n in names:
        u=union(SRC[n]);
        for f in SRC[n]:
            sc=scale_for(n);c=f.crop((int(f.width/2-m),u[1],int(f.width/2+m),u[3]));items.append((c,sc))
    W=round(2*m*SM);H=max(round(c.height*sc) for c,sc in items)
    sh=Image.new('RGBA',(W*len(items),H))
    for i,(c,sc) in enumerate(items):
        w=round(c.width*sc);h=round(c.height*sc);d=down(c,sc,w,h)
        sh.alpha_composite(d,(i*W+(W-w)//2,H-h))
    q=sh.quantize(colors=160,method=Image.Quantize.FASTOCTREE,dither=Image.Dither.NONE).convert('RGBA')
    A=np.array(sh)[...,3];qa=np.array(q);qa[...,3]=A;q=Image.fromarray(qa)
    b=io.BytesIO();q.save(b,'PNG',optimize=True)
    J[asset]={'u':'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode(),'w':W,'h':H,'n':len(items),'hr':3}
    print(asset,W,H,len(items),len(b.getvalue())//1024,'KB')
    return sh
sheets={}
sheets['demon']=build('demon',['walk','cast'])
for nm in ['hit','pow','stun','jump','die','wave','run','swipe','roar']:sheets['dm_'+nm]=build('dm_'+nm,[nm])
open(P,'w').write('window.ASSETS='+json.dumps(J,separators=(',',':'))+';')
H=max(s.height for s in sheets.values());cs=Image.new('RGBA',(max(s.width for s in sheets.values()),H*len(sheets)),(60,60,70,255))
for i,s in enumerate(sheets.values()):cs.alpha_composite(s,(0,i*H))
cs.save('cp/demon_all.png');print(cs.size)
