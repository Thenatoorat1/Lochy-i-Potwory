import numpy as np,glob,json,io,base64,sys
sys.path.insert(0,'/home/claude/lochy-i-potwory/camp_src')
from key import bgmask
from PIL import Image
from scipy import ndimage as ndi
P='/home/claude/lochy-i-potwory/assets.js'
s=open(P).read();J=json.loads(s[len('window.ASSETS='):].rstrip().rstrip(';'))
def L(k):return Image.open(glob.glob('/mnt/user-data/attachments/*/'+k+'*')[0]).convert('RGB')
def cells(im,row,bands):
    y0,y1=bands[row];cw=im.width/8;return [(int(i*cw),y0,int((i+1)*cw),y1) for i in range(8)]
def mask(im):
    a0=np.array(im).astype(float);bc=np.median(np.concatenate([a0[:6].reshape(-1,3),a0[-6:].reshape(-1,3)]),0);bg=np.sqrt(((a0-bc)**2).sum(2))<80;lab,n=ndi.label(bg);edge=set(lab[0,:])|set(lab[-1,:])|set(lab[:,0])|set(lab[:,-1]);edge.discard(0)
    fg=~bg
    fg=ndi.binary_opening(fg,iterations=1)
    return fg
SRC=[('c76a18f5',1,[(0,470),(470,941)]),('a21f268a',0,[(0,470),(470,941)])]
frames=[]
for k,row,bands in SRC:
    im=L(k);rows=[]
    for c in cells(im,row,bands):
        sub=im.crop(c);fg=mask(sub);a=np.array(sub.convert('RGBA'));r_,g_,b_=[a[...,i].astype(int) for i in range(3)]
        ring=fg&~ndi.binary_erosion(fg,iterations=2);bad=(b_>.7*r_)&(b_>g_+35);fg=fg&~bad
        fg=ndi.binary_opening(fg,iterations=1);fg=ndi.binary_erosion(fg,iterations=1)|(fg&ndi.binary_erosion(fg,iterations=1))
        a[...,3]=np.where(fg,255,0);rows.append(Image.fromarray(a))
    frames.append(rows)
def bb(rows):
    X0=Y0=10**9;X1=Y1=0
    for f in rows:
        ys,xs=np.nonzero(np.array(f)[...,3]>0);X0=min(X0,xs.min());X1=max(X1,xs.max());Y0=min(Y0,ys.min());Y1=max(Y1,ys.max())
    return X0,Y0,X1+1,Y1+1
bs=[bb(r) for r in frames];gx0=min(b[0] for b in bs);gx1=max(b[2] for b in bs);H=max(b[3]-b[1] for b in bs)
out=[]
for rows,b in zip(frames,bs):
    for f in rows:
        c=f.crop((gx0,b[1],gx1,b[3]));cv=Image.new('RGBA',(gx1-gx0,H));cv.alpha_composite(c,(0,H-c.height));out.append(cv)
tgt=192;sc=tgt/H;W=round((gx1-gx0)*sc);Ht=tgt
def down(im):
    a=np.array(im).astype(float);al=a[...,3:4]/255;pm=np.concatenate([a[...,:3]*al,a[...,3:4]],2)
    ch=[np.array(Image.fromarray(pm[...,i].astype('float32'),'F').resize((W,Ht),Image.BOX)) for i in range(4)]
    o=np.stack(ch,2);A=o[...,3:4];rgb=np.where(A>1,o[...,:3]/np.maximum(A/255,1e-3),0)
    A=np.where(A>110,255,np.where(A>40,A*1.6,0)).clip(0,255)
    return Image.fromarray(np.concatenate([rgb.clip(0,255),A],2).astype('uint8'),'RGBA')
fr=[down(f) for f in out]
sh=Image.new('RGBA',(W*16,Ht))
for i,f in enumerate(fr):sh.alpha_composite(f,(i*W,0))
b=io.BytesIO();sh.save(b,'PNG',optimize=True)
J['demon']={'u':'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode(),'w':W,'h':Ht,'n':16,'hr':3}
open(P,'w').write('window.ASSETS='+json.dumps(J,separators=(',',':'))+';')
cs=Image.new('RGBA',(W*8,Ht*2),(60,60,70,255))
for i,f in enumerate(fr):cs.alpha_composite(f,((i%8)*W,(i//8)*Ht))
cs.save('cp/demon.png');print(W,Ht,len(b.getvalue()))
