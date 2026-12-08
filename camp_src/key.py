import numpy as np
from PIL import Image
from scipy import ndimage as ndi
import colorsys
A='/mnt/user-data/attachments/0a9887b6-fe83-529b-969d-100d7b3f443b/'
F={'env':'dd5c51ee','fire':'a73e7a03','guild':'30232349','stalls':'17916b08','forge':'89bde7f2'}
def load(k):return Image.open(A+F[k]+'-image.jpg').convert('RGB')
def bgmask(im):
    a=np.array(im).astype(float)/255;r,g,b=a[...,0],a[...,1],a[...,2]
    mx=a.max(2);mn=a.min(2);d=mx-mn+1e-6
    h=np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))*60
    s=d/(mx+1e-6)
    return (h>296)&(h<345)&(s>.55)&(mx>.3)
if __name__=='__main__':
    for k in F:
        im=load(k);bg=bgmask(im);print(k,im.size,bg.mean().round(3))
        fg=~bg;fg=ndi.binary_opening(fg,iterations=1)
        lab,n=ndi.label(ndi.binary_dilation(fg,iterations=3))
        for i,sl in enumerate(ndi.find_objects(lab)):
            ys,xs=sl;area=((lab[sl]==i+1)&fg[sl]).sum()
            if area>800:print('  ',xs.start,xs.stop,ys.start,ys.stop,area)
