import sys; sys.path.insert(0,'.')
from digitize2 import *
from scipy import ndimage as ndi
im=load('f4.png'); r,g,b=im[...,0],im[...,1],im[...,2]
calb=Cal(1269.5,1740,131.5,416,20,8)
m=(r<110)&(g>180)&(b<70)
m[:,:1225]=False; m[:, 1785:]=False; m[:90]=False; m[460:]=False
m[90:240,1230:1300]=False  # legend markers
m[150:215,1230:1300]=False
# legend region (top-left) removal
m[85:215,1225:1600]=m[85:215,1225:1600]&False if False else m[85:215,1225:1600]
lab,n=ndi.label(ndi.binary_erosion(m,iterations=4))
filled=[]
for i in range(1,n+1):
    ys,xs=np.where(lab==i)
    filled.append((xs.mean(),ys.mean()))
filled=sorted(filled)
print('filled blobs (T,val):',[(round(160+(x-1269.5)*140/470.5,1),round(calb.val(y),2)) for x,y in filled])
# open: remove filled neighbourhoods
mo=m.copy()
for x,y in filled:
    yy,xx=np.ogrid[:mo.shape[0],:mo.shape[1]]
    mo[(xx-x)**2+(yy-y)**2<15**2]=False
Tsp=[160,165,170,175,180,220,260,300]
for T in Tsp:
    xp=int(round(calb.px(T)))
    sub=mo[90:460,xp-2:xp+3]
    ys=np.where(sub.any(axis=1))[0]
    print(T,'open', round(calb.val(ys.mean()+90),2) if len(ys)>3 else None, len(ys))
