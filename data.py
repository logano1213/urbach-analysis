import numpy as np
T_all=np.array([160,165,170,175,180,200,220,240,260,280,300],float)
D={
 'TF abs, Urbach rule (Fig 1b)':[10.68,11.03,11.03,11.21,11.56,12.88,14.32,15.46,16.78,18.03,19.55],
 'TF abs, E_U,app (Fig 1f)':[9.25,9.67,9.67,10.17,10.64,11.69,12.44,14.30,15.24,16.21,17.28],
 'TF calc. alpha fit (1) upper range (Fig 1d)':[11.42,12.39,12.30,12.05,13.29,13.86,14.92,16.61,16.9,17.95,19.05],
 'TF calc. alpha fit (2) mid range (Fig 1d)':[8.95,9.45,9.55,9.60,10.04,10.83,11.80,12.59,13.44,14.43,15.40],
 'TF calc. alpha fit (3) below focus (Fig 1d)':[8.08,8.31,8.48,8.67,8.85,9.55,10.33,10.99,11.81,12.45,12.53],
 'TF PL, entire shape (Fig 2d)':[8.15,8.30,8.46,8.59,8.88,9.61,10.61,11.18,12.18,12.97,13.73],
 'TF PL, low-energy edge (Fig 2d)':[7.56,7.75,7.75,8.05,8.31,9.06,9.98,10.58,11.78,12.10,13.92],
 'TF PL, E_U,app (Fig 2d)':[7.94,7.85,np.nan,np.nan,8.60,9.17,10.07,11.10,12.24,13.22,15.88],
 'TF same-range: abs E_U,app (Fig 4a)':[9.25,9.67,9.67,10.17,10.64,11.69,12.44,14.30,15.24,16.21,17.28],
 'TF same-range: PL->calc. alpha fit (Fig 4a)':[9.37,9.85,9.90,10.06,10.75,11.35,11.71,13.10,13.86,14.26,15.68],
}
SC_T=np.array([160,165,170,175,180,220,260,300],float)
SC={
 'SC abs, Urbach rule (Fig 4b)':[10.74,10.99,11.32,11.50,11.68,13.49,15.49,18.00],
 'SC PL, entire shape (Fig 4b)':[8.02,8.15,8.36,8.60,8.85,10.45,12.50,14.16],
}
D={k:np.array(v,float) for k,v in D.items()}; SC={k:np.array(v,float) for k,v in SC.items()}
# paper-quoted checks
PAPER_Q={'abs rule 300K':(20,19.55),'abs rule 160K':(11,10.68),'abs app 260K (15.27 in Fig1e)':(15.27,15.24),
 'PL app 180K (8.57 in Fig 2c)':(8.57,None)}
# Fig 5 digitized (260 K and slope, slope unit: ueV/K; the paper labels meV/K)
FIG5={'SC PL entire':(12.50,44.56),'TF PL entire':(12.12,40.74),'TF PL E_U,app':(12.16,42.81),'TF PL low edge':(11.75,44.37),
 'SC abs Urbach':(15.48,50.24),'TF abs E_U,app':(15.26,58.15),'TF abs Urbach':(16.80,63.63)}
