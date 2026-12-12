import numpy as np,io,base64,json
from PIL import Image
D='../destr_src/'
# name, file, game width of intact object (px in sprite space), anchor frame width measured automatically
SH=[('d_bar','barrel_break.jpg',46),('d_exp','barrel_explode.jpg',46),('d_chest','chest_break.jpg',64),('d_crate','crate_break.jpg',61),('d_skel','skel_pop.jpg',46)]
def key(im):
    a=np.asarray(im.convert('RGB')).astype(np.float32);r,g,b=a[...,0],a[...,1],a[...,2]
    m=np.minimum(r,b)-g
    al=1-np.clip((m-70)/110,0,1)
    sp=np.maximum(0,m)*(al>0)
    r2=r-sp*.85;b2=b-sp*.85
    out=np.stack([np.clip(r2,0,255),g,np.clip(b2,0,255),al*255],-1)
    return out
def bbox(al,th=40):
    ys,xs=np.where(al>th)
    return (xs.min(),ys.min(),xs.max(),ys.max()) if len(xs) else None
out={}
for name,fn,gw in SH:
    im=Image.open(D+fn);W,H=im.size;cw,ch=W//3,H//2
    A=key(im)
    fr=[A[(i//3)*ch:(i//3+1)*ch,(i%3)*cw:(i%3+1)*cw] for i in range(6)]
    b0=bbox(fr[0][...,3]);objw=b0[2]-b0[0]+1;s=gw/objw
    base=b0[3]  # ground line of intact object in frame1
    # row2 frames: align pile (frame 6) bottom to base
    b5=bbox(fr[5][...,3]);dy2=base-b5[3]
    top=0;bot=base+8
    FW=int(round(cw*s));FH=int(round((bot-top)*s))
    strip=Image.new('RGBA',(FW*6,FH),(0,0,0,0))
    for i,f in enumerate(fr):
        dy=dy2 if i>=3 else 0
        canvas=np.zeros((bot-top,cw,4),np.float32)
        for y in range(bot-top):
            sy=y+top-dy
            if 0<=sy<ch:canvas[y]=f[sy]
        # premultiplied resize
        pm=canvas.copy();pm[...,:3]*=pm[...,3:]/255
        ims=[Image.fromarray(pm[...,c].astype(np.float32),mode='F').resize((FW,FH),Image.LANCZOS) for c in range(4)]
        arr=np.stack([np.asarray(x) for x in ims],-1)
        al=np.clip(arr[...,3],0,255);rgb=arr[...,:3]/np.maximum(al[...,None],1)*255
        al=np.where(al<60,0,np.minimum(255,al*1.15))
        res=np.concatenate([np.clip(rgb,0,255),al[...,None]],-1).astype(np.uint8)
        strip.paste(Image.fromarray(res,'RGBA'),(i*FW,0))
    buf=io.BytesIO();strip.save(buf,'PNG',optimize=True)
    out[name]={'u':'data:image/png;base64,'+base64.b64encode(buf.getvalue()).decode(),'w':FW,'h':FH,'n':6,'hr':2}
    strip.save(D+name+'_strip.png');print(name,FW,FH,len(buf.getvalue()),'scale %.3f'%s)
open('../assets4.js','w').write('window.ASSETS=Object.assign(window.ASSETS||{},'+json.dumps(out,separators=(',',':'))+');')
