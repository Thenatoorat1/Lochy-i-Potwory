import numpy as np, json, io, base64, glob
from PIL import Image
from scipy import ndimage as ndi
def LA(f):return Image.open(glob.glob('/mnt/user-data/attachments/*/'+f+'*')[0]).convert('RGB')
P='/home/claude/lochy-i-potwory/assets.js'
s=open(P).read();J=json.loads(s[len('window.ASSETS='):].rstrip().rstrip(';'))
def road(f,vertical,target):
    im=LA(f).crop((84,84,1172,1172))      # inside black frame
    n=1088
    a=np.array(im).astype(float)
    ax=0 if vertical else 1   # roll along road direction
    h=n//2
    w=np.sin(np.pi*(np.arange(n)+.5)/n)
    W=(w[:,None,None] if vertical else w[None,:,None])
    a=a*W+np.roll(a,h,axis=ax)*(1-W)
    r,g,b=a[...,0],a[...,1],a[...,2]
    dirt=(r>g*1.04)&(r>90)
    pw=((16,16),(0,0)) if vertical else ((0,0),(16,16))
    dirt=np.pad(dirt,pw,mode='wrap')
    dirt=ndi.binary_opening(dirt,iterations=2)
    lab,k=ndi.label(dirt);sz=ndi.sum(dirt,lab,range(1,k+1));dirt=lab==(1+int(np.argmax(sz)))
    dirt=ndi.binary_fill_holes(ndi.binary_closing(dirt,iterations=3))
    dirt=dirt[16:-16] if vertical else dirt[:,16:-16]
    ys,xs=np.nonzero(dirt)
    ext=(xs.max()-xs.min()) if vertical else (ys.max()-ys.min())
    cen=(xs.min()+xs.max())/2 if vertical else (ys.min()+ys.max())/2
    units=n*target/ext            # tile size in 32-unit coords so road is `target` wide
    px=int(round(units*2))        # Q=2
    rgba=np.dstack([a,dirt*255]).astype(np.uint8)
    # crop so road centre is exactly at tile centre across the axis
    off=int(round(cen-n/2))
    rgba=np.roll(rgba,-off,axis=1 if vertical else 0)
    pre=rgba.astype(float);al=pre[...,3:]/255;pre[...,:3]*=al
    ch=[np.array(Image.fromarray(np.clip(pre[...,i],0,255).astype(np.uint8)).resize((px,px),Image.BOX)).astype(float) for i in range(4)]
    rr=np.dstack(ch);A=rr[...,3:];rgb=np.where(A>0,rr[...,:3]/np.maximum(A/255,1e-3),0)
    out=Image.fromarray(np.dstack([np.clip(rgb,0,255),np.where(A>110,255,0)]).astype(np.uint8),'RGBA')
    print(f,'ext',ext,'units',round(units,1),out.size);return out
for name,f,v in (('roadv','49c48b31',True),('roadh','06463069',False)):
    o=road(f,v,64)
    b=io.BytesIO();o.save(b,'PNG',optimize=True)
    J[name]={'u':'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode(),'w':o.width,'h':o.height,'n':1,'hr':2}
    o.save(f'out3_{name}.png')
open(P,'w').write('window.ASSETS='+json.dumps(J,separators=(',',':'))+';')
