import numpy as np,base64,io,sys
from PIL import Image
SRC='/mnt/user-data/attachments/0a9887b6-fe83-529b-969d-100d7b3f443b/57969ebe-image.jpg'
im=Image.open(SRC).convert('RGB');W,H=im.size
a=np.array(im).astype(float)
bg=np.array([255,0,255.])
# find grid band rows
y0,y1=196,445;cw=W/6
names=['ico_atk','ico_skill','ico_hp','ico_mp','ico_meteor','ico_home']
OUT=48;res={};prev=Image.new('RGBA',(OUT*6*3,OUT*3),(20,24,33,255))
for i,n in enumerate(names):
    x0=int(i*cw)+6;x1=int((i+1)*cw)-6
    c=a[y0+6:y1-6,x0:x1]
    d=np.sqrt(((c-bg)**2).sum(2))
    al=np.clip((d-45)/110,0,1)
    # decontaminate
    al3=np.maximum(al,1e-3)[...,None]
    col=np.clip((c-(1-al3)*bg)/al3,0,255)
    rgba=np.dstack([col,al*255]).astype(np.uint8)
    t=Image.fromarray(rgba,'RGBA')
    bb=t.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox()
    t=t.crop(bb);s=max(t.size);sq=Image.new('RGBA',(s,s),(0,0,0,0));sq.paste(t,((s-t.width)//2,(s-t.height)//2))
    # premultiplied downscale
    p=np.array(sq).astype(float);p[...,:3]*=p[...,3:]/255
    pim=[Image.fromarray(p[...,k].astype(np.float32),'F') for k in range(4)]
    ch=[np.array(q.resize((OUT-2,OUT-2),Image.BOX)) for q in pim]
    al2=ch[3];rgb=np.stack(ch[:3],-1)/np.maximum(al2,1)[...,None]*255
    o=np.dstack([np.clip(rgb,0,255),al2]).astype(np.uint8)
    fin=Image.new('RGBA',(OUT,OUT),(0,0,0,0));fin.paste(Image.fromarray(o,'RGBA'),(1,1))
    # quantize colours (keep alpha)
    q=fin.convert('RGB').quantize(48,method=Image.FASTOCTREE).convert('RGB');fa=fin.getchannel('A');fin=Image.merge('RGBA',(*q.split(),fa))
    b=io.BytesIO();fin.save(b,'PNG',optimize=True)
    res[n]=(base64.b64encode(b.getvalue()).decode(),OUT)
    prev.alpha_composite(fin.resize((OUT*3,OUT*3),Image.NEAREST),(i*OUT*3,0));print(n,len(b.getvalue()))
prev.save('/tmp/claude-0/s/542397799319/scratchpad/ht/icons.png')
js='window.ASSETS=Object.assign(window.ASSETS||{},{'+','.join(f'"{n}":{{u:"data:image/png;base64,{v[0]}",w:{v[1]},h:{v[1]},n:1,hr:1}}' for n,v in res.items())+'});\n'
src=open('assets2.js').read()
import re
src=re.sub(r'window\.ASSETS=Object\.assign\(window\.ASSETS\|\|\{\},\{',lambda m:m.group(0)+','.join(f'"{n}":{{u:"data:image/png;base64,{v[0]}",w:{v[1]},h:{v[1]},n:1,hr:1}}' for n,v in res.items())+',',src,1) if '"ico_atk"' not in src else src
open('assets2.js','w').write(src)
