import sys; sys.path.insert(0,'.')
from digitize2 import *
Tall=[160,165,170,175,180,200,220,240,260,280,300]
Tsp=[160,165,170,175,180,220,260,300]
res={}
# Fig 2d
im=load('f2d.png'); cal=Cal(184.5,640.5,37,341,22,8)
r,g,b=im[...,0],im[...,1],im[...,2]
m_red=(r>170)&(g<70)&(b<70)
m_gray=mk(im,(64,64,64),22)
m_org=(r>235)&(g>140)&(g<190)&(b<70)
res['pl_app']=extract(im,cal,m_red,Tall,6.5,19)
res['pl_entire']=extract(im,cal,m_gray,Tall,6.5,19)
res['pl_edge']=extract(im,cal,m_org,Tall,6.5,19)
# Fig 4
im=load('f4.png'); r,g,b=im[...,0],im[...,1],im[...,2]
calb=Cal(1269.5,1740,131.5,416,20,8)
m_green=(r<110)&(g>180)&(b<70)
m_gray=mk(im,(64,64,64),22)
res['tf_pl_entire_4b']=extract(im,calb,m_gray,Tall,7,16)
res['sc_abs']=extract(im,calb,m_green,Tsp,10,20)
res['sc_pl']=extract(im,calb,m_green,Tsp,6.5,15)
cala=Cal(515,985,133,417.5,20,8)
m_pink=mk(im,(252,162,162),28)
res['calc_pink_4a']=extract(im,cala,m_pink,Tall,8,17)
for k,v in res.items(): print(k,{T:(round(x,2) if x else None) for T,x in v.items()})
json.dump({k:{str(T):x for T,x in v.items()} for k,v in res.items()},open('fig24_raw.json','w'))
