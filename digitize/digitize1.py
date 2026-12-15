import numpy as np, json
from PIL import Image
from scipy import ndimage as ndi
im=np.array(Image.open('f1_right.png').convert('RGB')).astype(int)
r,g,b=im[...,0],im[...,1],im[...,2]
def tx(px): return 160+(px-209.0)*(300-160)/(687.0-209.0)
def ty(py,y90): return 22-(py-y90)/22.79
# y offset of each panel (pixel of 22 meV tick): b:90, d:90+(576-68)=598?? derive from frame tops
panels={'b':68,'d':576,'f':1093}   # top frame centre rows
def y90(p): return panels[p]+22.0   # 22 tick sits 22px below top frame (b: 90-68)
masks={
 'gray':(abs(r-64)<18)&(abs(g-64)<18)&(abs(b-64)<18),
 'red':(r>170)&(g<60)&(b<60),
 'blue':(r<70)&(abs(g-115)<30)&(b>170),
 'green':(r<110)&(g>180)&(b<70),
 'ltblue':(abs(r-166)<30)&(abs(g-200)<25)&(b>220),
}
out={}
def comps(m,p,er=4):
    top=panels[p]+4; bot=top+380
    mm=np.zeros_like(m); mm[top:bot,165:735]=m[top:bot,165:735]
    e=ndi.binary_erosion(mm,iterations=er)
    lab,n=ndi.label(e)
    pts=[]
    for i in range(1,n+1):
        ys,xs=np.where(lab==i)
        # recompute centroid on dilated original blob
        cy,cx=ys.mean(),xs.mean()
        pts.append((tx(cx),ty(cy,y90(p)),len(ys)))
    return sorted(pts)
res={}
for p,cols in {'b':['gray'],'d':['gray','ltblue','blue','green'],'f':['gray','red']}.items():
    for c in cols:
        pts=comps(masks[c],p,er=3 if c!='ltblue' else 2)
        res[f'{p}_{c}']=pts
        print(p,c,[(round(a,1),round(bq,2),n) for a,bq,n in pts])
json.dump({k:[(a,b_) for a,b_,n in v] for k,v in res.items()},open('fig1_raw.json','w'))
