import numpy as np, json
from PIL import Image
from scipy import ndimage as ndi
exec(open('digitize1.py').read().split("res={}")[0])
def colcent(m,p,Ts,er=3):
    top=panels[p]+4; bot=top+380
    mm=np.zeros_like(m); mm[top:bot,165:735]=m[top:bot,165:735]
    e=ndi.binary_erosion(mm,iterations=er)
    out={}
    for T in Ts:
        xp=int(round(209+(T-160)*(687-209)/140))
        ys=[];
        for dx in (-1,0,1):
            yy=np.where(e[:,xp+dx])[0]
            if len(yy): ys.append(yy.mean())
        out[T]=ty(np.mean(ys),y90(p)) if ys else None
    return out
Ts=[160,165,170,175,180]
final={}
for key,(p,c) in {'abs_rule':('b','gray'),'abs_app':('f','red'),'calc1':('d','ltblue'),'calc2':('d','blue'),'calc3':('d','green')}.items():
    final[key]=colcent(masks[c],p,Ts,er=3 if c!='ltblue' else 2)
    print(key,{k:(round(v,2) if v else None) for k,v in final[key].items()})
