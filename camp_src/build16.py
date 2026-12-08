import numpy as np,glob,json,io,base64
from PIL import Image
from scipy import ndimage as ndi
P='/home/claude/lochy-i-potwory/assets.js'
s=open(P).read();J=json.loads(s[len('window.ASSETS='):].rstrip().rstrip(';'))
def L(k):return Image.open(glob.glob('/mnt/user-data/attachments/*/'+k+'*')[0]).convert('RGB')
K={'walk':'71a96971','idle':'574eedf8','hit':'b5dd1364','stun':'ed2c5c5a','web':'5007e4a2','die':'55e66485','pow':'676aa7dd','acid':'198fe9c3','lunge':'b221ab84'}
def cells(im):
    cw=im.width/4;ch=im.height/2;return [(int(c*cw),int(r*ch),int((c+1)*cw),int((r+1)*ch)) for r in range(2) for c in range(4)]
def mk(im,box,fade=False,mag=False):
    sub=im.crop(box);a0=np.array(sub).astype(float);bc=np.median(np.concatenate([a0[:5].reshape(-1,3),a0[-5:].reshape(-1,3)]),0)
    dist=np.sqrt(((a0-bc)**2).sum(2));bg=dist<50
    ring=ndi.binary_dilation(bg,iterations=2)&~bg&(dist<100)
    fg=~(bg|ring)
    if mag:
        R,G,B=a0[...,0],a0[...,1],a0[...,2];fg&=~((R>70)&(B>0.5*R)&(G<0.42*R)&(B<1.4*R)&(ndi.binary_dilation(bg,iterations=14)))
    fg=ndi.binary_opening(fg,iterations=1)
    a=np.array(sub.convert('RGBA'));al=np.where(fg,255,0).astype(float)
    if fade:
        w=sub.width;ramp=np.clip((w-1-np.arange(w))/28,0,1);al=al*ramp[None,:]
    a[...,3]=al.astype('uint8');return Image.fromarray(a)
def bb(f):
    ys,xs=np.nonzero(np.array(f)[...,3]>0);return xs.min(),ys.min(),xs.max()+1,ys.max()+1
SRC={}
for n,k in K.items():
    im=L(k);SRC[n]=[mk(im,b,fade=(n=='web'),mag=(n=='acid')) for b in cells(im)]
b0=bb(SRC['walk'][0]);SM=150/(b0[2]-b0[0]);print('idle bbox',b0,'SM',SM)
GY1=max(bb(f)[3] for fr in SRC.values() for f in fr)
def down(im,W,H):
    a=np.array(im).astype(float);al=a[...,3:4]/255;pm=np.concatenate([a[...,:3]*al,a[...,3:4]],2)
    ch=[np.array(Image.fromarray(pm[...,i].astype('float32'),'F').resize((W,H),Image.BOX)) for i in range(4)]
    o=np.stack(ch,2);A=o[...,3:4];rgb=np.where(A>1,o[...,:3]/np.maximum(A/255,1e-3),0)
    A=np.where(A>110,255,np.where(A>40,A*1.6,0)).clip(0,255)
    return Image.fromarray(np.concatenate([rgb.clip(0,255),A],2).astype('uint8'),'RGBA')
MAXW=0
def build(asset,n,col=96):
    fr=SRC[n];ub=[bb(f) for f in fr];y0=min(b[1] for b in ub);y1=GY1;cx=fr[0].width/2
    m=max(max(abs(b[0]-cx),abs(b[2]-cx)) for b in ub)
    items=[f.crop((int(cx-m),y0,int(cx+m),y1)) for f in fr]
    W=round(2*m*SM);H=round((y1-y0)*SM)
    sh=Image.new('RGBA',(W*8,H))
    for i,c in enumerate(items):sh.alpha_composite(down(c,W,H),(i*W,0))
    q=sh.quantize(colors=col,method=Image.Quantize.FASTOCTREE,dither=Image.Dither.NONE).convert('RGBA');qa=np.array(q);qa[...,3]=np.array(sh)[...,3];q=Image.fromarray(qa)
    b=io.BytesIO();q.save(b,'PNG',optimize=True)
    J[asset]={'u':'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode(),'w':W,'h':H,'n':8,'hr':3};print(asset,W,H,len(b.getvalue())//1024,'KB');return sh
sh={}
NM={'walk':'spq','idle':'sp_idle','hit':'sp_hit','stun':'sp_stun','web':'sp_web','die':'sp_die','pow':'sp_pow','acid':'sp_acid','lunge':'sp_lunge'}
for n,a in NM.items():sh[a]=build(a,n)
open(P,'w').write('window.ASSETS='+json.dumps(J,separators=(',',':'))+';')
H=max(s.height for s in sh.values());cs=Image.new('RGBA',(max(s.width for s in sh.values()),H*len(sh)),(60,60,70,255))
for i,s_ in enumerate(sh.values()):cs.alpha_composite(s_,(0,i*H))
cs.save('/tmp/claude-0/s/542397799319/scratchpad/cp/spider_all.png');print(cs.size)
