exec(open('build.py').read().split("env=load('env')")[0])
import colorsys
A3='/mnt/user-data/attachments/0a9887b6-fe83-529b-969d-100d7b3f443b/'
def L3(f):return Image.open(A3+f+'-image.png').convert('RGB')
def sheet_frames(im,cols,rows,scale,anchor='bbox',align='bottom',minbig=1500,shadow=None):
    W,H=im.size;a=np.array(im).astype(float);bg=bgmask(im)
    fg=ndi.binary_opening(~bg,iterations=1);fg=ndi.binary_erosion(fg,iterations=1)
    lab,n=ndi.label(fg);sz=ndi.sum(fg,lab,range(1,n+1))
    fg=np.isin(lab,[i+1 for i,s in enumerate(sz) if s>25])
    fg=ndi.binary_fill_holes(ndi.binary_closing(fg,iterations=2));lab,n=ndi.label(fg);sz=ndi.sum(fg,lab,range(1,n+1))
    big=np.isin(lab,[i+1 for i,s in enumerate(sz) if s>minbig]);lb,nb=ndi.label(big)
    cms=ndi.center_of_mass(big,lb,range(1,nb+1));cw,ch=W/cols,H/rows
    ob=np.zeros(lb.shape,int)-1
    order=sorted(range(len(cms)),key=lambda j:(round(cms[j][0]/(H/rows)-.5),cms[j][1]))
    for rk,j in enumerate(order):ob[lb==j+1]=rk
    _,(iy,ix)=ndi.distance_transform_edt(ob<0,return_indices=True);own=ob[iy,ix]
    clean_=ndi.binary_erosion(fg,iterations=3);r,g,b=a[...,0],a[...,1],a[...,2]
    pink=(np.minimum(r,b)-g>6)&(~clean_)&fg
    _,(jy,jx)=ndi.distance_transform_edt(~clean_,return_indices=True)
    for c in range(3):a[...,c]=np.where(pink,a[jy,jx,c],a[...,c])
    rgba=np.dstack([a,fg*255]).astype(np.uint8);fr=[]
    for i in range(cols*rows):
        m=fg&(own==i);ys,xs=np.nonzero(m)
        y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max()
        sub=rgba[y0:y1+1,x0:x1+1].copy();sub[...,3]=np.where(m[y0:y1+1,x0:x1+1],255,0)
        if anchor=='feet':
            lo=ys>=y1-(y1-y0)*.12;ax=int(np.median(xs[lo]))-x0
        else:ax=(x1-x0)//2
        fr.append((down(sub,scale),round(ax*scale)))
    Lw=max(f[1] for f in fr);Rw=max(f[0].width-f[1] for f in fr);Hm=max(f[0].height for f in fr)
    out=[]
    for f,ax in fr:
        c=Image.new('RGBA',(Lw+Rw,Hm),(0,0,0,0));y=Hm-f.height if align=='bottom' else (Hm-f.height)//2
        c.paste(f,(Lw-ax,y),f);out.append(c)
    return out

fz=L3('9266f85d')
idl=sheet_frames(fz.crop((375,0,1536,200)),8,1,.6,'feet','bottom',minbig=5000)
save('npc_fairy',[shadow_under(f,.5,16,70) for f in idl]);print(idl[0].size)
fl=sheet_frames(fz.crop((270,555,1536,752)),8,1,.6,'feet','bottom',minbig=5000)
save('fairy_fly',fl);print(fl[0].size)

A5='/mnt/user-data/attachments/0a9887b6-fe83-529b-969d-100d7b3f443b/'
npc=Image.open(A5+'1dcbc4c6-image.png').convert('RGB')
for nm,(y0,y1) in {'smith':(60,300),'shop':(370,620),'guild':(690,950)}.items():
    fr=sheet_frames(npc.crop((0,y0,1536,y1)),11,1,.6,'feet','bottom',minbig=3500)
    print(nm,len(fr),fr[0].size)
    save('npc_'+nm,[shadow_under(f,.6,16,70) for f in fr[:4]])
    save('npcact_'+nm,[shadow_under(f,.6,16,70) for f in fr[4:]])
sg=Image.open(A5+'d4076e02-image.png').convert('RGB')
fr=sheet_frames(sg.crop((140,740,1536,1024-35)),8,1,.75,'feet','bottom',minbig=5000)
save('sign',[shadow_under(f,.6,16,70) for f in fr]);print('sign',fr[0].size)
P='/home/claude/lochy-i-potwory/assets.js'
s=open(P).read();J=json.loads(s[len('window.ASSETS='):].rstrip().rstrip(';'))
for k,fr in OUT.items():
    w,h=fr[0].size;sh=Image.new('RGBA',(w*len(fr),h),(0,0,0,0))
    for i,f in enumerate(fr):sh.paste(f,(i*w,0))
    b=io.BytesIO();sh.save(b,'PNG',optimize=True)
    J[k]={'u':'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode(),'w':w,'h':h,'n':len(fr),'hr':(4 if k.startswith(('npc','fairy')) else 3 if k=='sign' else 2)}
    sh.save(f'out3_{k}.png')
open(P,'w').write('window.ASSETS='+json.dumps(J,separators=(',',':'))+';')
print('ok')
