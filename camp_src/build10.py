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

# trees: 3 rows x 8 cols (top 690 px), rocks separate
tr=L3('65bc6dc2');top=tr.crop((0,0,1536,690))
def tree_rows(rowbox,scale,name):
    sub=tr.crop(rowbox);fr=sheet_frames(sub,8,1,scale,'feet','bottom',minbig=3000)
    save(name,[shadow_under(f,.7,14,70) for f in fr]);print(name,fr[0].size)
tree_rows((0,0,1536,228),.76,'tree1');tree_rows((0,232,1536,448),.78,'tree2');tree_rows((0,450,1536,690),.70,'pine')
env_img=tr
def obj3(name,box,scale,rw,h):
    arr=clean(env_img,box);arr,_=crop_alpha(arr);im=down(arr,scale);save(name,[shadow_under(im,rw,h,70)]);print(name,im.size)
obj3('rock1',(100,690,560,1010),.28,.9,12);obj3('rock2',(630,780,960,1000),.24,.9,10);obj3('rock3',(1070,745,1410,1000),.217,.9,10)
# enemies
sp=sheet_frames(L3('2d5eb038'),4,2,.24,'bbox','bottom',minbig=4000);save('spider',sp);print('spider',sp[0].size)
sl=sheet_frames(L3('c664134f'),4,2,.25,'bbox','bottom',minbig=3000);save('slime',sl);print('slime',sl[0].size)
# fire slime: hue shift green->orange
def hue(img,dh,sat=1.0):
    a=np.array(img).astype(float)/255;rgb=a[...,:3]
    import matplotlib.colors as mc
    hsv=mc.rgb_to_hsv(rgb);hsv[...,0]=(hsv[...,0]+dh)%1;hsv[...,1]=np.clip(hsv[...,1]*sat,0,1);hsv[...,2]=np.clip(hsv[...,2]*1.12,0,1)
    out=mc.hsv_to_rgb(hsv);return Image.fromarray(np.dstack([out*255,a[...,3]*255]).astype(np.uint8),'RGBA')
save('fslime',[hue(f,(14-92)/360.,1.25) for f in sl])
im3=sheet_frames(L3('02333f99'),4,2,.2,'feet','bottom',minbig=6000);save('imp',im3);print('imp',im3[0].size)
sk=sheet_frames(L3('877f3f16'),4,2,.2,'feet','bottom',minbig=6000);save('skeleton',sk);print('skeleton',sk[0].size)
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
