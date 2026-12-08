import numpy as np,glob,json,io,base64,sys
from PIL import Image
from scipy import ndimage as ndi
P='/home/claude/lochy-i-potwory/assets.js'
OUT='/tmp/claude-0/s/542397799319/scratchpad/mb/'
def L(k):return Image.open(glob.glob('/mnt/user-data/attachments/*/'+k+'*')[0]).convert('RGB')
IM={}
def img(k):
    if k not in IM:IM[k]=L(k)
    return IM[k]
# char -> imgkey, bands, sheets{name:(band,xL,xR,N)}
CH={
 'mbA':('1daf2a29',[(52,172),(228,343),(398,520),(580,705)],{'walk':(0,1185,2155,8),'run':(1,286,1173,8),'atk':(1,1185,2155,8),'cast':(2,286,1160,8),'pow':(2,1185,2155,8),'hit':(3,16,1016,8),'die':(3,1017,2155,9)}),
 'mbB':('a0fb5e6a',[(52,172),(229,349),(407,527),(582,703)],{'walk':(0,1131,2142,8),'run':(1,291,1100,7),'atk':(1,1125,2154,8),'jump':(2,291,1114,8),'hit':(2,1137,2143,8),'pow':(3,33,1084,8),'die':(3,1108,2148,8)}),
 'mbC':('6c489fe9',[(52,175),(235,352),(412,533),(586,710)],{'walk':(0,1163,2162,8),'atk':(1,1163,2162,8),'cast':(2,274,1134,8),'hit':(2,1163,2162,8),'die':(3,40,1126,8),'resp':(3,1163,2162,8)}),
 'mbD':('6af63689',[(52,172),(224,343),(396,520),(574,704)],{'walk':(0,1178,2156,8),'run':(1,297,1159,7),'atk':(1,1178,2156,8),'cast':(2,297,1159,8),'pow':(2,1178,2156,8),'hit':(3,54,1031,8),'die':(3,1061,2150,8)}),
}
SM=0.56;MAXM=85
def key(sub):
    a0=np.array(sub).astype(float);bc=np.array([249,21,178.])
    dist=np.sqrt(((a0-bc)**2).sum(2));bg=dist<48
    ring=ndi.binary_dilation(bg,iterations=2)&~bg&(dist<95)
    fg=~(bg|ring);fg=ndi.binary_opening(fg,iterations=1)
    R,G,B=a0[...,0],a0[...,1],a0[...,2]
    fg&=~((R>70)&(B>0.5*R)&(G<0.4*R)&(B<1.35*R)&ndi.binary_dilation(bg,iterations=10)&(R<200))  # magenta shadow residue
    a=np.array(sub.convert('RGBA'));a[...,3]=np.where(fg,255,0);return a
def frames(ck,name):
    k,bands,sh=CH[ck];band,xL,xR,N=sh[name];y0,y1=bands[band];im=img(k)
    cw=(xR-xL)/N;out=[]
    for i in range(N):
        x0=int(xL+i*cw)+4;x1=int(xL+(i+1)*cw)-3
        a=key(im.crop((x0,y0,x1,y1)));out.append(a)
    if N!=8:
        idx=np.round(np.linspace(0,N-1,8)).astype(int);out=[out[i] for i in idx]
    return out
def anchor(a):
    al=a[...,3]>0
    lab,n=ndi.label(ndi.binary_dilation(al,iterations=3))
    if n==0:return a.shape[1]/2,0,a.shape[0],al
    sizes=ndi.sum(al,lab,range(1,n+1));j=int(np.argmax(sizes))+1;main=(lab==j)&al
    ys,xs=np.nonzero(main);top,bot=ys.min(),ys.max()+1
    sel=ys<top+0.35*(bot-top);ax=xs[sel].mean()
    return ax,bot,main
def down(im,W,H):
    a=np.array(im).astype(float);al=a[...,3:4]/255;pm=np.concatenate([a[...,:3]*al,a[...,3:4]],2)
    ch=[np.array(Image.fromarray(pm[...,i].astype('float32'),'F').resize((W,H),Image.BOX)) for i in range(4)]
    o=np.stack(ch,2);A=o[...,3:4];rgb=np.where(A>1,o[...,:3]/np.maximum(A/255,1e-3),0)
    A=np.where(A>110,255,np.where(A>40,A*1.6,0)).clip(0,255)
    return Image.fromarray(np.concatenate([rgb.clip(0,255),A],2).astype('uint8'),'RGBA')
def build(J,ck,name,asset,col=64):
    fr=frames(ck,name);an=[anchor(a) for a in fr]
    # baseline from largest-comp bottoms
    bots=[b for _,b,_ in an]
    base=int(max(bots) if name in('jump','die','resp') else np.percentile(bots,75))
    H0=fr[0].shape[0]
    allbb=[]
    for a in fr:
        ys,xs=np.nonzero(a[...,3]>0)
        allbb.append((xs.min(),ys.min(),xs.max()+1,ys.max()+1) if len(ys) else (0,0,1,1))
    top=max(0,min(b[1] for b in allbb))
    m=min(MAXM,max(max(abs(b[0]-an_[0]),abs(b[2]-an_[0])) for b,an_ in zip(allbb,an)))
    m=int(m)+1
    W=round(2*m*SM);Hh=round((base+3-top)*SM);items=[]
    sh=Image.new('RGBA',(W*8,Hh))
    for i,(a,(ax,_,_)) in enumerate(zip(fr,an)):
        pad=np.zeros((a.shape[0]+8,a.shape[1]+2*m+4,4),'uint8')
        ox=int(round(m+2-ax));sx0=max(0,-ox);dx0=max(0,ox);w=min(a.shape[1]-sx0,pad.shape[1]-dx0)
        if w>0:pad[:a.shape[0],dx0:dx0+w]=a[:,sx0:sx0+w]
        c=Image.fromarray(pad).crop((2,top,2+2*m,base+3))
        if m>=MAXM:
            ca=np.array(c).astype(float);wv=ca.shape[1];ramp=np.clip(np.minimum(np.arange(wv),wv-1-np.arange(wv))/22,0,1);ca[...,3]*=ramp[None,:];c=Image.fromarray(ca.astype('uint8'))
        sh.alpha_composite(down(c,W,Hh),(i*W,0))
    q=sh.quantize(colors=col,method=Image.Quantize.FASTOCTREE,dither=Image.Dither.NONE).convert('RGBA');qa=np.array(q);qa[...,3]=np.array(sh)[...,3];q=Image.fromarray(qa)
    b=io.BytesIO();q.save(b,'PNG',optimize=True)
    J[asset]={'u':'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode(),'w':W,'h':Hh,'n':8,'hr':3};print(asset,W,Hh,len(b.getvalue())//1024,'KB',flush=True);return sh
if __name__=='__main__':
    s=open(P).read();J=json.loads(s[len('window.ASSETS='):].rstrip().rstrip(';'))
    sel=sys.argv[1:] or list(CH)
    for ck in sel:
        sh={}
        for name in CH[ck][2]:
            asset=ck if name=='walk' else ck+'_'+name
            sh[asset]=build(J,ck,name,asset)
        H=max(s.height for s in sh.values());cs=Image.new('RGBA',(max(s.width for s in sh.values()),H*len(sh)),(60,60,70,255))
        for i,s_ in enumerate(sh.values()):cs.alpha_composite(s_,(0,i*H))
        cs.save(OUT+ck+'_all.png')
    open(P,'w').write('window.ASSETS='+json.dumps(J,separators=(',',':'))+';')
