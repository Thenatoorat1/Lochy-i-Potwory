import numpy as np, json, io, base64
from PIL import Image
from scipy import ndimage as ndi
from key import *
OUT={}   # name -> list of PIL RGBA frames (n frames side by side)
def clean(im,box,drop=None,shadow=None):
    """crop box from RGB image, key bg, despill, return RGBA np (full-res)"""
    a=np.array(im.crop(box)).astype(float)
    bg=bgmask(im.crop(box))
    if drop:
        for (x0,y0,x1,y1) in drop:bg[y0:y1,x0:x1]=True
    fg=~bg
    fg=ndi.binary_opening(fg,iterations=1)
    lab,n=ndi.label(fg);sz=ndi.sum(fg,lab,range(1,n+1))
    fg=np.isin(lab,[i+1 for i,s in enumerate(sz) if s>60])
    fg=ndi.binary_fill_holes(fg) if False else fg
    fg=ndi.binary_erosion(fg,iterations=1)
    # despill: pinkish pixels near edge take colour of nearest clean pixel
    clean_=ndi.binary_erosion(fg,iterations=3)
    r,g,b=a[...,0],a[...,1],a[...,2]
    pink=(np.minimum(r,b)-g>6)&(~clean_)&fg
    if pink.any():
        _,(iy,ix)=ndi.distance_transform_edt(~clean_,return_indices=True)
        for c in range(3):a[...,c]=np.where(pink,a[iy,ix,c],a[...,c])
    return np.dstack([a,fg*255]).astype(np.uint8)
def crop_alpha(arr):
    ys,xs=np.nonzero(arr[...,3]>0);return arr[ys.min():ys.max()+1,xs.min():xs.max()+1],(xs.min(),ys.min())
def down(arr,scale):
    h,w=arr.shape[:2];nw,nh=max(1,round(w*scale)),max(1,round(h*scale))
    f=arr.astype(float);al=f[...,3:]/255;pre=np.dstack([f[...,:3]*al,f[...,3:]])
    ch=[np.array(Image.fromarray(np.clip(pre[...,i],0,255).astype(np.uint8)).resize((nw,nh),Image.BOX)).astype(float) for i in range(4)]
    r=np.dstack(ch);A=r[...,3:]
    rgb=np.where(A>0,r[...,:3]/np.maximum(A/255,1e-3),0)
    return Image.fromarray(np.dstack([np.clip(rgb,0,255),np.where(A>100,255,0)]).astype(np.uint8),'RGBA')
def shadow_under(im,rw=.8,h=5,al=70):
    w,hh=im.size;out=Image.new('RGBA',(w,hh+h//2+1),(0,0,0,0))
    sh=np.zeros((hh+h//2+1,w),np.uint8);cy=hh-1;cx=w/2
    yy,xx=np.mgrid[0:sh.shape[0],0:w]
    e=((xx-cx)/(w*rw/2))**2+((yy-cy)/(h/2))**2<=1
    sh[e]=al
    s=Image.fromarray(np.dstack([np.zeros_like(sh),np.zeros_like(sh),np.zeros_like(sh),sh]),'RGBA')
    out.alpha_composite(s);out.alpha_composite(im,(0,0));return out
def save(name,frames):OUT[name]=frames
env=load('env')
# grass tiles
cells=[(17,164),(176,164),(335,164),(494,164),(17,323),(176,323)]
names=['g00','g01','g02','g03','g10','g11']
for n,(x,y) in zip(names,cells):
    t=np.array(env.crop((x+4,y+4,x+154,y+154)).resize((64,64),Image.BOX)).astype(float)
    w=np.sin(np.pi*(np.arange(64)+.5)/64);W2=np.outer(w,w)[...,None]
    t=t*W2+np.roll(t,(32,32),(0,1))*(1-W2)
    save(n,[Image.fromarray(np.dstack([np.clip(t,0,255),np.full((64,64,1),255)]).astype(np.uint8),'RGBA')])
# dense foliage tile (row3 col2)
save('gdense',[env.crop((176+4,481+4,176+154,481+154)).resize((64,64),Image.BOX).convert('RGBA')])
# env objects
def obj(name,box,scale,shadow=True,rw=.8,h=6):
    arr=clean(env,box);arr,_=crop_alpha(arr);im=down(arr,scale)
    if shadow:im=shadow_under(im,rw,h,70)
    save(name,[im]);print(name,im.size)
obj('tree1',(689,161,931,419),.62,True,.7,16)
obj('tree2',(946,161,1139,419),.62,True,.7,16)
obj('pine',(1147,161,1326,419),.62,True,.7,16)
obj('rock1',(687,438,938,639),.486,True,.9,12)
obj('rock2',(969,491,1121,606),.486,True,.9,10)
obj('rock3',(1166,468,1309,608),.486,True,.9,10)
# tents
gi=load('guild')
arr=clean(gi,(40,250,990,1000));arr,_=crop_alpha(arr);im=down(arr,.26);save('guild',[shadow_under(im,.95,16,60)]);print('guild',im.size)
st=load('stalls')
arr=clean(st,(870,112,1330,445),drop=[(0,0,110,6)]);arr,_=crop_alpha(arr);im=down(arr,.52);save('tent',[shadow_under(im,.95,16,60)]);print('tent',im.size)
arr=clean(st,(575,120,850,430));arr,_=crop_alpha(arr);im=down(arr,.66);save('shop',[shadow_under(im,.9,14,60)]);print('shop',im.size)
# smith composite: anvil + awning (forge animated separately). work in stalls-image coords at scale .30
SC=.60
full=clean(st,(20,115,530,420))  # coords offset (20,115)
ox,oy=20,115
# anvil: x 28..172 ; awning: x>=316
def part(x0,x1):
    p=full.copy();m=np.zeros(p.shape[:2],bool);m[:,max(0,x0-ox):x1-ox]=True;p[...,3]=np.where(m,p[...,3],0);return p
anv=part(20,176);awn=part(314,531)
# composite on common canvas: src region x 28..520 y 125..405
X0,X1,Y0,Y1=26,522,122,408
can=np.zeros((Y1-Y0,X1-X0,4),np.uint8)
for p in (anv,awn):
    sub=p[Y0-oy:Y1-oy,X0-ox:X1-ox];m=sub[...,3]>0;can[m]=sub[m]
im=down(can,SC);save('smith',[shadow_under(im,.98,16,60)]);print('smith',im.size,'bottom src',Y1)
# forge animated (frames from forge sheet) -> scale so ring matches composite scale
fg=load('forge');FW=512;fr=[]
for i in range(4):
    arr=clean(fg,(i*FW,0,(i+1)*FW,512));fr.append(arr)
# common window = union bbox
ys=[np.nonzero(a[...,3]>0) for a in fr]
x0=min(y[1].min() for y in ys);x1=max(y[1].max() for y in ys);y0=min(y[0].min() for y in ys);y1=max(y[0].max() for y in ys)
fs=.201
forge=[down(a[y0:y1+1,x0:x1+1],fs) for a in fr];save('forge',forge);print('forge',forge[0].size,(x0,x1,y0,y1))
# campfire frames
cf=load('fire');fr=[]
for i in range(4):fr.append(clean(cf,(i*512,0,(i+1)*512,512)))
ys=[np.nonzero(a[...,3]>0) for a in fr]
x0=min(y[1].min() for y in ys);x1=max(y[1].max() for y in ys);y0=min(y[0].min() for y in ys);y1=max(y[0].max() for y in ys)
fire=[down(a[y0:y1+1,x0:x1+1],.276) for a in fr];save('campfire',fire);print('fire',fire[0].size)
# write to assets.js
P='/home/claude/lochy-i-potwory/assets.js'
s=open(P).read();J=json.loads(s[len('window.ASSETS='):].rstrip().rstrip(';'))
for k,fr in OUT.items():
    w,h=fr[0].size;sh=Image.new('RGBA',(w*len(fr),h),(0,0,0,0))
    for i,f in enumerate(fr):sh.paste(f,(i*w,0))
    b=io.BytesIO();sh.save(b,'PNG',optimize=True)
    J[k]={'u':'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode(),'w':w,'h':h,'n':len(fr),'hr':2}
    sh.save(f'out_{k}.png')
open(P,'w').write('window.ASSETS='+json.dumps(J,separators=(',',':'))+';')
print('ok',len(OUT))
