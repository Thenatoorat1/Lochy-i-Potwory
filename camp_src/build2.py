exec(open('build.py').read().split("env=load('env')")[0])
A2='/mnt/user-data/attachments/0a9887b6-fe83-529b-969d-100d7b3f443b/'
def L(f):return Image.open(A2+f+'-image.jpg').convert('RGB')
def clean2(im,box,holes=False):
    arr=clean(im,box)
    if holes:  # keep interior pink-keyed pixels (e.g. magenta-ish swirl) if enclosed: recompute with border-connected bg only
        a=np.array(im.crop(box)).astype(float);bg=bgmask(im.crop(box))
        lab,n=ndi.label(bg);edge=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))-{0}
        bgb=np.isin(lab,list(edge));fg=ndi.binary_erosion(~bgb,iterations=1)
        arr=np.dstack([a,fg*255]).astype(np.uint8)
    return arr
def frames(im,boxes,scale,align='bottom',holes=False,stick=False):
    fr=[]
    for b in boxes:
        arr=clean2(im,b,holes);ys,xs=np.nonzero(arr[...,3]>0)
        y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max()
        if stick:
            lo=ys>=y1-(y1-y0)*.2;ax=int(np.median(xs[lo]))
        else:ax=(x0+x1)//2
        sub=arr[y0:y1+1,x0:x1+1];fr.append((down(sub,scale),round((ax-x0)*scale),sub.shape))
    L_=max(f[1] for f in fr);R_=max(f[0].width-f[1] for f in fr);Hm=max(f[0].height for f in fr)
    out=[]
    for f,ax,_ in fr:
        c=Image.new('RGBA',(L_+R_,Hm),(0,0,0,0))
        y=Hm-f.height if align=='bottom' else (Hm-f.height)//2
        c.paste(f,(L_-ax,y),f);out.append(c)
    return out
def one(im,box,scale,holes=False):
    arr=clean2(im,box,holes);arr,_=crop_alpha(arr);return down(arr,scale)
# --- dungeon floors / walls
dn=L('57b196b3')
for i,b in enumerate([(24,24,428,244),(472,24,874,244),(912,24,1320,245)]):
    save(f'floor{i}',[dn.crop(b).resize((192,128),Image.BOX).convert('RGBA')])
wb=[(18,312,258,540),(282,312,527,540),(551,312,794,540),(817,312,1062,540),(1086,312,1325,540)]
for i,b in enumerate(wb):
    t=dn.crop(b).resize((192,182),Image.BOX).convert('RGBA').crop((0,0,192,100));save(f'wall{i}',[t])
# torches
th=L('0ff3f093')
tb=[(40,100,235,715),(310,100,500,715),(578,100,770,715),(846,100,1040,715),(1115,100,1305,715)]
tf=frames(th,sorted(tb),0.112,'bottom',stick=True);save('torch',tf);print('torch',tf[0].size)
# props
pr=L('9d8e49d4')
save('barrel',[one(pr,(30,185,305,570),.187)]);save('crate',[one(pr,(330,185,680,570),.187)])
save('skull',[shadow_under(one(pr,(745,285,935,490),.143),.8,4,60)])
save('bones',[one(pr,(1005,290,1330,495),.19)])
# bat / spider
bt=L('22d049bd');bx=[14,184,351,518,671,841,1009,1176];bw=[(x-6,320,x+166,440) for x in bx]
bf=frames(bt,bw,.41,'center');save('bat',bf);print('bat',bf[0].size)
sp=L('ccb4d3cc');sx=[23,185,346,509,693,857,1021,1180];sw=[(x-6,300,x+160,445) for x in sx]
sf=frames(sp,sw,.55,'bottom');save('spider',sf);print('spider',sf[0].size)
# stairs
stl=L('9346add1');save('stairs',[one(stl,(70,112,520,645),.141)])
# spikes + chests
ch=L('b211b080')
save('spikesup',[one(ch,(30,80,405,325),.167)]);save('spikesdn',[one(ch,(760,120,1100,345),.17)])
save('chest',[shadow_under(one(ch,(55,498,376,782),.22),.9,8,50)]);save('chesto',[shadow_under(one(ch,(770,452,1105,792),.22),.9,8,50)])
# gate (animated portal)
g4=L('4136819c');gb=[(8,85,505,470),(520,85,1017,470),(1032,85,1530,470),(1544,85,2041,470)]
gf=frames(g4,gb,.49,'bottom',holes=True);save('gate_new',gf);print('gate',gf[0].size)
# web (radial, alpha from g channel)
wi=np.array(L('ce457552').crop((0,90,780,675))).astype(float)
a=np.clip(wi[...,1]/190,0,1)
rgb=np.dstack([np.full(a.shape,214.),np.full(a.shape,212.),np.full(a.shape,226.)])
al=(a*255).astype(np.uint8)
wimg=Image.fromarray(np.dstack([rgb,al]).astype(np.uint8),'RGBA').resize((156,117*1),Image.BOX) if False else None
ys,xs=np.nonzero(al>40);wc=np.dstack([rgb,al]).astype(np.uint8)[ys.min():ys.max()+1,xs.min():xs.max()+1]
wp=Image.fromarray(wc,'RGBA');S=240/max(wp.size);wp=wp.resize((round(wp.width*S),round(wp.height*S)),Image.BOX);save('web',[wp]);print('web',wp.size)
# write
P='/home/claude/lochy-i-potwory/assets.js'
s=open(P).read();J=json.loads(s[len('window.ASSETS='):].rstrip().rstrip(';'))
for k,fr in OUT.items():
    w,h=fr[0].size;sh=Image.new('RGBA',(w*len(fr),h),(0,0,0,0))
    for i,f in enumerate(fr):sh.paste(f,(i*w,0))
    b=io.BytesIO();sh.save(b,'PNG',optimize=True)
    J[k]={'u':'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode(),'w':w,'h':h,'n':len(fr),'hr':2}
    sh.save(f'out2_{k}.png')
open(P,'w').write('window.ASSETS='+json.dumps(J,separators=(',',':'))+';')
print('ok',len(OUT))
