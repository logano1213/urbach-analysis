import os; os.makedirs('out', exist_ok=True)
import numpy as np, json, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from data import *
from fits import eq10, out as FITS, fit
BLUE,ORANGE,AQUA='#257de0','#f47230','#00b894'
INK,GREY='#191919','#666666'
plt.rcParams.update({'font.size':14,'axes.labelsize':15,'axes.edgecolor':INK,'axes.linewidth':1.2,'xtick.direction':'in','ytick.direction':'in',
 'xtick.top':True,'ytick.right':True,'legend.frameon':False,'legend.fontsize':12,'figure.dpi':100,'savefig.dpi':200,'savefig.bbox':'tight','axes.grid':True,'grid.color':'#e6e6e6','grid.linewidth':0.8,'axes.axisbelow':True})
def ax_T(ax,ymin=6,ymax=22):
    ax.set_xlim(150,310); ax.set_ylim(ymin,ymax); ax.set_xlabel('Temperature (K)'); ax.set_ylabel(r'$E_\mathrm{U}$ (meV)')
def mk(ax,T,y,label,c,m,filled=True,ms=8,**kw):
    ax.plot(T,y,ls='none',marker=m,ms=ms,mfc=c if filled else 'white',mec=c,mew=1.8,label=label,**kw)
Ta=T_all
K=list(D.keys())
# ---- Fig A: absorption methods (Fig 1 b,d,f)
fig,ax=plt.subplots(figsize=(7.2,5)); ax_T(ax)
mk(ax,Ta,D[K[0]],'Urbach rule on measured $\\alpha$ (Eq. 1)',BLUE,'s')
mk(ax,Ta,D[K[1]],'Apparent $E_\\mathrm{U,app}$ from measured $\\alpha$ (Eq. 3)',BLUE,'s',False)
mk(ax,Ta,D[K[2]],'Calc. $\\alpha$ (from PL), fit range (1): up to ~1.60 eV',AQUA,'o',ms=7)
mk(ax,Ta,D[K[3]],'Calc. $\\alpha$, fit range (2): up to ~1.575 eV',AQUA,'D',ms=6)
mk(ax,Ta,D[K[4]],'Calc. $\\alpha$, fit range (3): below focus point',AQUA,'^',False,ms=7)
ax.legend(loc='upper left',fontsize=10.5); ax.set_title('Reconstruction of Fig. 1b,d,f (digitized)',fontsize=13,color=GREY,loc='left')
fig.savefig('out/figA_abs_methods.png'); plt.close()
# ---- Fig B: PL methods
fig,ax=plt.subplots(figsize=(7.2,5)); ax_T(ax,6,18)
mk(ax,Ta,D[K[5]],'Entire PL shape (Eq. 7, 8)',ORANGE,'s',False)
mk(ax,Ta,D[K[6]],'Low-energy edge (Eq. 6)',ORANGE,'x',ms=9)
mk(ax,Ta,D[K[7]],'Apparent $E_\\mathrm{U,app}$ from PL (Eq. 9)',ORANGE,'D',False,ms=7)
ax.annotate('300 K: low-quality edge,\n"exaggerated" (authors)',xy=(300,15.88),xytext=(205,15.6),arrowprops=dict(arrowstyle='->',color=GREY),fontsize=11,color=GREY)
ax.legend(loc='upper left',fontsize=11); ax.set_title('Reconstruction of Fig. 2d (digitized)',fontsize=13,color=GREY,loc='left')
fig.savefig('out/figB_pl_methods.png'); plt.close()
# ---- Fig C: abs vs PL + linear fits and gap
fig,(ax,ax2)=plt.subplots(1,2,figsize=(11.5,4.8),gridspec_kw={'width_ratios':[1.45,1]})
ax_T(ax,6,22)
mk(ax,Ta,D[K[0]],'Abs: Urbach rule',BLUE,'s'); mk(ax,Ta,D[K[1]],'Abs: $E_\\mathrm{U,app}$',BLUE,'s',False)
mk(ax,Ta,D[K[5]],'PL: entire shape',ORANGE,'s',False); mk(ax,Ta,D[K[6]],'PL: low-energy edge',ORANGE,'x',ms=9)
for key,c in ((K[0],BLUE),(K[5],ORANGE)):
    p=np.polyfit(Ta,D[key],1); ax.plot([160,300],np.polyval(p,[160,300]),color=c,lw=1.2,alpha=.7)
ax.legend(loc='upper left',fontsize=11); ax.set_title('Thin film, same sample (Fig. 3a)',fontsize=13,color=GREY,loc='left')
gap=D[K[0]]-D[K[5]]; gap2=D[K[1]]-D[K[5]]
ax2.plot(Ta,gap,'s-',color=BLUE,mfc=BLUE,ms=7,lw=1.2,label='Urbach rule − PL entire')
ax2.plot(Ta,gap2,'s--',color=BLUE,mfc='white',ms=7,lw=1.2,label='$E_\\mathrm{U,app}$ − PL entire')
ax2.set_xlim(150,310); ax2.set_ylim(0,8); ax2.set_xlabel('Temperature (K)'); ax2.set_ylabel(r'$\Delta E_\mathrm{U}$ abs − PL (meV)'); ax2.legend(loc='upper left',fontsize=11)
ax2.set_title('Absorption − PL gap',fontsize=13,color=GREY,loc='left')
fig.tight_layout(); fig.savefig('out/figC_abs_vs_pl.png'); plt.close()
# ---- Fig D: TF vs SC with Eq10 curves
fig,ax=plt.subplots(figsize=(7.2,5)); ax_T(ax,6,22)
Tg=np.linspace(155,305,200)
for key,T,y,c,m,f in ((K[0],Ta,D[K[0]],BLUE,'s',True),(K[5],Ta,D[K[5]],ORANGE,'s',False)):
    mk(ax,T,y,'TF '+('abs (Urbach rule)' if f else 'PL (entire shape)'),c,m,f); p=FITS[key]; ax.plot(Tg,eq10(Tg,p['Es'],p['Th']),color=c,lw=1.2,alpha=.8)
for key,T,y,c,m,f in (('SC abs, Urbach rule (Fig 4b)',SC_T,SC['SC abs, Urbach rule (Fig 4b)'],BLUE,'o',True),('SC PL, entire shape (Fig 4b)',SC_T,SC['SC PL, entire shape (Fig 4b)'],ORANGE,'o',False)):
    mk(ax,T,y,'SC '+('abs (Urbach rule)' if f else 'PL (entire shape)'),c,m,f,ms=9); p=FITS[key]; ax.plot(Tg,eq10(Tg,p['Es'],p['Th']),color=c,lw=1.2,ls='--',alpha=.8)
ax.legend(loc='upper left',fontsize=11); ax.set_title('Thin film (■, solid) vs single crystal (●, dashed): Eq. 10 fits',fontsize=12,color=GREY,loc='left')
fig.savefig('out/figD_tf_sc.png'); plt.close()
# ---- Fig E: Fig 5 reconstruction
names=list(FIG5.keys())
order=['SC PL entire','TF PL entire','TF PL E_U,app','TF PL low edge','SC abs Urbach','TF abs E_U,app','TF abs Urbach']
mine={'SC PL entire':fit(SC_T,SC['SC PL, entire shape (Fig 4b)']),'TF PL entire':FITS[K[5]],'TF PL E_U,app':None,'TF PL low edge':FITS[K[6]],
      'SC abs Urbach':FITS['SC abs, Urbach rule (Fig 4b)'],'TF abs E_U,app':FITS[K[1]],'TF abs Urbach':FITS[K[0]]}
Tn=Ta.copy(); yapp=D[K[7]].copy(); m=(~np.isnan(yapp))&(Ta<300); mine['TF PL E_U,app']=fit(Ta[m],yapp[m])
mine['TF PL E_U,app']['note']='fit excludes 300 K'
y260={'SC PL entire':SC['SC PL, entire shape (Fig 4b)'][6],'TF PL entire':D[K[5]][8],'TF PL E_U,app':D[K[7]][8],'TF PL low edge':D[K[6]][8],
      'SC abs Urbach':SC['SC abs, Urbach rule (Fig 4b)'][6],'TF abs E_U,app':D[K[1]][8],'TF abs Urbach':D[K[0]][8]}
fig,(a1,a2)=plt.subplots(1,2,figsize=(11.8,4.8))
x=np.arange(len(order)); lab=['SC\nPL entire','TF\nPL entire','TF\nPL $E_{U,app}$','TF PL\nlow edge','SC\nabs rule','TF abs\n$E_{U,app}$','TF abs\nrule']
cols=[ORANGE]*4+[BLUE]*3
a1.errorbar(x-0.12,[FIG5[n][0] for n in order],fmt='o',color=INK,mfc='white',ms=9,mew=1.6,label='paper (digitized Fig. 5b)',yerr=0)
a1.scatter(x+0.12,[y260[n] for n in order],c=cols,marker='D',s=55,label='this work (from my digitized series)',zorder=3)
a1.set_ylabel(r'$E_\mathrm{U}$ at 260 K (meV)'); a1.set_xticks(x); a1.set_xticklabels(lab,fontsize=9.5); a1.set_ylim(10,18); a1.legend(loc='upper left',fontsize=10.5)
a2.scatter(x-0.12,[FIG5[n][1] for n in order],facecolors='white',edgecolors=INK,s=80,linewidths=1.6,label='paper (digitized Fig. 5c)')
a2.errorbar(x+0.12,[mine[n]['slope'] for n in order],yerr=[mine[n]['slope_err'] for n in order],fmt='none',ecolor=GREY,capsize=3,zorder=2)
a2.scatter(x+0.12,[mine[n]['slope'] for n in order],c=cols,marker='D',s=55,zorder=3,label='this work: linear fit 160–300 K')
a2.set_ylabel('Slope $dE_U/dT$ (µeV/K)'); a2.set_xticks(x); a2.set_xticklabels(lab,fontsize=9.5); a2.set_ylim(35,70); a2.legend(loc='upper left',fontsize=10.5)
fig.tight_layout(); fig.savefig('out/figE_fig5_repro.png'); plt.close()
json.dump({'mine':{k:{kk:float(vv) if not isinstance(vv,str) else vv for kk,vv in v.items()} for k,v in mine.items()},'y260':{k:float(v) for k,v in y260.items()}},open('out/fig5_compare.json','w'),indent=1)
for n in order: print(f"{n:16s} paper 260K {FIG5[n][0]:5.2f} mine {y260[n]:5.2f} | paper slope {FIG5[n][1]:5.2f} mine {mine[n]['slope']:5.2f}±{mine[n]['slope_err']:.2f}")
# ---- Fig F: degeneracy of Eq. 10
from scipy.optimize import curve_fit
fig,(a1,a2)=plt.subplots(1,2,figsize=(11.8,4.8))
ax_T(a1,6,22)
for key,c,f,lab_ in ((K[0],BLUE,True,'TF abs (rule)'),(K[5],ORANGE,False,'TF PL (entire)')):
    mk(a1,Ta,D[key],lab_,c,'s',f)
Ths=[80,150,250,400,800]
for key,c in ((K[0],BLUE),(K[5],ORANGE)):
    for i,Th in enumerate(Ths):
        f_=lambda T,Es,Th=Th: eq10(T,Es,Th)
        p,_=curve_fit(f_,Ta,D[key],p0=[5]); a1.plot(Tg,f_(Tg,p[0]),color=c,lw=1,alpha=.35+.1*i)
a1.set_title('Θ fixed at 80–800 K, $E_{stat}$ refit',fontsize=12.5,color=GREY,loc='left'); a1.legend(loc='upper left',fontsize=11)
Thg=np.linspace(40,900,60)
for key,c,lab_ in ((K[0],BLUE,'TF abs (rule)'),(K[5],ORANGE,'TF PL (entire)')):
    rms=[];Es=[]
    for Th in Thg:
        f_=lambda T,E,Th=Th: eq10(T,E,Th); p,_=curve_fit(f_,Ta,D[key],p0=[5]); Es.append(p[0]); rms.append(np.sqrt(np.mean((D[key]-f_(Ta,p[0]))**2)))
    a2.plot(Thg,rms,color=c,lw=2,label=lab_+': rms residual')
a2.set_xlabel('Fixed Einstein temperature Θ (K)'); a2.set_ylabel('rms residual (meV)'); a2.set_ylim(0,0.5); a2.axhline(0.1,color=GREY,lw=1,ls=':'); a2.text(600,0.105,'≈ digitization error (0.1 meV)',fontsize=10,color=GREY)
a2.legend(loc='upper right',fontsize=11)
fig.tight_layout(); fig.savefig('out/figF_degeneracy.png'); plt.close()
