import os; os.makedirs('out', exist_ok=True)
import numpy as np, json
from scipy.optimize import curve_fit
from data import *
def eq10(T,Es,Th): return Es+2*Es/(np.exp(Th/T)-1)
def fit(T,y):
    m=~np.isnan(y); T,y=T[m],y[m]
    p,c=curve_fit(eq10,T,y,p0=[6,200],bounds=([0.1,10],[30,3000]),maxfev=20000)
    res=y-eq10(T,*p); rms=np.sqrt(np.mean(res**2))
    lin=np.polyfit(T,y,1); 
    # linear-slope uncertainty
    n=len(T); sl_err=np.sqrt(np.sum((y-np.polyval(lin,T))**2)/(n-2)/np.sum((T-T.mean())**2))
    return dict(Es=p[0],Es_err=np.sqrt(c[0,0]),Th=p[1],Th_err=np.sqrt(c[1,1]),corr=c[0,1]/np.sqrt(c[0,0]*c[1,1]),rms=rms,
                slope=lin[0]*1000,slope_err=sl_err*1000,intercept=lin[1],n=n,
                slope_hiT=2*p[0]/p[1]*1000)
out={}
for k,v in D.items(): out[k]=fit(T_all,v)
for k,v in SC.items(): out[k]=fit(SC_T,v)
if __name__=='__main__':
    for k,r in out.items():
        print(f"{k[:46]:46s} Es={r['Es']:5.2f}±{r['Es_err']:.2f} Th={r['Th']:6.0f}±{r['Th_err']:.0f} corr={r['corr']:+.2f} rms={r['rms']:.2f} slope={r['slope']:5.1f}±{r['slope_err']:.1f} ueV/K")
    json.dump(out,open('out/fits.json','w'),indent=1,default=float)
