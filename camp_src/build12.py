import sys,numpy as np,glob,json,io,base64
sys.path.insert(0,'/home/claude/lochy-i-potwory/camp_src')
from key import bgmask
from PIL import Image
from scipy import ndimage as ndi
P='/home/claude/lochy-i-potwory/assets.js'
s=open(P).read();J=json.loads(s[len('window.ASSETS='):].rstrip().rstrip(';'))
def L(k):return Image.open(glob.glob('/mnt/user-data/attachments/*/'+k+'*')[0]).convert('RGB')
SH={'r':L('2e40fd0f'),'i':L('7d5e5ac3'),'f':L('e13d99ba')}
SC=.533;HR=3
def cut(sh,box):
    im=SH[sh].crop(box);bg=bgmask(im);fg=ndi.binary_fill_holes(ndi.binary_closing(~bg,iterations=2));fg=ndi.binary_erosion(fg,iterations=1)
    a=np.array(im.convert('RGBA'));r_,g_,b_=[a[...,i].astype(int) for i in range(3)];mg=(r_>g_+28)&(b_>g_+28);fg=fg&~mg;fg=ndi.binary_opening(fg,iterations=1);a[...,3]=np.where(fg,255,0)
    ys,xs=np.nonzero(fg)
    if len(ys)==0:return None
    return Image.fromarray(a).crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
def down(im,SC=SC):
    w,h=max(1,round(im.width*SC)),max(1,round(im.height*SC))
    a=np.array(im).astype(float);al=a[...,3:4]/255;pm=np.concatenate([a[...,:3]*al,a[...,3:4]],2)
    t=Image.fromarray(pm.astype('uint8'),'RGBA')  # premult approx
    # premultiplied BOX downscale via float channels
    ch=[Image.fromarray(pm[...,i].astype('float32'),'F').resize((w,h),Image.BOX) for i in range(4)]
    o=np.stack([np.array(c) for c in ch],2);A=o[...,3:4];rgb=np.where(A>1,o[...,:3]/np.maximum(A/255,1e-3),0)
    A=np.where(A>110,255,np.where(A>40,A*1.6,0)).clip(0,255)
    return Image.fromarray(np.concatenate([rgb.clip(0,255),A],2).astype('uint8'),'RGBA')
def put(name,frames,shadow=True):
    fr=[down(f,.533 if name.startswith('torch_') else .75) for f in frames if f is not None];W=max(f.width for f in fr);H=max(f.height for f in fr)
    sh=Image.new('RGBA',(W*len(fr),H))
    for i,f in enumerate(fr):sh.alpha_composite(f,(i*W+(W-f.width)//2,H-f.height))
    b=io.BytesIO();sh.save(b,'PNG',optimize=True)
    J[name]={'u':'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode(),'w':W,'h':H,'n':len(fr),'hr':HR}
    return sh
def slots(sh,x0,w,n,y0,y1,gap=0):return [cut(sh,(x0+i*(w+gap),y0,x0+i*(w+gap)+w,y1)) for i in range(n)]
def one(sh,x0,x1,y0,y1):return [cut(sh,(x0,y0,x1,y1))]
def xb(b):return (b[0],b[2],b[1],b[3])
D={}
# ruins
D['torch_ruins']=[cut('r',xb(b)) for b in [(550,607,395,521),(644,702,395,521),(736,798,401,521),(837,894,413,521)]]
D['pr_fern']=one('r',958,1110,563,670);D['pr_monstera']=one('r',1112,1247,549,670);D['pr_grass']=one('r',1249,1355,583,668)
D['pr_col1']=one('r',1632,1759,537,672);D['pr_col2']=one('r',1355,1517,542,671);D['pr_fallen']=one('r',1506,1652,573,662)
D['an_statue_ruins']=[cut('r',xb(b)) for b in [(649,766,688,866),(778,894,688,866),(906,1023,688,866),(1036,1153,688,866)]]
# ice
D['torch_ice']=slots('i',476,48,5,574,692)
D['pr_coffin1']=one('i',1254,1345,556,711);D['pr_coffin2']=one('i',1347,1440,556,711)
D['pr_statue_ice']=one('i',1573,1683,540,714);D['pr_col_ice1']=one('i',1834,1982,557,713);D['pr_col_ice2']=one('i',2001,2153,548,710)
D['an_crystal_ice']=slots('i',1524,91,7,222,336)
D['an_brazier_ice']=slots('i',22,61,7,556,706)
# fire
D['torch_fire']=one('f',998,1065,532,705)
D['pr_spikes1']=one('f',21,192,532,705);D['pr_spikes2']=one('f',201,354,532,705)
D['pr_fcrys1']=one('f',366,518,575,705);D['pr_fcrys2']=one('f',533,686,537,705);D['pr_skull']=one('f',702,852,552,705)
D['an_brazier_fire']=one('f',873,979,532,705);D['pr_pillar']=one('f',1773,1898,533,705);D['pr_bones']=one('f',1915,2151,564,701)
sheets=[]
for k,v in D.items():sheets.append((k,put(k,v)))
open(P,'w').write('window.ASSETS='+json.dumps(J,separators=(',',':'))+';')
# contact sheet
H=max(s.height for _,s in sheets);W=sum(s.width+8 for _,s in sheets)
cs=Image.new('RGBA',(min(W,1800),H*4+40),(60,60,70,255));x=y=0
for k,s in sheets:
    if x+s.width>1800:x=0;y+=H+10
    cs.alpha_composite(s,(x,y));x+=s.width+8
cs.save('/tmp/claude-0/s/542397799319/scratchpad/cp/props.png');print({k:(J[k]['w'],J[k]['h'],J[k]['n']) for k,_ in sheets})
