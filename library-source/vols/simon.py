import numpy as np, json, os
from scipy.stats import binom
CACHE='./vols/simon_cache.json'
def search(p0, p1, a, b, nmax=80):
    best_opt=None; best_mm=None
    for n in range(2, nmax+1):
        for n1 in range(1, n):
            n2=n-n1
            pm0=binom.pmf(np.arange(n1+1), n1, p0); pm1=binom.pmf(np.arange(n1+1), n1, p1)
            s0=lambda k: binom.sf(k, n2, p0); s1=lambda k: binom.sf(k, n2, p1)
            for r1 in range(0, n1):
                x=np.arange(r1+1, n1+1)
                pet0=binom.cdf(r1, n1, p0)
                if pet0 < 0.05 and r1>0: pass
                # find smallest r with alpha<=a
                for r in range(r1, n):
                    al=float(np.sum(pm0[r1+1:]*binom.sf(r-x, n2, p0)))
                    if al<=a: break
                else: continue
                pw=float(np.sum(pm1[r1+1:]*binom.sf(r-x, n2, p1)))
                if pw>=1-b:
                    en0=n1+(1-pet0)*n2
                    d=(r1,n1,r,n,en0,pet0,al,pw)
                    if best_opt is None or en0<best_opt[4]-1e-9: best_opt=d
                    if best_mm is None or (n<best_mm[3]) or (n==best_mm[3] and en0<best_mm[4]): best_mm=d
        if best_mm and n> best_mm[3]+30: break
    return best_opt, best_mm
def single(p0,p1,a,b,nmax=200):
    for n in range(2,nmax):
        for r in range(n+1):
            if binom.sf(r,n,p0)<=a:
                if binom.sf(r,n,p1)>=1-b: return r,n
                break
def cached(p0,p1,a,b):
    c=json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    k=f'{p0}-{p1}-{a}-{b}'
    if k not in c:
        o,m=search(p0,p1,a,b); s=single(p0,p1,a,b)
        c[k]=dict(opt=o,mm=m,single=s); json.dump(c,open(CACHE,'w'))
    return c[k]
if __name__=='__main__':
    import time; t=time.time()
    print(cached(0.05,0.25,0.05,0.2)); print(time.time()-t)
