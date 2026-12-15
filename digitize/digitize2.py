import numpy as np, json
from PIL import Image, ImageDraw
def load(n): return np.array(Image.open(n).convert('RGB')).astype(int)
class Cal:
    def __init__(s,x160,x300,yA,yB,vA,vB): s.x160,s.x300,s.yA,s.yB,s.vA,s.vB=x160,x300,yA,yB,vA,vB
    def px(s,T): return s.x160+(T-160)*(s.x300-s.x160)/140
    def val(s,py): return s.vA+(py-s.yA)*(s.vB-s.vA)/(s.yB-s.yA)
    def py(s,v): return s.yA+(v-s.vA)*(s.yB-s.yA)/(s.vB-s.vA)
def extract(im,cal,mask,Ts,vlo,vhi,hw=2,xrange=None):
    out={}
    ylo=int(cal.py(vhi)); yhi=int(cal.py(vlo))
    for T in Ts:
        xp=int(round(cal.px(T)))
        sub=mask[ylo:yhi, xp-hw:xp+hw+1]
        ys=np.where(sub.any(axis=1))[0]
        out[T]=cal.val(ys.mean()+ylo) if len(ys)>3 else None
    return out
def mk(im,rgb,tol):
    r,g,b=im[...,0],im[...,1],im[...,2]
    return (abs(r-rgb[0])<tol)&(abs(g-rgb[1])<tol)&(abs(b-rgb[2])<tol)
