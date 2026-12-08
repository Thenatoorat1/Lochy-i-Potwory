import numpy as np,json,io,base64
from PIL import Image
P='/home/claude/lochy-i-potwory/assets.js'
s=open(P).read();J=json.loads(s[len('window.ASSETS='):].rstrip().rstrip(';'))
def raw(u):return base64.b64decode(u.split(',',1)[1])
tot0=tot1=0
for k,v in J.items():
    b=raw(v['u']);
    if len(b)<110*1024:continue
    im=Image.open(io.BytesIO(b)).convert('RGBA');a=np.array(im)
    col=64 if k.startswith('sp_') or k=='spq' else 96
    # skip already tiny palettes
    q=im.quantize(colors=col,method=Image.Quantize.FASTOCTREE,dither=Image.Dither.NONE).convert('RGBA');qa=np.array(q);qa[...,3]=a[...,3]
    o=io.BytesIO();Image.fromarray(qa).save(o,'PNG',optimize=True);nb=o.getvalue()
    tot0+=len(b)
    if len(nb)<len(b)*0.93:
        v['u']='data:image/png;base64,'+base64.b64encode(nb).decode();tot1+=len(nb);print(k,len(b)//1024,'->',len(nb)//1024)
    else:tot1+=len(b)
open(P,'w').write('window.ASSETS='+json.dumps(J,separators=(',',':'))+';')
print(tot0//1024,tot1//1024)
