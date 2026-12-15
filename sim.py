import os; os.makedirs('out', exist_ok=True)
import numpy as np, json, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from scipy.signal import savgol_filter
BLUE,ORANGE,AQUA='#257de0','#f47230','#00b894'; INK,GREY='#191919','#666666'
kB=8.617333e-5
rng=np.random.default_rng(7)
# ---------- Part 1: absorption model (paper Eq. 5 form + above-gap growth + scattering offset D)
E0=1.600; EU=0.015; asat=1.7e4; D0=4.5e3; c_bb=1.2   # eV, eV, cm^-1, cm^-1, eV^-1/2
E=np.linspace(1.40,1.70,3001)
def alpha(E,EU=EU,D=D0): 
    x=(E-E0)/EU
    return asat*(1+c_bb*np.sqrt(0.5*((E-E0)+np.sqrt((E-E0)**2+0.003**2))))/(np.exp(-x)+1)+D
a=alpha(E)
noise=a*(1+0.003*rng.standard_normal(E.size))      # 0.3 % multiplicative noise
# apparent Urbach energy (Eq. 3), analytic-noise-free and noisy (Savitzky-Golay)
def EUapp(E,a,D,win=61):
    y=np.log(np.clip(a-D,1e-6,None))
    dy=savgol_filter(y,win,3,deriv=1,delta=E[1]-E[0])
    return 1/dy
app_true=EUapp(E,a,D0,31); app_noisy=EUapp(E,noise,D0,201)
app_wrongD_lo=EUapp(E,noise,0.98*D0,201); app_wrongD_hi=EUapp(E,noise,1.02*D0,201)
# Urbach-rule fits (Eq. 1) in windows [1.50, Emax]
def urb(E,a0,Ea,EUf,D): return a0*np.exp((E-Ea)/EUf)+D
Emaxs=np.arange(1.56,1.625,0.0025); EUfit=[]
for Em in Emaxs:
    m=(E>=1.54)&(E<=Em)
    try:
        p,_=curve_fit(urb,E[m],noise[m],p0=[1e4,1.6,0.015,4e3],bounds=([1,1.4,0.003,0],[1e6,1.8,0.1,2e4]),maxfev=20000); EUfit.append(p[2]*1000)
    except Exception: EUfit.append(np.nan)
EUfit=np.array(EUfit)
fig,(a1,a2,a3)=plt.subplots(1,3,figsize=(15,4.6))
a1.semilogy(E,noise,color=INK,lw=1); a1.axhline(D0,color=GREY,ls=':'); a1.text(1.405,D0*1.08,'scattering offset $D$',fontsize=11,color=GREY)
a1.set_xlabel('Photon energy (eV)'); a1.set_ylabel(r'$\alpha$ (cm$^{-1}$)'); a1.set_ylim(3e3,4e4); a1.set_title('Synthetic edge, $E_U$ = 15 meV, $E_0$ = 1.60 eV',fontsize=12,color=GREY,loc='left')
a1.axvline(E0,color=GREY,lw=.8)
a2.plot(E,app_true*1000,color=BLUE,lw=2,label='noise-free, $D$ known')
a2.plot(E,app_noisy*1000,color=INK,lw=0.8,alpha=.6,label='0.3 % noise, $D$ known')
a2.plot(E,app_wrongD_lo*1000,color=ORANGE,lw=1.2,label='$D$ −2 %'); a2.plot(E,app_wrongD_hi*1000,color=AQUA,lw=1.2,label='$D$ +2 %')
a2.axhline(15,color=GREY,ls=':'); a2.axvline(E0,color=GREY,lw=.8)
a2.set_xlim(1.52,1.65); a2.set_ylim(0,40); a2.set_xlabel('Photon energy (eV)'); a2.set_ylabel(r'$E_\mathrm{U,app}$ (meV)'); a2.legend(fontsize=10.5,loc='upper left'); a2.set_title('Apparent Urbach energy (Eq. 3)',fontsize=12,color=GREY,loc='left')
a3.plot((E0-Emaxs)*1000,EUfit,'o-',color=BLUE,ms=5); a3.axhline(15,color=GREY,ls=':'); a3.invert_xaxis()
a3.set_xlabel('Upper fit limit: distance below $E_0$ (meV)'); a3.set_ylabel(r'Fitted $E_\mathrm{U}$ (meV)'); a3.set_title('Urbach-rule fit on [1.54 eV, upper limit]',fontsize=12,color=GREY,loc='left'); a3.set_ylim(10,26)
fig.tight_layout(); fig.savefig('out/figG_sim_abs.png'); plt.close()
res={}
res['EUfit_vs_Emax']={f'{(E0-e)*1000:.0f}meV_below':float(v) for e,v in zip(Emaxs,EUfit) if round((E0-e)*1000*10)%100==0}
plateau=app_noisy[(E>1.545)&(E<1.575)]*1000
res['plateau_noisy_mean_sd']=(float(plateau.mean()),float(plateau.std()))
for nm,arr in (('D-2%',app_wrongD_lo),('D+2%',app_wrongD_hi)):
    pl=arr[(E>1.545)&(E<1.575)]*1000; res['plateau_'+nm]=(float(np.nanmean(pl)),float(np.nanstd(pl)))
# where does app deviate >10% above plateau (noise-free)?
dev=E[(app_true*1000>16.5)&(E<E0+0.05)]
res['E_app_10pct_above_plateau']=float(dev.min()) if dev.size else None
# ---------- Part 2: PL round trip via reciprocity (Eq. 4-6, 9)
def pl_shape(E,T,EUp):
    k=kB*T; return E**2*np.exp(-E/k)/(np.exp(-(E-E0)/EUp)+1)
rows=[]
for T,EUp in ((300,0.0195),(260,0.0168),(220,0.0143),(180,0.0115),(160,0.0107)):
    k=kB*T
    Ep=np.linspace(1.38,1.60,2201); pl=pl_shape(Ep,T,EUp); pl/=pl.max()
    # Eq. 6 fit on the low-energy edge: 1.43-1.50 eV (E**2 ignored; C free)
    m=(Ep>=1.43)&(Ep<=1.50)
    f6=lambda E_,C,Ez: C*np.exp((E_-Ez)/EUp_f-(E_)/k)
    # fit slope of ln PL: ln PL = const + E(1/EU - 1/kT)
    s=np.polyfit(Ep[m],np.log(pl[m]),1)[0]; EU6=1/(s+1/k)
    # Eq. 9 apparent EU from PL, plateau in 1.45-1.50
    y=np.log(pl/(Ep**2*np.exp(-Ep/k))); dy=np.gradient(y,Ep); app=1/dy; EU9=np.mean(app[(Ep>1.45)&(Ep<1.50)])
    rows.append((T,EUp*1000,EU6*1000,EU9*1000))
    # noisy PL: additive noise 3e-4 of peak
    pln=pl+3e-4*rng.standard_normal(pl.size)*np.sqrt(1+0*pl)
    if T in (300,160):
        res[f'noisy_PL_edge_fit_{T}K']=None
res['PL_roundtrip']=[dict(T=r[0],EU_true=r[1],EU_eq6_edge=r[2],EU_eq9_app=r[3]) for r in rows]
print(json.dumps(res,indent=1))
json.dump(res,open('out/sim_results.json','w'),indent=1)
# figure H: PL round trip
fig,(a1,a2)=plt.subplots(1,2,figsize=(11.5,4.6))
for T,EUp,c in ((300,0.0195,ORANGE),(160,0.0107,BLUE)):
    Ep=np.linspace(1.38,1.66,2000); pl=pl_shape(Ep,T,EUp); pl/=pl.max(); a1.semilogy(Ep,pl,color=c,lw=2,label=f'{T} K, $E_U$ = {EUp*1000:.1f} meV')
a1.set_ylim(1e-4,2); a1.set_xlabel('Photon energy (eV)'); a1.set_ylabel('PL (norm.)'); a1.legend(fontsize=11); a1.set_title('PL from $\\alpha$ via Eq. 4',fontsize=12,color=GREY,loc='left')
Ts=[r[0] for r in rows]; tr=[r[1] for r in rows]; e6=[r[2] for r in rows]; e9=[r[3] for r in rows]
a2.plot(Ts,tr,'k--',lw=1.3,label='true $E_U$ (input)')
a2.plot(Ts,e6,'x',color=ORANGE,ms=9,mew=2,label='Eq. 6 edge fit (ignores $E^2$)')
a2.plot(Ts,e9,'o',mfc='white',mec=BLUE,ms=8,mew=1.8,label='Eq. 9 apparent $E_U$ from PL')
a2.set_xlabel('Temperature (K)'); a2.set_ylabel(r'Recovered $E_\mathrm{U}$ (meV)'); a2.legend(fontsize=11,loc='upper left'); a2.set_title('Round-trip bias of the PL methods',fontsize=12,color=GREY,loc='left')
fig.tight_layout(); fig.savefig('out/figH_sim_pl.png'); plt.close()
