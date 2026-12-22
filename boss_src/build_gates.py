# 0.64.0: tnie arkusz bram (boss_src/gates.webp: góra zamknięte, dół otwarte) i zapisuje assets8.js.
# Kolejność kolumn = motywy lochów. Obie klatki bramy mają wspólną szerokość i linię podłogi.
import os,io,json,base64,sys,numpy as np
from PIL import Image
from scipy import ndimage as ndi
D=os.path.dirname(os.path.abspath(__file__))
def key(im):
    a=np.array(im.convert('RGB')).astype(int);r,g,b=a[...,0],a[...,1],a[...,2]
    bg=(r>150)&(b>150)&(np.minimum(r,b)-g>90)            # tylko czysta magenta: karminowy pająk i fioletowe runy zostają
    e=ndi.binary_dilation(bg,iterations=2)&~bg&(np.minimum(r,b)-g>30)
    m=np.minimum(r,b)-g;a[...,0]=np.where(e,r-m,r);a[...,2]=np.where(e,b-m,b)
    return np.dstack([a,np.where(bg,0,255)]).clip(0,255).astype(np.uint8)
TH=['spider','sewer','crypt','ruins','fire','ice'];W=156
if __name__=='__main__':
    q=key(Image.open(D+'/gates.webp'));L,n=ndi.label(q[...,3]>0,np.ones((3,3)))
    big=sorted(range(n),key=lambda i:-(L==i+1).sum())[:12];bb=ndi.find_objects(L)
    big.sort(key=lambda i:(bb[i][0].start>q.shape[0]/2,bb[i][1].start))
    out={};prev=[]
    for c,th in enumerate(TH):
        a,b=bb[big[c]],bb[big[c+6]];w=max(a[1].stop-a[1].start,b[1].stop-b[1].start)
        for f,(i,s) in enumerate(((big[c],a),(big[c+6],b))):
            g=q[s].copy();g[L[s]!=i+1]=0;im=Image.fromarray(g);cv=Image.new('RGBA',(w,im.height));cv.paste(im,((w-im.width)//2,0))
            cv=cv.resize((W,round(im.height*W/w)),Image.LANCZOS);x=np.array(cv);x[...,3]=np.where(x[...,3]>127,255,0);x[x[...,3]==0]=0
            p=Image.fromarray(x).quantize(128,method=Image.FASTOCTREE,dither=0);o=io.BytesIO();p.save(o,'PNG',optimize=True)
            out[f'gate_{th}{f}']={"u":"data:image/png;base64,"+base64.b64encode(o.getvalue()).decode(),"w":W,"h":cv.height,"n":1}
            prev.append(Image.fromarray(x));print(th,f,cv.size,len(o.getvalue()))
    open(D+'/../assets8.js','w').write('window.ASSETS=Object.assign(window.ASSETS||{},'+json.dumps(out,separators=(',',':'))+');\n')
    print(os.path.getsize(D+'/../assets8.js'))
    if len(sys.argv)>1:
        P=Image.new('RGB',(W*6,max(p.height for p in prev)*2),(60,90,150))
        for k,p in enumerate(prev):P.paste(p,(k//2*W,(k%2)*P.height//2),p)
        P.save(sys.argv[1])
