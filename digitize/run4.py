import sys; sys.path.insert(0,'.')
from digitize2 import *
im=load('f4.png'); r,g,b=im[...,0],im[...,1],im[...,2]
calb=Cal(1269.5,1740,131.5,416,20,8)
m=(g>150)&(r<190)&(b<150)&(g-r>50)&(g-b>60)
m[:90]=False; m[460:]=False; m[:,:1225]=False; m[:,1785:]=False
m[85:215,1225:1330]=False   # legend
filled={160:10.74,165:10.99,170:11.32,180:11.68,220:13.49,260:15.49,300:18.0}
for T in [160,165,170,175,180,220,260,300]:
    xp=int(round(calb.px(T)))
    sub=m[90:460,xp-7:xp+8].copy()
    if T in filled:
        yf=int(calb.py(filled[T])-90)
        sub[max(0,yf-16):yf+17]=False
    ys=np.where(sub.any(axis=1))[0]
    print(T, round(calb.val(ys.mean()+90),2) if len(ys)>3 else None, len(ys))
