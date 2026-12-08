import numpy as np,glob,json,io,base64,os
from PIL import Image
from scipy import ndimage as ndi
R='/home/claude/lochy-i-potwory/'
OUT=R+'assets2.js'
def L(k):return Image.open(glob.glob('/mnt/user-data/attachments/*/'+k+'*')[0]).convert('RGB')
# class -> tier -> attachment hash ; existing sheet for reference scale
SH={'warrior':{1:'4be69c9a',2:'991ab1d8',3:'f674a0c2'},'mage':{1:'8136cb16',3:'757a2b3e',2:'0311ce55'}}
TP={'warrior':'182fd0b8','mage':'6ba13d9f','archer':'abda8a29'}
REF={'warrior':('new_warrior',206),'mage':('new_mage',144)}
CL={'warrior':'w','mage':'m','archer':'a'}
def key(im,thr=60):
    a0=np.array(im).astype(float);bc=np.median(np.concatenate([a0[:6].reshape(-1,3),a0[-6:].reshape(-1,3)]),0)
    dist=np.sqrt(((a0-bc)**2).sum(2));bg=dist<thr
    ring=ndi.binary_dilation(bg,iterations=2)&~bg&(dist<110)
    fg=~(bg|ring);fg=ndi.binary_opening(fg,iterations=1)
    a=np.array(im.convert('RGBA'));a[...,3]=np.where(fg,255,0);return a
def down(a,W,H):
    al=a[...,3:4].astype(float)/255;pm=np.concatenate([a[...,:3].astype(float)*al,a[...,3:4].astype(float)],2)
    im=Image.fromarray(pm.astype('float32')[...,0],'F')
    ch=[np.array(Image.fromarray(pm[...,i].astype('float32'),'F').resize((W,H),Image.BOX)) for i in range(4)]
    o=np.stack(ch,2);A=o[...,3:4];rgb=np.where(A>1,o[...,:3]/np.maximum(A/255,1e-3),0)
    A=np.where(A>110,255,np.where(A>40,A*1.6,0)).clip(0,255)
    return np.concatenate([rgb.clip(0,255),A],2).astype('uint8')
def quant(arr,col):
    im=Image.fromarray(arr,'RGBA');q=im.quantize(colors=col,method=Image.Quantize.FASTOCTREE,dither=Image.Dither.NONE).convert('RGBA');qa=np.array(q);qa[...,3]=arr[...,3];return Image.fromarray(qa)
def enc(im):
    b=io.BytesIO();im.save(b,'PNG',optimize=True);return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode(),len(b.getvalue())
def frames(a):
    H,W=a.shape[:2];cw=W/8;al=a[...,3]>0;col=al.sum(0).astype(float);col=np.convolve(col,np.ones(5)/5,'same')
    cuts=[0]
    for i in range(1,8):
        c=int(i*cw);lo,hi=c-45,c+45;cuts.append(lo+int(np.argmin(col[lo:hi])))
    cuts.append(W);out=[]
    for f in range(8):
        fr=a.copy();m=np.zeros(al.shape,bool);m[:,cuts[f]:cuts[f+1]]=True;fr[...,3]=np.where(m&al,255,0);out.append(fr)
    return out
def anchor_bottom(fr):
    ys,xs=np.nonzero(fr[...,3]>0);top,bot=ys.min(),ys.max()+1
    lab,n=ndi.label(ndi.binary_dilation(fr[...,3]>0,iterations=3));sizes=ndi.sum(fr[...,3]>0,lab,range(1,n+1));j=int(np.argmax(sizes))+1
    mm=(lab==j)&(fr[...,3]>0);ys,xs=np.nonzero(mm);t,b=ys.min(),ys.max()+1
    sel=(ys>=t+0.12*(b-t))&(ys<t+0.35*(b-t));ax=xs[sel].mean() if sel.any() else xs.mean()
    return ax,t,b
assets={}
tot=0
for cls,tiers in SH.items():
    ref,rw=REF[cls];ri=np.array(Image.open(R+'hero_src/%s.png'%ref));rs=ri[:,:rw,3]>0;ys,xs=np.nonzero(rs);ex_h=ys.max()+1-ys.min();ex_base=ys.max()+1;ex_top=ys.min()
    f_scale=None
    for t,k in tiers.items():
        a=key(L(k));fr=frames(a);info=[anchor_bottom(x) for x in fr]
        walk=info[:4]
        axs=[ (i+0.5)*a.shape[1]/8 for i in range(8)]
        off=np.median([walk[i][0]-axs[i] for i in range(4)]);bot=float(np.median([w[2] for w in walk]));top0=walk[0][1]
        if f_scale is None:f_scale=(ex_base-ex_top)/(bot-top0)   # tier1 defines class scale
        # extents
        allbb=[]
        for i,x in enumerate(fr):
            ys,xs=np.nonzero(x[...,3]>0);allbb.append((xs.min(),xs.max()+1,ys.min()))
        ax_i=[axs[i]+off for i in range(8)]
        mL=max(ax_i[i]-allbb[i][0] for i in range(8));mR=max(allbb[i][1]-ax_i[i] for i in range(8))
        m=min(max(mL,mR),130/f_scale)
        W=int(round(2*m*f_scale));H=128
        sheet=np.zeros((H,W*8,4),'uint8')
        for i,x in enumerate(fr):
            # crop region in source: x from ax-m..ax+m ; y: bottom=bot -> ex_base
            sx0=int(round(ax_i[i]-m));sx1=int(round(ax_i[i]+m));sy1=int(round(bot));sy0=int(round(bot-ex_base/f_scale))
            pad=np.zeros((sy1-sy0,sx1-sx0,4),'uint8')
            xs0=max(sx0,0);xs1=min(sx1,x.shape[1]);ys0=max(sy0,0)
            pad[ys0-sy0:,xs0-sx0:xs1-sx0]=x[ys0:sy1,xs0:xs1]
            d=down(pad,W,H);sheet[:,i*W:(i+1)*W]=d
        u,n=enc(quant(sheet,96));tot+=n;name='hero_%s%d'%(CL[cls],t);print(name,W,H,n//1024,'KB',flush=True)
        assets[name]={'u':u,'w':W,'h':H,'n':8,'hr':4}
        Image.fromarray(sheet).save('/tmp/claude-0/s/542397799319/scratchpad/mb/%s.png'%name)
# T-poses
for cls,k in TP.items():
    im=L(k);a=key(im,60);W=a.shape[1];cw=W/4
    for t in range(4):
        sub=a[:,int(t*cw):int((t+1)*cw)];ys,xs=np.nonzero(sub[...,3]>0);box=sub[ys.min():ys.max()+1,xs.min():xs.max()+1]
        h=box.shape[0];Hh=280;Ww=round(box.shape[1]*Hh/h);d=down(box,Ww,Hh)
        u,n=enc(quant(d,80));tot+=n;assets['tp_%s_%d'%(cls,t)]={'u':u,'w':Ww,'h':Hh,'n':1};print('tp',cls,t,Ww,Hh,n//1024,'KB')
open(OUT,'w').write('window.ASSETS=Object.assign(window.ASSETS||{},'+json.dumps(assets,separators=(',',':'))+');')
print('total KB',tot//1024,os.path.getsize(OUT))
