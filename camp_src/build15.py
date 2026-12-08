import numpy as np,glob,json,io,base64
from PIL import Image
from scipy import ndimage as ndi
P='/home/claude/lochy-i-potwory/assets.js'
s=open(P).read();J=json.loads(s[len('window.ASSETS='):].rstrip().rstrip(';'))
def L(k):return Image.open(glob.glob('/mnt/user-data/attachments/*/'+k+'*')[0]).convert('RGB')
K={'walk':'dce21893','cast':'3fc4e0d3','slam':'47451dd0','drain':'8ac5bda0','hit':'864e4fa0','stun':'77054d73','die':'276f0cd5','pow':'a5c2475b','idle':'ca9f2be2'}
def cells(im):
    cw=im.width/4;ch=im.height/2;return [(int(c*cw),int(r*ch),int((c+1)*cw),int((r+1)*ch)) for r in range(2) for c in range(4)]
def mk(im,box):
    sub=im.crop(box);a0=np.array(sub).astype(float);bc=np.median(np.concatenate([a0[:5].reshape(-1,3),a0[-5:].reshape(-1,3)]),0)
    dist=np.sqrt(((a0-bc)**2).sum(2));bg=dist<55
    ring=ndi.binary_dilation(bg,iterations=2)&~bg&(dist<120)
    fg=~(bg|ring);fg=ndi.binary_opening(fg,iterations=1)
    a=np.array(sub.convert('RGBA'));a[...,3]=np.where(fg,255,0);return Image.fromarray(a)
def bb(f):
    ys,xs=np.nonzero(np.array(f)[...,3]>0);return xs.min(),ys.min(),xs.max()+1,ys.max()+1
SRC={n:[mk(L(k),b) for b in cells(L(k))] for n,k in K.items()}
b0=bb(SRC['idle'][0]);SM=150/(b0[3]-b0[1])
def down(im,W,H):
    a=np.array(im).astype(float);al=a[...,3:4]/255;pm=np.concatenate([a[...,:3]*al,a[...,3:4]],2)
    ch=[np.array(Image.fromarray(pm[...,i].astype('float32'),'F').resize((W,H),Image.BOX)) for i in range(4)]
    o=np.stack(ch,2);A=o[...,3:4];rgb=np.where(A>1,o[...,:3]/np.maximum(A/255,1e-3),0)
    A=np.where(A>110,255,np.where(A>40,A*1.6,0)).clip(0,255)
    return Image.fromarray(np.concatenate([rgb.clip(0,255),A],2).astype('uint8'),'RGBA')
def build(asset,n):
    fr=SRC[n];ub=[bb(f) for f in fr];y0=min(b[1] for b in ub);y1=max(b[3] for b in ub);m=max(max(abs(b[0]-fr[0].width/2),abs(b[2]-fr[0].width/2)) for b in ub)
    cx=fr[0].width/2;items=[f.crop((int(cx-m),y0,int(cx+m),y1)) for f in fr]
    W=round(2*m*SM);H=round((y1-y0)*SM)
    sh=Image.new('RGBA',(W*8,H))
    for i,c in enumerate(items):sh.alpha_composite(down(c,W,H),(i*W,0))
    q=sh.quantize(colors=140,method=Image.Quantize.FASTOCTREE,dither=Image.Dither.NONE).convert('RGBA');qa=np.array(q);qa[...,3]=np.array(sh)[...,3];q=Image.fromarray(qa)
    b=io.BytesIO();q.save(b,'PNG',optimize=True)
    J[asset]={'u':'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode(),'w':W,'h':H,'n':8,'hr':3};print(asset,W,H,len(b.getvalue())//1024,'KB');return sh
sh={}
sh['boneking']=build('boneking','walk')
for n in ['cast','slam','drain','hit','stun','die','pow']:sh['bk_'+n]=build('bk_'+n,n)
open(P,'w').write('window.ASSETS='+json.dumps(J,separators=(',',':'))+';')
H=max(s.height for s in sh.values());cs=Image.new('RGBA',(max(s.width for s in sh.values()),H*len(sh)),(60,60,70,255))
for i,s_ in enumerate(sh.values()):cs.alpha_composite(s_,(0,i*H))
cs.save('cp/king_all.png');print(cs.size)
