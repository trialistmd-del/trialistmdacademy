import math, random
from scipy.stats import beta as B
def bounds(phi, r1=0.6, r2=1.4):
    p1, p2 = r1*phi, r2*phi
    le = math.log((1-p1)/(1-phi))/math.log(phi*(1-p1)/(p1*(1-phi)))
    ld = math.log((1-phi)/(1-p2))/math.log(p2*(1-phi)/(phi*(1-p2)))
    return le, ld
def pava(y, n):
    est = [yy/nn for yy, nn in zip(y, n)]; w = list(n); blocks = [[e, ww, 1] for e, ww in zip(est, w)]
    i = 0
    while i < len(blocks)-1:
        if blocks[i][0] > blocks[i+1][0]:
            a, b = blocks[i], blocks[i+1]
            m = (a[0]*a[1]+b[0]*b[1])/(a[1]+b[1]); blocks[i] = [m, a[1]+b[1], a[2]+b[2]]; del blocks[i+1]; i = max(i-1, 0)
        else: i += 1
    out = []
    for m, ww, c in blocks: out += [m]*c
    return out
def run_boin(p, phi, N, rnd, c=3):
    le, ld = bounds(phi); K = len(p); n = [0]*K; y = [0]*K; elim = K; d = 0
    while sum(n) < N:
        x = sum(1 for _ in range(c) if rnd.random() < p[d]); n[d] += c; y[d] += x
        if n[d] >= 3 and 1 - B.cdf(phi, 1+y[d], 1+n[d]-y[d]) > 0.95:
            elim = min(elim, d)
            if d == 0: return -1, n
            d -= 1; continue
        ph = y[d]/n[d]
        if ph <= le and d+1 < elim: d += 1
        elif ph >= ld and d > 0: d -= 1
    tried = [k for k in range(min(elim, K)) if n[k] > 0]
    if not tried: return -1, n
    est = pava([y[k] for k in tried], [n[k] for k in tried])
    est = [e + 1e-5*i for i, e in enumerate(est)]
    best = min(range(len(tried)), key=lambda i: (abs(est[i]-phi), est[i] > phi))
    return tried[best], n
def oc_boin(p, phi=0.3, N=30, sims=4000, seed=2):
    rnd = random.Random(seed); K = len(p); sel = [0]*(K+1); nt = [0]*K
    for _ in range(sims):
        m, n = run_boin(p, phi, N, rnd); sel[m+1] += 1
        for k in range(K): nt[k] += n[k]
    return [s/sims for s in sel], sum(nt)/sims, [x/sims for x in nt]
if __name__ == '__main__':
    print(bounds(0.3), bounds(0.25))
    print(oc_boin([0.02,0.06,0.12,0.30,0.50], sims=2000))
